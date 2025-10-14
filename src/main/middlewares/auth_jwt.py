from flask import request
from src.drivers.jwt_handler import JwtHandler
from src.errors.types.http_unauthorized import HttpUnauthorizedError

def auth_jwt_verify(username: str):
    jwt_handler = JwtHandler()

    raw_token = request.headers.get("Authorization")

    if not raw_token or not username:
        raise HttpUnauthorizedError("Invalid Auth informations")
    
    token = raw_token.split()[1]
    token_information = jwt_handler.decode_jwt_token(token)
    token_username = token_information["username"]

    if username and token_username and (token_username == username):
        return token_information
    
    raise HttpUnauthorizedError("User Unauthorized")
