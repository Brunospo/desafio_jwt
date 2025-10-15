from flask import Blueprint, request, jsonify
from src.views.http_types.http_request import HttpRequest

from src.main.composer.user_register_composer import user_register_composer
from src.main.composer.user_login_composer import user_login_composer
from src.main.composer.create_order_compose import create_order_composer
from src.main.composer.list_order_composer import list_order_composer

from src.main.middlewares.auth_jwt import auth_jwt_verify

from src.errors.error_handler import handle_errors

user_routes_bp = Blueprint("user_routes", __name__)

@user_routes_bp.route('/api/v1/user/registry', methods=['POST'])
def register_user() -> None:
    try:
        http_request = HttpRequest(body=request.json)
        http_response = user_register_composer().handle(http_request)

        return jsonify(http_response.body), http_response.status_code
    except Exception as exception:
        http_response = handle_errors(exception)

        return jsonify(http_response.body), http_response.status_code
    
@user_routes_bp.route('/api/v1/user/login', methods=['POST'])
def login_user() -> None:
    try:
        http_request = HttpRequest(body=request.json)
        http_response = user_login_composer().handle(http_request)

        return jsonify(http_response.body), http_response.status_code
    except Exception as exception:
        http_response = handle_errors(exception)

        return jsonify(http_response.body), http_response.status_code
    
@user_routes_bp.route('/api/v1/user/<username>/order/create', methods=['POST'])
def create_order(username) -> None:
    try:
        token_information = auth_jwt_verify(username)
        http_request = HttpRequest(body=request.json, params={"username": username}, token_infos=token_information)
        http_response = create_order_composer().handle(http_request)

        return jsonify(http_response.body), http_response.status_code
    except Exception as exception:
        http_response = handle_errors(exception)

        return jsonify(http_response.body), http_response.status_code
    
@user_routes_bp.route('/api/v1/user/<username>/order/list', methods=['GET'])
def list_order(username) -> None:
    try:
        token_information = auth_jwt_verify(username)
        http_request = HttpRequest(params={"username": username}, token_infos=token_information)
        http_response = list_order_composer().handle(http_request)

        return jsonify(http_response.body), http_response.status_code
    except Exception as exception:
        http_response = handle_errors(exception)

        return jsonify(http_response.body), http_response.status_code
