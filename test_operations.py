from app import app

def test_func():
    resp = app.test_client().get('/')
    assert resp.status_code == 200
    assert resp.data == b'hello app'