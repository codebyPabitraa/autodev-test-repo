import unittest
from config.auth import auth
import jwt

class TestAuth(unittest.TestCase):
    def test_jwt_generation(self):
        token = auth.generate_token('user')
        self.assertIsNotNone(token)
    def test_jwt_verification(self):
        token = auth.generate_token('user')
        payload = jwt.decode(token, auth.SECRET_KEY, algorithms=['HS256'])
        self.assertEqual(payload['sub'], 'user')
if __name__ == '__main__':
    unittest.main()