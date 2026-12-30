# HireSmart AI

Resume screening and candidate ranking app (still in early setup).

Scores are meant to help with shortlisting, not replace human judgment.

## Setup & Run (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
uvicorn backend.main:app --reload
```

If PowerShell blocks script activation, run this once in the same window first:

```powershell
Set-ExecutionPolicy -Scope Process RemoteSigned
```

Open a second terminal (activate `.venv` again) to start the frontend:

```powershell
streamlit run frontend/app.py
```

- API docs: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health
- Notes: [docs/architecture.md](docs/architecture.md)
