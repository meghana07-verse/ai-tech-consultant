from fastapi.testclient import TestClient
from task1_knowledge_brain.app.main import app
client=TestClient(app)
def test_health(): assert client.get("/health").json()["status"]=="healthy"
def test_home(): assert client.get("/").status_code==200
def test_ask_requires_question(): assert client.post("/ask",json={}).status_code==422
def test_ask_short_question_rejected(): assert client.post("/ask",json={"question":"x"}).status_code==422
def test_scope_api_imports():
    from task3_meeting_to_scope.app.main import app as scope_app
    assert scope_app.title=="Meeting to Scope"
