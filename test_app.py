
import unittest
from app import app


class TestSupportTicketTracker(unittest.TestCase):

    def setUp(self):
        # Create a test client for our Flask application
        self.client = app.test_client()

    def test_homepage_loads_successfully(self):
        # Check that the homepage returns HTTP 200
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_homepage_contains_title(self):
        # Check that the homepage displays the correct title
        response = self.client.get("/")
        self.assertIn(b"Mini Support Ticket Tracker", response.data)

    def test_homepage_displays_ticket_ids(self):
        # Check that all three ticket IDs appear on the page
        response = self.client.get("/")
        self.assertIn(b"TKT001", response.data)
        self.assertIn(b"TKT002", response.data)
        self.assertIn(b"TKT003", response.data)

    def test_health_endpoint(self):
        # Check that the health endpoint works
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, b"Application is healthy!")


if __name__ == "__main__":
    unittest.main()
