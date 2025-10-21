import logging
from snowflake.snowpark import Session

from lib.config import Config
from lib.classes import Savvie

logging.basicConfig(format="%(asctime)s %(message)s")

try:
    conf = Config("conf_defaults.yaml")
except ValueError as e:
    logging.error(e)
    exit()

connect_params = conf.get_connect_params()

with Session.builder.configs(connect_params).create() as session:

    sv = Savvie(session, conf.get("sf_states"), conf.get("sf_day"))

    print("\nPrepping table...")
    sv.create_banners_table()

    print("Inserting banners...")
    sv.insert_banners()

    print("Copy into stage...\n")
    sv.copy_banners_into_stage()

    session.close()
