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
    formated_date, cdate, weekday = sv.log.get_formated_day(conf.get("sf_day"))

    print(f"\nformated_date: {formated_date}")
    print(f"cdate: {cdate}")
    print(f"weekday: {weekday}\n")

    session.close()
