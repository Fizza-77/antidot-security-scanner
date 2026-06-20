# ANTIDOT Frontend

React security dashboard — connects to the FastAPI backend (**no mock data**).

## Run

```bash
cd antidot-frontend
npm install
npm run dev
```

Create `.env`:

```
VITE_API_URL=http://localhost:8000
```

**Start the API first** (`cd ../api && uvicorn main:app --reload`).

See [../README.md](../README.md) for full-stack instructions.