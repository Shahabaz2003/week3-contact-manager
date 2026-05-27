import unittest
from contacts_manager import validate_phone, validate_email, search_contacts

class TestContactManager(unittest.TestCase):
    def test_phone(self):
        self.assertTrue(validate_phone("+1 (234) 567-8900")[0])
        self.assertFalse(validate_phone("12345")[0])

    def test_email(self):
        self.assertTrue(validate_email("test@example.com"))
        self.assertFalse(validate_email("invalid-email"))

    def test_search(self):
        mock_db = {"Rahul Sharma": {"group": "Friends", "phone": "1234567890"}}
        self.assertIn("Rahul Sharma", search_contacts(mock_db, "rahul"))

if __name__ == "__main__":
    unittest.main()