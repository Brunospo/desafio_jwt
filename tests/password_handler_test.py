import sys
sys.path.append('../')

from src.drivers.password_handler import PasswordHandler

def test_encrypt_password():
    password_handler = PasswordHandler()
    password = 'test123'

    hashed_password = password_handler.encrypt_password(password)
    password_check = password_handler.decrypt_password(password, hashed_password)

    assert password_check
