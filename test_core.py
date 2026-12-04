import unittest
from core import audit_env

class TestEnvDoctor(unittest.TestCase):
    def test_missing_and_leak(self):
        res = audit_env("PORT=3000\nAPI_KEY=AKIAIOSFODNN7EXAMPLE", "PORT=3000\nAPI_KEY=\nDB_HOST=")
        self.assertFalse(res["valid"])
        self.assertEqual(res["missing_keys"], ["DB_HOST"])
        self.assertTrue(any(x["key"] == "API_KEY" for x in res["sensitive_keys"]))

if __name__ == "__main__":
    unittest.main()
