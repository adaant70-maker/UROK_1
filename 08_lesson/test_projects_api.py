import requests
import pytest

BASE_URL = "https://yougile.com/api"

# --- POST /api-v2/projects ---

def test_post_projects_positive(headers, unique_project_name):
    """Позитивный тест: создание проекта успешно."""
    payload = {"name": unique_project_name}
    resp = requests.post(f"{BASE_URL}/api-v2/projects", json=payload, headers=headers)
    assert resp.status_code == 201
    data = resp.json()
    assert data["name"] == unique_project_name
    assert "id" in data


def test_post_projects_negative_empty_name(headers):
    """Негативный тест: имя проекта пустое — ошибка."""
    payload = {"name": ""}
    resp = requests.post(f"{BASE_URL}/api-v2/projects", json=payload, headers=headers)
    # Обычно API возвращает 400 при неверных данных
    assert resp.status_code in (400, 422)


# --- GET /api-v2/projects/{id} ---

def test_get_project_by_id_positive(headers, created_project):
    """Позитивный тест: получение проекта по ID."""
    project_id = created_project["id"]
    resp = requests.get(f"{BASE_URL}/api-v2/projects/{project_id}", headers=headers)
    assert resp.status_code == 200
    data = resp.json()
    assert data["id"] == project_id
    assert data["name"] == created_project["name"]


def test_get_project_by_id_negative_not_found(headers):
    """Негативный тест: проект с несуществующим ID не найден."""
    fake_id = "nonexistent-id-1234567890"
    resp = requests.get(f"{BASE_URL}/api-v2/projects/{fake_id}", headers=headers)
    assert resp.status_code == 404


# --- PUT /api-v2/projects/{id} ---

def test_put_project_update_positive(headers, created_project):
    """Позитивный тест: обновление имени проекта."""
    project_id = created_project["id"]
    new_name = f"updated-{uuid.uuid4().hex[:6]}"
    payload = {"name": new_name}

    resp = requests.put(f"{BASE_URL}/api-v2/projects/{project_id}", json=payload, headers=headers)
    assert resp.status_code == 200
    data = resp.json()
    assert data["name"] == new_name


def test_put_project_negative_invalid_payload(headers, created_project):
    """Негативный тест: неверный payload (например, число вместо объекта)."""
    project_id = created_project["id"]
    # Отправляем невалидный JSON (число)
    resp = requests.put(
        f"{BASE_URL}/api-v2/projects/{project_id}",
        data="123",  # не JSON
        headers=headers,
    )
    # API может вернуть 400 или 422
    assert resp.status_code in (400, 422)