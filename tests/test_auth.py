import pytest
from app import app, login_required
from flask import json

@pytest.fixture
def client():
    return app.test_client()

def test_login_with_jwt(client):
    response = client.post('/login', data=json.dumps({'username': 'user', 'password': 'pass'}), content_type='application/json')
    assert response.status_code == 200
    token = response.json['token']
    response = client.get('/protected', headers={'Authorization': f'Bearer {token}'})
    assert response.status_code == 200