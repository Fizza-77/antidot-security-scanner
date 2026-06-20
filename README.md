# ANTIDOT – Full Stack Security Scanner

```
React UI  →  FastAPI  →  Python Scanner (detectors + scan_engine)
```

## Project structure

```
AntiDot/
├── api/                          # FastAPI backend
├── antidot-frontend/             # React dashboard
└── security-antipattern-scanner/ # Python scanner (detectors, engine)
```

> **Note:** The Streamlit app (`security-antipattern-scanner/app.py`) is deprecated. Use the React + FastAPI stack.

---

## 1. Start the API (Terminal 1)

```powershell
cd d:\AntiDot\api
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

API docs: http://localhost:8000/docs

> **Note:** Uploads are stored in `.antidot_uploads/` (outside `api/`) so `--reload` does not wipe scan state when files are saved.

---

## 2. Start the React UI (Terminal 2)

```powershell
cd d:\AntiDot\antidot-frontend
npm install
npm run dev
```

UI: http://localhost:5173

Ensure `.env` contains:

```
VITE_API_URL=http://localhost:8000
```

---

## 3. Use the app

1. Open http://localhost:5173
2. Click **Upload Files** (`.py`, multiple `.py`, or `.zip`)
3. View **Dashboard**, **Code Explorer**, and **Findings**

---

## API endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/scan/upload` | Upload & scan files |
| GET | `/scan/results` | Full scan results |
| GET | `/summary` | Dashboard stats |
| GET | `/files` | File tree |
| GET | `/file/{path}` | File content + vulnerabilities |
| GET | `/health` | Health check |

---

## Test upload (optional)

```powershell
curl -X POST "http://localhost:8000/scan/upload" -F "files=@d:\AntiDot\test.py"
```
