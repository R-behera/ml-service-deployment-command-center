from src.app.main import app


def test_title():
    assert app.title == 'ML Service Deployment Command Center'
