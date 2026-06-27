import unittest
from config.auth import authenticate
import jwt

class TestAuth(unittest.TestCase):
    def test_login(self):
        token = authenticate('user', 'password')
        self.assertIsNotNone(token)
    def test_invalid_credentials(self):
        token = authenticate('user', 'wrong_password')
        self.assertIsNone(token)
    def test_jwt_decode(self):
        token = authenticate('user', 'password')
        try:
            jwt.decode(token, 'secret_key', algorithms=['HS256'])
        except jwt.ExpiredSignatureError:
            self.fail('Token has expired')
        except jwt.InvalidTokenError:
            self.fail('Invalid token')
if __name__ == '__main__':
    unittest.main()