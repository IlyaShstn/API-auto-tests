import pytest
import requests
from config import BASE_URL, USERNAME, PASSWORD, CREATE_CLIENT
from data import payload_create

def pytest_html_report_title(report):
    report.title = "API-автотесты"

@pytest.fixture(scope="session")
def api_client(auth_token):
    session = requests.Session()
    session.headers.update({"Authorization": f"Bearer {auth_token}"})
    session.base_url = BASE_URL
    return session

@pytest.fixture
def auth_token():
    login_data = {
        "username": USERNAME,
        "password": PASSWORD
    }
    response = requests.post(f"{BASE_URL}/auth", json=login_data)
    assert response.status_code == 200, "Ошибка авторизации"
    token = response.json().get("token")
    assert token is not None, "Token не найден в ответе"
    return token

@pytest.fixture
def create_client(auth_token):
    url = f'{BASE_URL}/create_client'
    headers = {'Authorization': f'Bearer {auth_token}'}
    payload = CREATE_CLIENT

    response = requests.post(url, json=payload, headers=headers)
    assert response.status_code == 201
    id = int(response.text)
    return id