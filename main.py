import logging
from snowflake.snowpark import Session

from lib.config import Config
from lib.classes import Savvie

logging.basicConfig(format="%(asctime)s %(message)s")

try:
    # conf = Config("conf_defaults.yaml", {"sf_day": -7})
    conf = Config("conf_defaults.yaml")
except ValueError as e:
    logging.error(e)
    exit()

connect_params = conf.get_connect_params()

with Session.builder.configs(connect_params).create() as session:

    sv = Savvie(session, conf.get("sf_states"), conf.get("sf_day"))
    formated_date, cdate, weekday = sv.log.get_formated_day(conf.get("sf_day"))

    print(
        f"Processing date: {formated_date} weekday: {weekday} db: {conf.get('sf_database')} states: {conf.get('sf_states')}"
    )

    #
    # --------------------------------- Prepare tables --------------------------------------------
    #

    # Note: The PRODUCTS_MERGE table and PRODUCTS_STREAM stream are created prior to running this script
    # We could create a pre-processing script to create these tables prior to running this script
    # otherwise we would have to create them manually in Snowflake worksheet, which is ok too.

    print("\nPrepping tables...")
    sv.create_listings_extract_table("LISTINGS_EXTRACT1")
    sv.create_listings_extract_table("LISTINGS_EXTRACT2")
    sv.create_product_export_table()
    sv.create_product_load_table()
    sv.create_surrogate_product_table()
    sv.create_store_table(table_name="STORES")
    sv.create_store_table(table_name="STORES_EXPORT")

    #
    # --------------------------------- Extract Products ------------------------------------------
    #

    print("\nExtracting products...")
    sv.insert_into_listings_extract1()
    sv.insert_into_listings_extract2()
    sv.insert_into_products_export()
    sv.merge_into_products_merge()
    sv.merge_into_products_load()

    #
    # --------------------------------- Extract Stores --------------------------------------------
    #

    print("\nExtracting stores...")
    sv.insert_into_stores()
    sv.insert_into_stores_export()

    #
    # --------------------------------- Extract Surrogate Products --------------------------------
    #

    print(f"\nExtracting surrogate products...")
    sv.insert_into_surrogate_products()

    #
    # --------------------------------- Export Stores & Products ----------------------------------
    #

    # stores
    print("\nCopy into stages...")
    sv.copy_stores_into_stage()

    # products
    sv.copy_products_into_stage()

    # surrogate products
    sv.copy_surrogate_products_into_stage()

    print("\nSnowflake processing complete\n")

    session.close()
