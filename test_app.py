import os
import tempfile
import unittest
from app import app
from database import get_db, init_db

class StudyFlowTests(unittest.TestCase):
    def setUp(self):
        self.db_fd, self.db_path = tempfile.mkstemp()
        app.config["TESTING"] = True
        import database
        database.DATABASE = self.db_path
        self.client = app.test_client()
        with app.app_context():
            init_db()

    def tearDown(self):
        os.close(self.db_fd)
        os.unlink(self.db_path)

    def test_dashboard_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"StudyFlow", response.data)

    def test_add_task(self):
        response = self.client.post("/tasks/add", data={
            "title": "Study Python", "subject": "Programming", "priority": "High"
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Study Python", response.data)

    def test_empty_title_is_rejected(self):
        response = self.client.post("/tasks/add", data={"title": "   "}, follow_redirects=True)
        self.assertIn(b"Task title is required", response.data)

if __name__ == "__main__":
    unittest.main()
