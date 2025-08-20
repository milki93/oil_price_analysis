from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="oil_analysis",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A package for analyzing Brent crude oil prices",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/oil-price-analysis",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.8",
    install_requires=[
        "numpy>=1.20.0",
        "pandas>=1.3.0",
        "matplotlib>=3.4.0",
        "seaborn>=0.11.0",
        "scipy>=1.7.0",
        "statsmodels>=0.13.0",
        "ruptures>=1.1.0",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    entry_points={
        "console_scripts": [
            "oil-analysis=oil_analysis.cli:main",
        ],
    },
)
