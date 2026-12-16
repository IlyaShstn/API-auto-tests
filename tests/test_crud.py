import pytest
import requests
from config import BASE_URL
from data import CREATE_CLIENT, UPDATE_CLIENT

def test_check_clients_list(auth_token):
    url = f'{BASE_URL}/clients?clientID=8'
    headers = {'Authorization': f'Bearer {auth_token}'}
    resp = requests.get(url, headers=headers)
    assert resp.status_code == 200
    assert 'items' in resp.json()

def test_create_client(auth_token):
    url = f'{BASE_URL}/clients'
    headers = {'Authorization': f'Bearer {auth_token}'}
    payload = CREATE_CLIENT

    try:
        response = requests.post(url, json=payload, headers=headers)
        assert response.status_code == 201
        id = int(response.text)

    finally:
        if id is not None:
            delete_url = f'{BASE_URL}/clients/{id}'
            delete_resp = requests.delete(delete_url, headers=headers)
            assert delete_resp.status_code == 204, f'Delete failed: {delete_resp.status_code}'

def test_update_client(create_client, auth_token):
    url = f'{BASE_URL}/clients/{create_client}'
    headers = {'Authorization': f'Bearer {auth_token}'}
    payload = UPDATE_CLIENT

    try:
        response = requests.patch(url, json=payload, headers=headers)
        assert response.status_code == 204
        get_resp = requests.get(url, headers=headers)
        data = get_resp.json()
        assert data['comment'] == 'update'

    finally:
        delete_url = f'{BASE_URL}/clients/{create_client}'
        delete_resp = requests.delete(delete_url, headers=headers)
        assert delete_resp.status_code == 204, f'Delete failed: {delete_resp.status_code}'

def test_delete_client(create_client, auth_token):
    url = f'BASE_URL/clients'
    headers = {'Authorization': f'Bearer {auth_token}'}

    response = requests.delete(url, headers=headers)
    assert response.status_code == 204, f'Delete failed: {response.status_code}'