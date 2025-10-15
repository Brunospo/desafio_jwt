import sys
sys.path.append('../')

from src.models.settings.connection import DbConnectionHandler
from src.models.repositories.user_repository import UserRepository
from src.models.entities.users import User

def test_create_user_success(mocker):

    mock_db_connection = mocker.MagicMock(spec=DbConnectionHandler)
    mock_database = mock_db_connection.__enter__.return_value
    mock_session = mock_database.session

    user_repo = UserRepository(mock_db_connection)

    user_repo.create_user("john_doe", "password123")

    mock_session.add.assert_called_once()
    mock_session.commit.assert_called_once()

def test_create_user_failure(mocker):

    mock_db_connection = mocker.MagicMock(spec=DbConnectionHandler)
    mock_database = mock_db_connection.__enter__.return_value
    mock_session = mock_database.session

    mock_session.commit.side_effect = Exception("Error")

    user_repo = UserRepository(mock_db_connection)

    try:
        user_repo.create_user("john_doe", "password123")
    except Exception:
        pass

    mock_session.rollback.assert_called_once()

def test_find_user_found(mocker):

    mock_db_connection = mocker.MagicMock()
    mock_database = mock_db_connection.__enter__.return_value
    mock_session = mock_database.session

    mock_user = User(id=1, username="john_doe", password="password123")

    mock_query = mock_session.query.return_value
    mock_query.options.return_value = mock_query
    mock_query.filter_by.return_value.first.return_value = mock_user

    user_repo = UserRepository(mock_db_connection)

    user = user_repo.find_user_by_username("john_doe")

    assert user == mock_user
    mock_session.query.return_value.filter_by.assert_called_once_with(username="john_doe")

def test_find_user_not_found(mocker):

    mock_db_connection = mocker.MagicMock()
    mock_database = mock_db_connection.__enter__.return_value
    mock_session = mock_database.session

    mock_query = mock_session.query.return_value
    mock_query.options.return_value = mock_query
    mock_query.filter_by.return_value.first.return_value = None

    user_repo = UserRepository(mock_db_connection)

    user = user_repo.find_user_by_username("Mary")

    assert user is None
