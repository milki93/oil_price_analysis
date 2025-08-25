# Oil Price Analysis Dashboard

## Structure
- `backend/`: Flask API serving analysis results
- `frontend/`: React app for interactive dashboard

## Quickstart

### Backend
```bash
cd dashboard/backend
pip install -r requirements.txt
python app.py
```

### Frontend
```bash
cd dashboard/frontend
npm install
npm start
```

---

The React app will fetch data from the Flask backend (default: http://localhost:5000/api/prices).
