# Web Interface

The web interface has two folders:

- `backend/`: FastAPI app and API routes.
- `frontend/`: static HTML, CSS, and JavaScript.

The backend serves the frontend and exposes:

- `GET /api/health`
- `GET /api/skills`
- `POST /api/chat`

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
uvicorn backend.app.main:app --reload
```

Open `http://127.0.0.1:8000`.

