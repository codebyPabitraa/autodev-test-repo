import pytest
from app import app, login_required
from flask import json

@pytest.fixture
def client():
    return app.test_client()

def test_login_success(client):
    response = client.post('/login', data=json.dumps({'username': 'user', 'password': 'pass'}), content_type='application/json')
    assert response.status_code == 200

def test_login_failure(client):
    response = client.post('/login', data=json.dumps({'username': 'user', 'password': 'wrong'}), content_type='application/json')
    assert response.status_code == 401

def test_protected_route(client):
    response = client.get('/protected')
    assert response.status_code == 401

def test_protected_route_with_token(client):
    token_response = client.post('/login', data=json.dumps({'username': 'user', 'password': 'pass'}), content_type='application/json')
    token = json.loads(token_response.data)['token']
    response = client.get('/protected', headers={'Authorization': f'Bearer {token}'})
    assert response.status_code == 200