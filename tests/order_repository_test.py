import sys
sys.path.append('../')

from src.models.repositories.order_repository import OrderRepository
from src.models.settings.connection import DbConnectionHandler
from pytest_mock import MockerFixture

def test_create_order_success(mocker: MockerFixture ):
    mock_db_connection = mocker.MagicMock(spec=DbConnectionHandler)
    mock_database = mock_db_connection.__enter__.return_value
    mock_session = mock_database.session

    order_repository = OrderRepository(mock_db_connection)
    order_repository.create_order("Mouse", 12)

    mock_session.add.assert_called_once()
    mock_session.commit.assert_called_once()

def test_create_order_failure(mocker):

    mock_db_connection = mocker.MagicMock(spec=DbConnectionHandler)
    mock_database = mock_db_connection.__enter__.return_value
    mock_session = mock_database.session

    mock_session.commit.side_effect = Exception("Error")

    order_repository = OrderRepository(mock_db_connection)

    try:
        order_repository.create_order("Mouse", 12)
    except Exception:
        pass

    mock_session.rollback.assert_called_once()
