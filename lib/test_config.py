import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from lib.config import Config


class TestConfig(unittest.TestCase):
    def setUp(self):
        self.conf = Config("../conf_defaults.yaml")

    def test_init(self):
        self.assertIsNotNone(self.conf.conf)

    def test_get(self):
        self.assertIsNotNone(self.conf.get("sf_database"))
        self.assertEqual(self.conf.get("sf_database"), os.environ["DB_NAME"])

    def test_get_conf(self):
        self.assertIsNotNone(self.conf.get_conf())

    def test_get_conf_default_value(self):
        self.assertIsNotNone(self.conf.get("sf_day"))

    def test_get_rsa_key(self):
        self.assertIsNotNone(self.conf.get("sf_rsa_key"))

    def test_get_rsa_password(self):
        self.assertIsNotNone(self.conf.get("sf_rsa_password"))

    def test_override(self):
        override_conf = {"sf_day": -2}
        conf = Config("../conf_defaults.yaml", override_conf)
        self.assertEqual(conf.get("sf_day"), -2)


if __name__ == "__main__":
    unittest.main()
