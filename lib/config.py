import os
import json
from dotenv import load_dotenv
import yaml
import boto3
from botocore.exceptions import ClientError

from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import serialization


class Config:
    # the envronment variables and the default configuration values will be merged and compose the final configuration
    # with the exception of the override_conf; a dictionary of key-value pairs that will override the default configuration
    def __init__(self, default_conf_fp="", override_conf={}):
        self.conf = {}
        self._load_default_conf(default_conf_fp)
        self._set_override_conf(override_conf)
        self._load_env_vars()
        self._fetch_secrets()

    def _load_default_conf(self, default_conf_fp):
        # Load the default configuration
        with open(default_conf_fp, "r") as f:
            try:
                self.conf = yaml.safe_load(f)
            except yaml.YAMLError as exc:
                raise ValueError(f"exception: {exc}")
                exit()

    def _set_override_conf(self, override_conf):
        # Set any override values
        for key in override_conf:
            self.conf[key] = override_conf[key]

    def _load_env_vars(self):
        # test and set required environment variables

        # We're using the .env file to test locally expecting that the ENV_STAGE environment
        # variable is not set.
        if not "ENV_STAGE" in os.environ:
            load_dotenv()

        if not "DB_NAME" in os.environ:
            raise ValueError("DB_NAME is not set in the environment variables")
            exit()

        if not "DB_USER" in os.environ:
            raise ValueError("DB_USER is not set in the environment variables")
            exit()

        if not "STATES" in os.environ:
            raise ValueError("STATES is not set in the environment variables")
            exit()

        if not "WAREHOUSE" in os.environ:
            raise ValueError("WAREHOUSE is not set in the environment variables")
            exit()

        self.conf["sf_database"] = os.environ["DB_NAME"]
        self.conf["sf_user"] = os.environ["DB_USER"]
        self.conf["sf_states"] = os.environ["STATES"]
        self.conf["sf_warehouse"] = os.environ["WAREHOUSE"]

    def _fetch_secrets(self):

        secret_password_key = "password"
        # get the RSA private key from AWS Secrets Manager
        if not "secret_key_name" in self.conf:
            raise ValueError("secret_key_name is not set in the configuration")
            exit()

        if not "secret_password_name" in self.conf:
            raise ValueError("secret_password_name is not set in the configuration")
            exit()

        session = boto3.session.Session()
        client = session.client(service_name="secretsmanager")

        # get the RSA key name
        secret_name = self.conf["secret_key_name"]
        try:
            value_response = client.get_secret_value(SecretId=secret_name)
        except ClientError as e:
            raise ValueError(f"exception: {e}")
            exit()
        self.conf["sf_rsa_key"] = value_response["SecretString"]

        # get the RSA password
        secret_name = self.conf["secret_password_name"]
        try:
            value_response = client.get_secret_value(SecretId=secret_name)
        except ClientError as e:
            raise ValueError(f"exception: {e}")
            exit()

        json_data = json.loads(value_response["SecretString"])
        self.conf["sf_rsa_password"] = json_data[secret_password_key]

    def get(self, key):
        return self.conf[key]

    def get_conf(self):
        ret = {}
        sorted_keys = sorted(self.conf.keys())
        for key in sorted_keys:
            ret[key] = self.conf[key]
        return ret

    def get_connect_params(self):
        key = self.get("sf_rsa_key")

        p_key = serialization.load_pem_private_key(
            key.encode(),
            password=self.get("sf_rsa_password").encode(),
            backend=default_backend(),
        )

        pkb = p_key.private_bytes(
            encoding=serialization.Encoding.DER,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption(),
        )

        return {
            "user": self.get("sf_user"),
            "private_key": pkb,
            "account": self.get("sf_account"),
            "warehouse": self.get("sf_warehouse"),
            "database": self.get("sf_database"),
            "schema": self.get("sf_schema"),
        }
