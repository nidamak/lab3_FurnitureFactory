# tests/test_routes.py

class TestRegisterRoute:
    def test_returns_201(self, client):
        r = client.post('/api/register', json={'username': 'worker_1', 'password': 'secret123'})
        assert r.status_code == 201

    def test_duplicate_returns_400(self, client):
        client.post('/api/register', json={'username': 'worker_1', 'password': 'secret123'})
        r = client.post('/api/register', json={'username': 'worker_1', 'password': 'secret123'})
        assert r.status_code == 400

    def test_invalid_returns_400(self, client):
        r = client.post('/api/register', json={'username': 'a', 'password': '12'})
        assert r.status_code == 400


class TestLoginRoute:
    def test_success_returns_200(self, client):
        client.post('/api/register', json={'username': 'manager_1', 'password': 'mypassword'})
        r = client.post('/api/login', json={'username': 'manager_1', 'password': 'mypassword'})
        assert r.status_code == 200

    def test_wrong_password_returns_401(self, client):
        client.post('/api/register', json={'username': 'manager_1', 'password': 'mypassword'})
        r = client.post('/api/login', json={'username': 'manager_1', 'password': 'wrong!'})
        assert r.status_code == 401


class TestChangePasswordRoute:
    def test_success_returns_200(self, client):
        client.post('/api/register', json={'username': 'admin_test', 'password': 'oldpass123'})
        r = client.post('/api/change-password', json={
            'username': 'admin_test',
            'old_password': 'oldpass123',
            'new_password': 'newpass456'
        })
        assert r.status_code == 200

    def test_wrong_old_returns_400(self, client):
        client.post('/api/register', json={'username': 'admin_test', 'password': 'oldpass123'})
        r = client.post('/api/change-password', json={
            'username': 'admin_test',
            'old_password': 'WRONG',
            'new_password': 'newpass456'
        })
        assert r.status_code == 400