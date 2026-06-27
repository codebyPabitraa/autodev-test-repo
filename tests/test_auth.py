import pytest
from app import app
from flask import json

@pytest.fixture
def client():
    return app.test_client()

def test_login_success(client):
    response = client.post('/login', data=json.dumps({'username': 'user', 'password': 'pass'}), content_type='application/json')
    assert response.status_code == 200

def test_login_failure(client):
    response = client.post('/login', data=json.dumps({'username': 'wrong', 'password': 'wrong'}), content_type='application/json')
    assert response.status_code == 401