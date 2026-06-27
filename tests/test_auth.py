import pytest
from app import app, login_required
from flask import json

@pytest.fixture
def client():
    return app.test_client()

def test_login_with_jwt(client):
    response = client.post('/login', json={'username': 'user', 'password': 'pass'})
    assert response.status_code == 200
    assert 'access_token' in response.json

def test_protected_route_with_jwt(client):
    response = client.post('/login', json={'username': 'user', 'password': 'pass'})
    token = response.json['access_token']
    response = client.get('/protected', headers={'Authorization': f'Bearer {token}'})
    assert response.status_code == 200