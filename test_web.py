from app import app


def test_health_endpoint():
    client = app.test_client()
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_chat_uses_offline_guard():
    client = app.test_client()
    response = client.post("/api/chat", json={"question": "What is the quiz pass mark?", "offline": True})
    assert response.status_code == 200
    body = response.get_json()
    assert body["answerable"] is True
    assert "70%" in body["answer"]


def test_chat_rejects_empty_question():
    client = app.test_client()
    response = client.post("/api/chat", json={"question": "   ", "offline": True})
    assert response.status_code == 400


def test_deadline_endpoint():
    client = app.test_client()
    response = client.post(
        "/api/deadline",
        json={"enrolled": "2026-10-05", "extensionUsed": False},
    )
    assert response.status_code == 200
    assert "end_date" in response.get_json()


def test_progress_endpoint():
    client = app.test_client()
    response = client.post(
        "/api/progress",
        json={"quizzesPassed": 4, "projectPassed": False},
    )
    assert response.status_code == 200
    body = response.get_json()
    assert body["quizzes_remaining"] == 2


def test_progress_rejects_invalid_count():
    client = app.test_client()
    response = client.post("/api/progress", json={"quizzesPassed": 7})
    assert response.status_code == 400
