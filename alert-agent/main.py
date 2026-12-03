import os
import secrets
from pathlib import Path
from dotenv import load_dotenv
from fastapi import Depends, FastAPI, Header, HTTPException
from logic import create_alert

load_dotenv(Path(__file__).resolve().parents[1] / "router-agent" / ".env")


def _load_internal_api_key() -> str:
    key = os.getenv("INTERNAL_API_KEY", "").strip()
    if len(key) < 32 or key.lower().startswith(("change-me", "replace-me")):
        raise RuntimeError(
            "INTERNAL_API_KEY must be configured with a non-placeholder value "
            "of at least 32 characters"
        )
    return key


INTERNAL_API_KEY = _load_internal_api_key()


app = FastAPI(
    title="Water Management Alert Agent",
    description="Alert Agent for the Water Management System",
    version="1.0.0"
)


@app.get("/alert/status")
def status():
    return {
        "status": "ok",
        "agent": "alert"
    }


def require_api_key(x_api_key: str = Header(default=None)):
    if not secrets.compare_digest(
        (x_api_key or "").encode("utf-8"), INTERNAL_API_KEY.encode("utf-8")
    ):
        raise HTTPException(status_code=401, detail="Unauthorized")


@app.post("/alert/process")
def process_alert(data: dict, _: None = Depends(require_api_key)):
    return create_alert(data)
