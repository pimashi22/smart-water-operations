import importlib.util
import os
import sys
from pathlib import Path

os.environ["INTERNAL_API_KEY"] = "unit-test-internal-key-0123456789"
os.environ["DASHBOARD_USERNAME"] = "unit-test-dashboard"
os.environ["DASHBOARD_PASSWORD"] = "unit-test-dashboard-password"
router_dir = Path(__file__).resolve().parents[1]
previous_logic = sys.modules.pop("logic", None)
sys.path.insert(0, str(router_dir))
try:
    spec = importlib.util.spec_from_file_location(
        "router_agent_test_main", router_dir / "main.py"
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load Router application module")
    main = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(main)
finally:
    while str(router_dir) in sys.path:
        sys.path.remove(str(router_dir))
    sys.modules.pop("logic", None)
    if previous_logic is not None:
        sys.modules["logic"] = previous_logic

from fastapi.testclient import TestClient


client = TestClient(main.app)
AUTH = ("unit-test-dashboard", "unit-test-dashboard-password")


def test_dashboard_requires_basic_auth_and_does_not_set_a_cookie():
    assert client.get("/").status_code == 401

    response = client.get("/", auth=AUTH)

    assert response.status_code == 200
    assert "set-cookie" not in response.headers
    assert "waterwise_session" not in response.headers


def test_router_api_rejects_missing_or_invalid_dashboard_credentials():
    body = {"type": "policy_query", "payload": {"query": "leak"}}

    assert client.post("/router/process", json=body).status_code == 401
    assert client.post(
        "/router/process", json=body, auth=("wrong-user", "wrong-password")
    ).status_code == 401
