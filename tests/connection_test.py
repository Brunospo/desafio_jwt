import sys
sys.path.append('../')

from src.models.settings.connection import db_connection_handler
from sqlalchemy.engine import Engine
import pytest

#teste de integração
@pytest.mark.skip(reason='integracao com o banco')
def test_connection():
    assert db_connection_handler.get_engine() is None

    db_connection_handler.connect_to_db()
    db_engine = db_connection_handler.get_engine()

    assert db_engine is not None
    assert isinstance(db_engine, Engine)
