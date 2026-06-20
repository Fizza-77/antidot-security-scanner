# ANTIDOT API

FastAPI wrapper around the Python security scanner.

## Run

```bash
cd api
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Scanner code is imported from `../security-antipattern-scanner/` — detectors are not duplicated.
