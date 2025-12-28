from app.controllers.authController import AuthController
from flask import Blueprint, jsonify
from app.models import User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/auth/login', methods=['GET', 'POST'])
def login():
    return AuthController.login()

@auth_bp.route('/auth/logout')
def logout():
    return AuthController.logout()