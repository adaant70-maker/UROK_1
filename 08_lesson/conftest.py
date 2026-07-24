import os
import uuid
import requests
import pytest

BASE_URL = "https://yougile.com/api"  # проверь актуальный базовый URL в документации Yougile

@pytest.fixture(scope="session")
def api_token():
    token = os.getenv("YOUGILE_API_TOKEN")
    if not token:
        pytest.skip("YOUGILE_API_TOKEN не задан в переменных окружения")
    return token

@pytest.fixture
def headers(api_token):
    return {
        "Authorization": f"Bearer {api_token}",
        "Content-Type": "application/json",
    }

@pytest.fixture
def unique_project_name():
    return f"test-project-{uuid.uuid4().hex[:8]}"

@pytest.fixture
def created_project(headers, unique_project_name):
    # Создаём проект (для тестов, где нужен существующий ID)
    payload = {"name": unique_project_name}
    resp = requests.post(f"{BASE_URL}/api-v2/projects", json=payload, headers=headers)
    resp.raise_for_status()
    data = resp.json()
    project_id = data["id"]

    yield {"id": project_id, "name": unique_project_name}

    # Очистка: удаляем проект после теста
    requests.delete(f"{BASE_URL}/api-v2/projects/{project_id}", headers=headers)