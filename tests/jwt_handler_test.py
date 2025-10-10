import sys
sys.path.append('../')

from src.drivers.jwt_handler import JwtHandler

def test_jwt_handler():
    jwt_handler = JwtHandler()

    body = {
        "username": "Jhon"
    }

    token = jwt_handler.create_jwt_token(body)
    token_information = jwt_handler.decode_jwt_token(token)
    
    assert isinstance(token, str)
    assert token is not None
    assert token_information['username'] == body["username"]
