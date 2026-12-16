import pytest
import requests
from config import BASE_URL, USERNAME, PASSWORD

def test_login_success():
    url = f'{BASE_URL}/auth'

    resp = requests.post(url, json={'username': USERNAME, 'password': PASSWORD})
    assert resp.status_code == 200
    assert 'token' in resp.json()

def test_failure_wrong_password():
    url = f'{BASE_URL}/auth'

    resp = requests.post(url, json={'username': USERNAME, 'password': 'wrong'})
    assert resp.status_code == 401

def test_auth_siccess(auth_token):
    url = f'{BASE_URL}/auth/me'
    headers = {'Authorization': f'Bearer {auth_token}'}
    resp = requests.get(url, headers=headers)
    assert resp.status_code == 200

def test_auth_failure_no_token():
    url = f'{BASE_URL}/auth/me'
    resp = requests.get(url)
    assert resp.status_code == 401