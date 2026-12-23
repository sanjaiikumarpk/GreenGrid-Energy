import pytest

from app import create_app


@pytest.fixture()
def app():
    application = create_app({
        "TESTING": True,
        "LOG_LEVEL": "CRITICAL",
        "ENABLE_FAILURE_SIMULATION": True,
        "FAILURE_MODE": False,
    })
    yield application


@pytest.fixture()
def client(app):
    return app.test_client()
