import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from src.app import activities, app


class UnregisterTests(unittest.TestCase):
    def setUp(self):
        self.activities = {
            "Chess Club": {
                "participants": ["student+test@example.com", "other@example.com",
                                 "student+test@example.com"]
            },
            "Art Club": {"participants": ["student+test@example.com"]},
        }
        self.patch = patch.dict(activities, self.activities, clear=True)
        self.patch.start()
        self.addCleanup(self.patch.stop)
        self.client = TestClient(app)

    def test_unregister_removes_all_matching_entries_only_from_selected_activity(self):
        response = self.client.delete(
            "/activities/Chess%20Club/signup",
            params={"email": "student+test@example.com"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(activities["Chess Club"]["participants"], ["other@example.com"])
        self.assertEqual(activities["Art Club"]["participants"], ["student+test@example.com"])

    def test_unknown_activity_or_participant_returns_not_found(self):
        for path, email in (
            ("/activities/Unknown/signup", "student+test@example.com"),
            ("/activities/Chess%20Club/signup", "missing@example.com"),
        ):
            with self.subTest(path=path):
                response = self.client.delete(path, params={"email": email})
                self.assertEqual(response.status_code, 404)

        self.assertEqual(len(activities["Chess Club"]["participants"]), 3)


if __name__ == "__main__":
    unittest.main()
