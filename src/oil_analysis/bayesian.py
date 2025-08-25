"""
Bayesian change point detection for oil price analysis.
"""
from typing import Dict, List, Tuple
import warnings
import numpy as np
import pandas as pd
import pymc as pm
import arviz as az
import matplotlib.pyplot as plt
import seaborn as sns

# Suppress some PyMC warnings
warnings.filterwarnings("ignore", module="pymc")

class BayesianChangePointDetector:
    """Bayesian change point detection for time series data."""
    
    def __init__(self, n_changepoints: int = 5):
        """
        Initialize the change point detector.
        
        Args:
            n_changepoints: Number of change points to detect
        """
        self.n_changepoints = n_changepoints
        self.trace = None
        self.model = None
        self.series = None
        
    def fit(self, series: pd.Series, n_samples: int = 1000, tune: int = 500) -> None:
        """
        Fit the Bayesian change point model.
        
        Args:
            series: Time series data with datetime index
            n_samples: Number of MCMC samples
            tune: Number of tuning steps
        ""
        if not isinstance(series.index, pd.DatetimeIndex):
            raise ValueError("Series must have a DatetimeIndex")
            
        self.series = series
        self.dates = series.index
        self.values = series.values.astype(float)
        self.n_obs = len(series)
        
        with pm.Model() as self.model:
            # Priors for change points
            if self.n_changepoints > 0:
                # Use a Dirichlet prior for the change point locations
                p = pm.Dirichlet('p', a=np.ones(self.n_changepoints + 1))
                changepoint_probs = np.cumsum(p.eval())[:-1] * self.n_obs
                changepoints = [
                    pm.DiscreteUniform(
                        f'tau_{i}',
                        lower=int(np.floor(changepoint_probs[i-1])) if i > 0 else 0,
                        upper=int(np.ceil(changepoint_probs[i+1])) if i < self.n_changepoints-1 else self.n_obs-1
                    )
                    for i in range(self.n_changepoints)
                ]
                
                # Sort the change points
                tau = pm.Deterministic('tau', pm.math.sort(pm.math.stack(changepoints)))
            else:
                tau = []
            
            # Priors for mean and standard deviation
            mu = pm.Normal('mu', mu=0, sigma=10, shape=self.n_changepoints + 1)
            sigma = pm.HalfNormal('sigma', sigma=1, shape=self.n_changepoints + 1)
            
            # Likelihood
            if self.n_changepoints > 0:
                # Create a mask for each segment
                segment_starts = [0] + [tau[i] for i in range(self.n_changepoints)]
                segment_ends = [tau[i] for i in range(self.n_changepoints)] + [self.n_obs]
                
                # Create a piecewise constant function for the mean
                mu_piecewise = pm.math.zeros(self.n_obs)
                for i in range(self.n_changepoints + 1):
                    mask = (np.arange(self.n_obs) >= segment_starts[i]) & (np.arange(self.n_obs) < segment_ends[i])
                    mu_piecewise = pm.math.set_subtensor(mu_piecewise[mask], mu[i])
                
                # Likelihood
                likelihood = pm.Normal('y', mu=mu_piecewise, sigma=sigma[0], observed=self.values)
            else:
                # If no change points, just use a single normal distribution
                likelihood = pm.Normal('y', mu=mu[0], sigma=sigma[0], observed=self.values)
            
            # Sample from the posterior
            self.trace = pm.sample(
                n_samples,
                tune=tune,
                target_accept=0.9,
                return_inferencedata=True,
                progressbar=True,
                random_seed=42
            )
    
    def get_change_points(self, threshold: float = 0.5) -> List[Dict]:
        """
        Get the most probable change points.

        Args:
            threshold: Probability threshold for considering a change point

        Returns:
            List of dictionaries containing change point information
        """
        if self.trace is None:
            raise ValueError("Model has not been fitted yet")
            
        if self.n_changepoints == 0:
            return []
            
        # Get posterior samples of change points
        tau_samples = np.column_stack([
            self.trace.posterior[f'tau_{i}'].values.reshape(-1) 
            for i in range(self.n_changepoints)
        ])
        
        # Get posterior means
        tau_means = tau_samples.mean(axis=0).astype(int)
        
        # Get the dates corresponding to the change points
        change_points = []
        for i, tau_mean in enumerate(tau_means):
            if 0 <= tau_mean < len(self.dates):
                change_points.append({
                    'index': tau_mean,
                    'date': self.dates[tau_mean],
                    'mean_before': self.trace.posterior['mu'].sel(draw=0, mu_dim_0=i).mean().item(),
                    'mean_after': self.trace.posterior['mu'].sel(draw=0, mu_dim_0=i+1).mean().item(),
                    'probability': 1.0  # Placeholder, would need to compute from posterior
                })
        
        return change_points
    
    def plot_change_points(self, figsize: tuple = (14, 7), save_path: str = None) -> None:
        """
        Plot the time series with the detected change points.
        
        Args:
            figsize: Figure size
            save_path: Path to save the figure (optional)
        ""
        if self.trace is None:
            raise ValueError("Model has not been fitted yet")
            
        change_points = self.get_change_points()
        
        plt.figure(figsize=figsize)
        
        # Plot the time series
        plt.plot(self.dates, self.values, 'b-', alpha=0.7, label='Price')
        
        # Plot change points
        for cp in change_points:
            plt.axvline(x=cp['date'], color='r', linestyle='--',
                       label=f"Change Point: {cp['date'].strftime('%Y-%m-%d')}")
        
        plt.title('Brent Oil Price with Bayesian Change Points', fontsize=16)
        plt.xlabel('Date', fontsize=12)
        plt.ylabel('Price', fontsize=12)
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.7)
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()

def detect_change_points_bayesian(
    series: pd.Series,
    n_changepoints: int = 5,
    n_samples: int = 1000,
    tune: int = 500
) -> Dict:
    """
    Convenience function for detecting change points using Bayesian inference.
    
    Args:
        series: Time series data with datetime index
        n_changepoints: Number of change points to detect
        n_samples: Number of MCMC samples
        tune: Number of tuning steps
        
    Returns:
        Dictionary with change point information and model results
    ""
    detector = BayesianChangePointDetector(n_changepoints=n_changepoints)
    detector.fit(series, n_samples=n_samples, tune=tune)
    
    return {
        'change_points': detector.get_change_points(),
        'trace': detector.trace,
        'model': detector.model
    }
