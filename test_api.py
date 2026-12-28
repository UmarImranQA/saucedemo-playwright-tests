import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
HEADERS = {"Accept": "application/json"}


def test_get_post_success():
    response = requests.get(f"{BASE_URL}/posts/1", headers=HEADERS)
    assert response.status_code == 200
    assert response.json()["id"] == 999


def test_get_post_not_found():
    response = requests.get(f"{BASE_URL}/posts/9999", headers=HEADERS)
    assert response.status_code == 404


def test_get_post_invalid_id():
    response = requests.get(f"{BASE_URL}/posts/abc", headers=HEADERS)
    assert response.status_code == 404


def test_post_schema():
    response = requests.get(f"{BASE_URL}/posts/1", headers=HEADERS)
    data = response.json()
    for field in ["id", "userId", "title", "body"]:
        assert field in data


def test_post_response_time():
    response = requests.get(f"{BASE_URL}/posts/1", headers=HEADERS)
    assert response.elapsed.total_seconds() < 2


def test_create_post_returns_201():
    payload = {"title": "QA test", "body": "Created by pytest", "userId": 1}
    response = requests.post(f"{BASE_URL}/posts", json=payload, headers=HEADERS)
    assert response.status_code == 201
    assert "id" in response.json()