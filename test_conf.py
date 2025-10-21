import logging
import lib.config as Config
from dotenv import load_dotenv

logging.basicConfig(format="%(asctime)s %(message)s")
# conf = {"sf_day": -2}
try:
    c = Config.Config("conf_defaults.yaml")
except ValueError as e:
    # print(f"Error: {e}")
    logging.error(e)
    logging.debug("debug message")
    logging.info("info message")
    logging.warning("warn message")
    logging.error("error message")
    logging.critical("critical message")
    exit()

conf = c.get_conf()
print(conf)
# c = Config()
# c.get_conf()
