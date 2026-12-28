import pytest
import requests

BASE_URL = "https://fakestoreapi.com"


def test_get_product_success():
    response = requests.get(f"{BASE_URL}/products/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1


@pytest.mark.xfail(
    reason="fakestoreapi returns 200 with an empty body for missing products instead of 404",
    strict=True,
)
def test_get_product_not_found():
    response = requests.get(f"{BASE_URL}/products/9999")
    assert response.status_code == 404


def test_product_schema():
    response = requests.get(f"{BASE_URL}/products/1")
    data = response.json()
    for field in ["id", "title", "price", "description", "category", "image", "rating"]:
        assert field in data


def test_product_response_time():
    response = requests.get(f"{BASE_URL}/products/1")
    assert response.elapsed.total_seconds() < 2


def test_login_invalid_credentials_returns_401():
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"username": "wrong", "password": "wrong"},
    )
    assert response.status_code == 401
    assert "incorrect" in response.text


def test_login_missing_fields_rejected():
    response = requests.post(f"{BASE_URL}/auth/login", json={})
    assert response.status_code >= 400