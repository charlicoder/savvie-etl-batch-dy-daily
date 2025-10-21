from .utils import LogAnalytics, SnowFlakeQuery, DataType


class Savvie:

    def __init__(self, session, states, day=-1):
        self.day = int(day)
        self.states = states.split(",")
        self.log = LogAnalytics(session)
        self.session = SnowFlakeQuery(session)

    def use_database(self, db_name):
        query = f"""
            USE DATABASE {db_name}
        """
        try:
            data = self.session.run_query(query)
            print(f"Use database successfull!")
            return data
        except Exception as e:
            print(e)

    def create_banners_table(self):
        query = f"""
            CREATE OR REPLACE TEMP TABLE BANNERS (
                banner_id binary(200),
                chain varchar(200),
                banner_name varchar(200)
            )
        """
        try:
            data = self.session.run_query(query)
            return data
        except Exception as e:
            print(e)

    def create_store_table(self, table_name):
        query = f"""
            CREATE OR REPLACE TEMP TABLE {table_name} (
                store_id binary(500),
                chain varchar(500),
                banner_name varchar(500),
                banner_id binary(500),
                store_num varchar(500),
                shop_store_id varchar(500),
                name varchar(500),
                address varchar(2000),
                city varchar(500),
                state varchar(500),
                postal_code varchar(200),
                country varchar(500),
                home_url varchar(3000),
                store_url varchar(3000),
                phone varchar(500),
                lat float,
                lon float,
                active boolean,
                created TIMESTAMP_NTZ,
                updated TIMESTAMP_NTZ,
                channel_pickup boolean,
                channel_local_delivery boolean,
                channel_in_store boolean
            )
        """
        try:
            data = self.session.run_query(query)
            print(f"{table_name} table successfully created.")
            return data
        except Exception as e:
            print(e)

    def create_listings_extract_table(self, name):
        query = f"""
            CREATE OR REPLACE TEMP TABLE {name}
                (
                BRAND varchar,
                CAT_L0 varchar,
                CHANNEL_METHOD varchar,
                DAY timestamp_ntz(9),
                DESCRIPTION varchar,
                HOST varchar,
                IMAGE_URL varchar,
                PRICE_0_CLEARANCE boolean,
                PRICE_0_MULTIPLE number(38,0),
                PRICE_0_PRICE float,
                PRICE_0_PROMOTION boolean,
                PRICE_0_REDUCED boolean,
                PRICE_0_ROLLBACK boolean,
                PRICE_1_CLEARANCE boolean,
                PRICE_1_MULTIPLE number(38,0),
                PRICE_1_PRICE float,
                PRICE_1_PROMOTION boolean,
                PRICE_1_REDUCED boolean,
                PRICE_1_ROLLBACK boolean,
                PRICE_2_CLEARANCE boolean,
                PRICE_2_MULTIPLE number(38,0),
                PRICE_2_PRICE float,
                PRICE_2_PROMOTION boolean,
                PRICE_2_REDUCED boolean,
                PRICE_2_ROLLBACK boolean,
                PRICE_3_CLEARANCE boolean,
                PRICE_3_MULTIPLE number(38,0),
                PRICE_3_PRICE float,
                PRICE_3_PROMOTION boolean,
                PRICE_3_REDUCED boolean,
                PRICE_3_ROLLBACK boolean,
                PRODUCT_CODE varchar,
                PRODUCT_CODE_TYPE varchar,
                PRODUCT_INGREDIENTS varchar,
                PRODUCT_NUTRITION_INFO varchar,
                SIZE_TEXT varchar,
                SKU varchar,
                STORE_ID binary,
                SURROGATE_PRODUCT_ID binary,
                TITLE varchar
                )
            """
        try:
            data = self.session.run_query(query)
            print(f"{name} table successfully created.")
            return data
        except Exception as e:
            print(e)

    def create_product_export_table(self):
        query = f"""
            CREATE OR REPLACE TEMP TABLE PRODUCTS_EXPORT
                (
                BRAND varchar,
                CAT_L0 varchar,
                PRODUCT_ID varchar,
                SURROGATE_PRODUCT_ID varchar,
                DAY DATE,
                DESCRIPTION varchar,
                IMAGE_URL varchar,
                BEST_PRICE float,
                LIST_PRICE float,
                PROMO_PRICE float,
                PRICE_HASH varchar,
                PRODUCT_INGREDIENTS varchar,
                PRODUCT_NUTRITION_INFO varchar,
                SEARCH_DATA varchar,
                SIZE_TEXT varchar,
                STORE_ID binary,
                TITLE varchar
                );
            """
        try:
            data = self.session.run_query(query)
            print(f"PRODUCTS_EXPORT table successfully created.")
            return data
        except Exception as e:
            print(e)

    def create_product_load_table(self):
        query = f"""
            CREATE OR REPLACE TEMP TABLE PRODUCTS_LOAD
                (
                BRAND varchar,
                CAT_L0 varchar,
                PRODUCT_ID varchar,
                SURROGATE_PRODUCT_ID varchar,
                DAY DATE,
                DESCRIPTION varchar,
                IMAGE_URL varchar,
                BEST_PRICE float,
                LIST_PRICE float,
                PROMO_PRICE float,
                PRICE_HASH varchar,
                PRODUCT_INGREDIENTS varchar,
                PRODUCT_NUTRITION_INFO varchar,
                RECORD_DTE DATE,
                UPDATE_DTE DATE,
                SEARCH_DATA varchar,
                SIZE_TEXT varchar,
                STORE_ID binary,
                TITLE varchar
                );
            """
        try:
            data = self.session.run_query(query)
            print(f"PRODUCTS_EXPORT table successfully created.")
            return data
        except Exception as e:
            print(e)

    def create_product_stream(self):
        query = f"CREATE STREAM PRODUCTS_STREAM ON TABLE PRODUCTS_MERGE"
        try:
            data = self.session.run_query(query)
            print(f"PRODUCTS_STREAM successfully created!")
            return data
        except Exception as e:
            print(e)

    def create_surrogate_product_table(self):
        query = f"""
            CREATE OR REPLACE TEMP TABLE SURROGATE_PRODUCTS
                (
                DESCRIPTION varchar,
                IMAGE_URL varchar,
                SURROGATE_PRODUCT_ID binary,
                TITLE varchar
                );
            """
        try:
            data = self.session.run_query(query)
            print(f"SURROGATE_PRODUCTS table successfully created.")
            return data
        except Exception as e:
            print(e)

    def truncate_table(self, table_name):
        query = f"""TRUNCATE TABLE {table_name}"""
        try:
            self.session.run_query(query)
            print(f"{table_name} successfully truncated.")
        except Exception as e:
            print(e)

    def insert_into_listings_extract1(self):
        states_str = ", ".join([f"'{state}'" for state in self.states])

        query = f"""
            INSERT INTO LISTINGS_EXTRACT1 (
                BRAND, CAT_L0, CHANNEL_METHOD, DAY, DESCRIPTION, HOST, IMAGE_URL,
                PRICE_0_CLEARANCE, PRICE_0_MULTIPLE, PRICE_0_PRICE, PRICE_0_PROMOTION, PRICE_0_REDUCED, PRICE_0_ROLLBACK,
                PRICE_1_CLEARANCE, PRICE_1_MULTIPLE, PRICE_1_PRICE, PRICE_1_PROMOTION, PRICE_1_REDUCED, PRICE_1_ROLLBACK,
                PRICE_2_CLEARANCE, PRICE_2_MULTIPLE, PRICE_2_PRICE, PRICE_2_PROMOTION, PRICE_2_REDUCED, PRICE_2_ROLLBACK,
                PRICE_3_CLEARANCE, PRICE_3_MULTIPLE, PRICE_3_PRICE, PRICE_3_PROMOTION, PRICE_3_REDUCED, PRICE_3_ROLLBACK,
                PRODUCT_CODE, PRODUCT_CODE_TYPE, PRODUCT_INGREDIENTS, PRODUCT_NUTRITION_INFO, SIZE_TEXT, SKU,
                STORE_ID, SURROGATE_PRODUCT_ID, TITLE
            )
            SELECT 
                BRAND, CAT_L0, CHANNEL_METHOD, DAY, DESCRIPTION, HOST, IMAGE_URL,
                PRICE_0_CLEARANCE, PRICE_0_MULTIPLE, PRICE_0_PRICE, PRICE_0_PROMOTION, PRICE_0_REDUCED, PRICE_0_ROLLBACK,
                PRICE_1_CLEARANCE, PRICE_1_MULTIPLE, PRICE_1_PRICE, PRICE_1_PROMOTION, PRICE_1_REDUCED, PRICE_1_ROLLBACK,
                PRICE_2_CLEARANCE, PRICE_2_MULTIPLE, PRICE_2_PRICE, PRICE_2_PROMOTION, PRICE_2_REDUCED, PRICE_2_ROLLBACK,
                PRICE_3_CLEARANCE, PRICE_3_MULTIPLE, PRICE_3_PRICE, PRICE_3_PROMOTION, PRICE_3_REDUCED, PRICE_3_ROLLBACK,
                PRODUCT_CODE, PRODUCT_CODE_TYPE, PRODUCT_INGREDIENTS, PRODUCT_NUTRITION_INFO, SIZE_TEXT, SKU,
                l.STORE_ID, SURROGATE_PRODUCT_ID, TITLE
            FROM DATASEMBLY_DIRECT_SHARE.SHARED.LISTINGS_WEEKLY l
            JOIN DATASEMBLY_DIRECT_SHARE.SHARED.STORES s ON s.STORE_ID = l.STORE_ID
            WHERE DAY = DATEADD(DAY, {self.day}, CURRENT_DATE())
            AND STATE IN ({states_str})
            -- limit 3000
            """
        try:
            result, total_time = self.session.run_query(query)
            data = self.log.set_log_data(
                self.day,
                result,
                total_time,
                DataType.PRODUCT.value,
                1,
                "insert into table: LISTINGS_EXTRACT1",
            )
            self.log.log(data)

            print(f"{result[0][0]} records inserted into LISTINGS_EXTRACT1")
            return result, self.day
        except Exception as e:
            print(e)

    def insert_into_listings_extract2(self):
        query = f"""
            INSERT INTO LISTINGS_EXTRACT2
                SELECT * FROM LISTINGS_EXTRACT1 i
                QUALIFY ROW_NUMBER() OVER (
                    PARTITION BY HOST, STORE_ID, PRODUCT_CODE, SKU
                    ORDER BY DAY DESC
                ) = 1
            """
        try:
            result, total_time = self.session.run_query(query)
            data = self.log.set_log_data(
                self.day,
                result,
                total_time,
                DataType.PRODUCT.value,
                2,
                "insert into table: LISTINGS_EXTRACT2",
            )
            self.log.log(data)

            print(f"{result[0][0]} records inserted into LISTINGS_EXTRACT2")
            return result, self.day
        except Exception as e:
            print(e)

    def insert_into_products_export(self):
        query = f"""
            INSERT INTO PRODUCTS_EXPORT (
                PRODUCT_ID,
                SURROGATE_PRODUCT_ID,
                BRAND,
                CAT_L0,
                DAY,
                DESCRIPTION,
                IMAGE_URL,
                BEST_PRICE,
                LIST_PRICE,
                PROMO_PRICE,
                PRICE_HASH,
                PRODUCT_INGREDIENTS,
                PRODUCT_NUTRITION_INFO,
                SEARCH_DATA,
                SIZE_TEXT,
                STORE_ID,
                TITLE
            )
            SELECT
                md5(hash(STORE_ID,PRODUCT_CODE,SURROGATE_PRODUCT_ID)) AS PRODUCT_ID,
                to_varchar(SURROGATE_PRODUCT_ID),
                BRAND,
                CAT_L0,
                DAY,
                DESCRIPTION,
                IMAGE_URL,
            
                CASE
                WHEN PRICE_3_PRICE IS NOT NULL AND (PRICE_3_ROLLBACK OR PRICE_3_PROMOTION OR PRICE_3_REDUCED OR PRICE_3_CLEARANCE) THEN PRICE_3_PRICE / COALESCE(PRICE_3_MULTIPLE,1)
                WHEN PRICE_2_PRICE IS NOT NULL AND (PRICE_2_ROLLBACK OR PRICE_2_PROMOTION OR PRICE_2_REDUCED OR PRICE_2_CLEARANCE) THEN PRICE_2_PRICE / COALESCE(PRICE_2_MULTIPLE,1)
                WHEN PRICE_1_PRICE IS NOT NULL AND (PRICE_1_ROLLBACK OR PRICE_1_PROMOTION OR PRICE_1_REDUCED OR PRICE_1_CLEARANCE) THEN PRICE_1_PRICE / COALESCE(PRICE_1_MULTIPLE,1)
                WHEN PRICE_0_PRICE IS NOT NULL AND (PRICE_0_ROLLBACK OR PRICE_0_PROMOTION OR PRICE_0_REDUCED OR PRICE_0_CLEARANCE) THEN PRICE_0_PRICE / COALESCE(PRICE_0_MULTIPLE,1)
                WHEN PRICE_0_PRICE IS NOT NULL AND NOT (PRICE_0_ROLLBACK OR PRICE_0_PROMOTION OR PRICE_0_REDUCED OR PRICE_0_CLEARANCE) THEN PRICE_0_PRICE / COALESCE(PRICE_0_MULTIPLE,1)
                WHEN PRICE_1_PRICE IS NOT NULL AND NOT (PRICE_1_ROLLBACK OR PRICE_1_PROMOTION OR PRICE_1_REDUCED OR PRICE_1_CLEARANCE) THEN PRICE_1_PRICE / COALESCE(PRICE_1_MULTIPLE,1)
                WHEN PRICE_2_PRICE IS NOT NULL AND NOT (PRICE_2_ROLLBACK OR PRICE_2_PROMOTION OR PRICE_2_REDUCED OR PRICE_2_CLEARANCE) THEN PRICE_2_PRICE / COALESCE(PRICE_2_MULTIPLE,1)
                WHEN PRICE_3_PRICE IS NOT NULL AND NOT (PRICE_3_ROLLBACK OR PRICE_3_PROMOTION OR PRICE_3_REDUCED OR PRICE_3_CLEARANCE) THEN PRICE_3_PRICE / COALESCE(PRICE_3_MULTIPLE,1)
                ELSE NULL 
                END AS BEST_PRICE,
            
                CASE
                WHEN PRICE_0_PRICE IS NOT NULL AND NOT (PRICE_0_PROMOTION  OR PRICE_0_ROLLBACK OR PRICE_0_REDUCED OR PRICE_0_CLEARANCE) THEN PRICE_0_PRICE/COALESCE(PRICE_0_MULTIPLE, 1)
                WHEN PRICE_1_PRICE IS NOT NULL AND NOT (PRICE_1_PROMOTION  OR PRICE_1_ROLLBACK OR PRICE_1_REDUCED OR PRICE_1_CLEARANCE) THEN PRICE_1_PRICE/COALESCE(PRICE_1_MULTIPLE, 1)
                WHEN PRICE_2_PRICE IS NOT NULL AND NOT (PRICE_2_PROMOTION  OR PRICE_2_ROLLBACK OR PRICE_2_REDUCED OR PRICE_2_CLEARANCE) THEN PRICE_2_PRICE/COALESCE(PRICE_2_MULTIPLE, 1)
                WHEN PRICE_3_PRICE IS NOT NULL AND NOT (PRICE_3_PROMOTION  OR PRICE_3_ROLLBACK OR PRICE_3_REDUCED OR PRICE_3_CLEARANCE) THEN PRICE_3_PRICE/COALESCE(PRICE_3_MULTIPLE, 1)
                ELSE NULL 
                END AS LIST_PRICE,
            
                CASE
                WHEN PRICE_3_PRICE IS NOT NULL AND (PRICE_3_ROLLBACK OR PRICE_3_PROMOTION OR PRICE_3_REDUCED OR PRICE_3_CLEARANCE) THEN PRICE_3_PRICE / COALESCE(PRICE_3_MULTIPLE,1)
                WHEN PRICE_2_PRICE IS NOT NULL AND (PRICE_2_ROLLBACK OR PRICE_2_PROMOTION OR PRICE_2_REDUCED OR PRICE_2_CLEARANCE) THEN PRICE_2_PRICE / COALESCE(PRICE_2_MULTIPLE,1)
                WHEN PRICE_1_PRICE IS NOT NULL AND (PRICE_1_ROLLBACK OR PRICE_1_PROMOTION OR PRICE_1_REDUCED OR PRICE_1_CLEARANCE) THEN PRICE_1_PRICE / COALESCE(PRICE_1_MULTIPLE,1)
                WHEN PRICE_0_PRICE IS NOT NULL AND (PRICE_0_ROLLBACK OR PRICE_0_PROMOTION OR PRICE_0_REDUCED OR PRICE_0_CLEARANCE) THEN PRICE_0_PRICE / COALESCE(PRICE_0_MULTIPLE,1)
                ELSE NULL 
                END AS PROMO_PRICE,
                md5(hash(BEST_PRICE,LIST_PRICE,PROMO_PRICE,PRICE_0_PRICE,PRICE_1_PRICE,PRICE_2_PRICE,PRICE_3_PRICE)) AS PRICE_HASH,
            
                PRODUCT_INGREDIENTS,
                PRODUCT_NUTRITION_INFO,
                CONCAT(COALESCE(TITLE, ''), ' @@ ', COALESCE(DESCRIPTION, '')) AS SEARCH_DATA,
                SIZE_TEXT,
                STORE_ID,
                TITLE
            FROM LISTINGS_EXTRACT2
            """
        try:
            result, total_time = self.session.run_query(query)
            data = self.log.set_log_data(
                self.day,
                result,
                total_time,
                DataType.PRODUCT.value,
                3,
                "insert into table: PRODUCTS_EXPORT",
            )
            self.log.log(data)

            print(f"{result[0][0]} records inserted into PRODUCTS_EXPORT")
            return result, self.day
        except Exception as e:
            print(e)

    def merge_into_products_merge(self):
        query = f"""
            MERGE INTO PRODUCTS_MERGE m USING PRODUCTS_EXPORT e ON m.PRODUCT_ID = e.PRODUCT_ID
            WHEN MATCHED AND m.PRICE_HASH != e.PRICE_HASH THEN 
                UPDATE SET 
                m.BEST_PRICE = e.BEST_PRICE,
                m.LIST_PRICE = e.LIST_PRICE,
                m.PROMO_PRICE = e.PROMO_PRICE,
                m.PRICE_HASH = e.PRICE_HASH,
                m.UPDATE_DTE = CURRENT_DATE
            WHEN NOT MATCHED THEN
                INSERT (
                PRODUCT_ID,
                SURROGATE_PRODUCT_ID,
                BRAND,
                CAT_L0,
                DAY,
                DESCRIPTION,
                IMAGE_URL,
                BEST_PRICE,
                LIST_PRICE,
                PROMO_PRICE,
                PRICE_HASH,
                PRODUCT_INGREDIENTS,
                PRODUCT_NUTRITION_INFO,
                RECORD_DTE,
                SEARCH_DATA,
                SIZE_TEXT,
                STORE_ID,
                TITLE
                ) 
                VALUES (
                e.PRODUCT_ID,
                e.SURROGATE_PRODUCT_ID,
                e.BRAND,
                e.CAT_L0,
                e.DAY,
                e.DESCRIPTION,
                e.IMAGE_URL,
                e.BEST_PRICE,
                e.LIST_PRICE,
                e.PROMO_PRICE,
                e.PRICE_HASH,
                e.PRODUCT_INGREDIENTS,
                e.PRODUCT_NUTRITION_INFO,
                CURRENT_DATE,
                e.SEARCH_DATA,
                e.SIZE_TEXT,
                e.STORE_ID,
                e.TITLE
                )
            """
        try:

            result, total_time = self.session.run_query(query)
            data = self.log.set_log_data(
                self.day,
                result,
                total_time,
                DataType.PRODUCT.value,
                4,
                "merge into table: PRODUCTS_MERGE",
            )
            self.log.log(data)

            print(f"{result[0][0]} records merged into PRODUCTS_MERGE")
            return result, self.day
        except Exception as e:
            print(e)

    def merge_into_products_load(self):
        query = f"""
            MERGE INTO PRODUCTS_LOAD AS l
            USING (SELECT * FROM PRODUCTS_STREAM WHERE NOT (metadata$action = 'DELETE' AND metadata$isupdate = TRUE)) AS s
            ON s.PRODUCT_ID = l.PRODUCT_ID
            WHEN MATCHED AND s.metadata$action = 'INSERT' AND s.metadata$isupdate THEN
                UPDATE SET
                l.BEST_PRICE = s.BEST_PRICE,
                l.LIST_PRICE = s.LIST_PRICE,
                l.PROMO_PRICE = s.PROMO_PRICE
            WHEN MATCHED AND s.metadata$action = 'DELETE' THEN DELETE
            WHEN NOT MATCHED AND s.metadata$action = 'INSERT' THEN
                INSERT (
                PRODUCT_ID,
                SURROGATE_PRODUCT_ID,
                BRAND,
                CAT_L0,
                DAY,
                DESCRIPTION,
                IMAGE_URL,
                BEST_PRICE,
                LIST_PRICE,
                PROMO_PRICE,
                PRICE_HASH,
                PRODUCT_INGREDIENTS,
                PRODUCT_NUTRITION_INFO,
                RECORD_DTE,
                UPDATE_DTE,
                SEARCH_DATA,
                SIZE_TEXT,
                STORE_ID,
                TITLE
                ) 
                VALUES (
                s.PRODUCT_ID,
                s.SURROGATE_PRODUCT_ID,
                s.BRAND,
                s.CAT_L0,
                s.DAY,
                s.DESCRIPTION,
                s.IMAGE_URL,
                s.BEST_PRICE,
                s.LIST_PRICE,
                s.PROMO_PRICE,
                s.PRICE_HASH,
                s.PRODUCT_INGREDIENTS,
                s.PRODUCT_NUTRITION_INFO,
                s.RECORD_DTE,
                s.UPDATE_DTE,
                s.SEARCH_DATA,
                s.SIZE_TEXT,
                s.STORE_ID,
                s.TITLE
                )
            """
        try:
            result, total_time = self.session.run_query(query)
            data = self.log.set_log_data(
                self.day,
                result,
                total_time,
                DataType.PRODUCT.value,
                5,
                "merge into table: PRODUCTS_LOAD",
            )
            self.log.log(data)

            print(f"{result[0][0]} records merged into PRODUCTS_LOAD")
            return result, self.day
        except Exception as e:
            print(e)

    def copy_products_into_stage(self, overwrite=False):
        query = f"""
            COPY INTO @S3_STAGE_PRODUCTS/ FROM (
                SELECT OBJECT_CONSTRUCT(
                    'productId', PRODUCT_ID,
                    'surrogateProductId', SURROGATE_PRODUCT_ID,
                    'brand', BRAND,
                    'category', CAT_L0,
                    'day', DAY,
                    'description', DESCRIPTION,
                    'imageUrl', IMAGE_URL,
                    'ingredients', PRODUCT_INGREDIENTS,
                    'bestPrice', BEST_PRICE,
                    'listPrice', LIST_PRICE,
                    'promoPrice', PROMO_PRICE,
                    'nutritionInfo', PRODUCT_NUTRITION_INFO,
                    'recordDate', RECORD_DTE,
                    'updateDate', UPDATE_DTE,
                    'searchData', SEARCH_DATA,
                    'sizeText', SIZE_TEXT,
                    'storeId', STORE_ID,
                    'title', TITLE
                ) from PRODUCTS_LOAD
            ) 
            overwrite = {overwrite}
            max_file_size=12000000
            """

        try:
            result, total_time = self.session.run_query(query)
            data = self.log.set_log_data(
                self.day,
                result,
                total_time,
                DataType.PRODUCT.value,
                6,
                "copy products into stage: S3_STAGE_PRODUCTS",
            )
            self.log.log(data)

            print(f"{result[0][0]} product records copied into S3_STAGE_PRODUCTS")
            return result, self.day
        except Exception as e:
            print(e)

    def insert_banners(self):
        query = (
            f"INSERT INTO BANNERS SELECT * FROM DATASEMBLY_DIRECT_SHARE.SHARED.BANNERS;"
        )

        try:
            result, total_time = self.session.run_query(query)
            data = self.log.set_log_data(
                self.day,
                result,
                total_time,
                DataType.BANNER.value,
                1,
                "insert into table: BANNERS",
            )
            self.log.log(data)

            print(f"{result[0][0]} banners records copied into S3_STAGE_BANNERS_STORES")
            return result, self.day
        except Exception as e:
            print(e)

    def copy_banners_into_stage(self):
        query = f"""
        COPY INTO @S3_STAGE_BANNERS_STORES/banners/banners.json.gz FROM (
            SELECT OBJECT_CONSTRUCT(
                'bannerId', banner_id,
                'chain', chain,
                'bannerName', banner_name
            ) FROM BANNERS
        )
        single = true
        overwrite = true;
        """

        try:
            result, total_time = self.session.run_query(query)
            data = self.log.set_log_data(
                self.day,
                result,
                total_time,
                DataType.BANNER.value,
                2,
                "copy banners into stage: S3_STAGE_BANNERS_STORES",
            )
            self.log.log(data)

            print(f"copy banners into stage: S3_STAGE_BANNERS_STORES successful")
            return result, self.day
        except Exception as e:
            print(e)

    def insert_into_stores(self):
        query = (
            f"INSERT INTO STORES SELECT * FROM DATASEMBLY_DIRECT_SHARE.SHARED.STORES;"
        )

        try:
            result, total_time = self.session.run_query(query)
            data = self.log.set_log_data(
                self.day,
                result,
                total_time,
                DataType.STORE.value,
                1,
                "insert into table: STORES",
            )
            self.log.log(data)

            print(f"{result[0][0]} records inserted into STORES")
            return result, self.day
        except Exception as e:
            print(e)

    def insert_into_stores_export(self):
        query = f"INSERT INTO STORES_EXPORT SELECT * FROM STORES s WHERE s.STORE_ID IN (SELECT DISTINCT STORE_ID FROM PRODUCTS_MERGE);"

        try:
            result, total_time = self.session.run_query(query)
            data = self.log.set_log_data(
                self.day,
                result,
                total_time,
                DataType.STORE.value,
                2,
                "insert into table: STORES_EXPORT",
            )
            self.log.log(data)

            print(f"{result[0][0]} records inserted into STORES_EXPORT")
            return result, self.day
        except Exception as e:
            print(e)

    def copy_stores_into_stage(self):
        query = f"""
        COPY INTO @S3_STAGE_BANNERS_STORES/stores/stores.json.gz FROM (
        SELECT OBJECT_CONSTRUCT(
            '_id', STORE_ID,
            'active', ACTIVE,
            'address', ADDRESS,
            'bannerId', BANNER_ID,
            'bannerName', BANNER_NAME,
            'chain', CHAIN,
            'city', CITY,
            'country', COUNTRY,
            'lat', LAT,
            'lon', LON,
            'name', NAME,
            'postalCode', POSTAL_CODE,
            'state', STATE,
            'storeUrl', STORE_URL
        ) FROM STORES_EXPORT
        ) 
        single=true
        overwrite = true;
        """

        try:
            result, total_time = self.session.run_query(query)
            data = self.log.set_log_data(
                self.day,
                result,
                total_time,
                DataType.STORE.value,
                3,
                "copy stores into stage: S3_STAGE_BANNERS_STORES",
            )
            self.log.log(data)

            print(f"{result[0][0]} store records copied into S3_STAGE_BANNERS_STORES")
            return result, self.day
        except Exception as e:
            print(e)

    def insert_into_surrogate_products(self):
        query = f"""
        INSERT INTO SURROGATE_PRODUCTS (
        DESCRIPTION,
        IMAGE_URL,
        SURROGATE_PRODUCT_ID,
        TITLE
        ) SELECT DESCRIPTION, IMAGE_URL, SURROGATE_PRODUCT_ID, TITLE
        FROM PRODUCTS_LOAD
        GROUP BY DESCRIPTION, IMAGE_URL, SURROGATE_PRODUCT_ID, TITLE
        ;
        """

        try:
            result, total_time = self.session.run_query(query)
            data = self.log.set_log_data(
                self.day,
                result,
                total_time,
                DataType.SURROGATE_PRODUCT.value,
                1,
                "insert into table: SURROGATE_PRODUCTS",
            )
            self.log.log(data)

            print(f"{result[0][0]} records inserted into SURROGATE_PRODUCTS")
            return result, self.day
        except Exception as e:
            print(e)

    def copy_surrogate_products_into_stage(self):
        query = f"""
        COPY INTO @S3_STAGE_SURROGATE_PRODUCTS/ FROM (
            SELECT OBJECT_CONSTRUCT(
                'description', DESCRIPTION,
                'imageUrl', IMAGE_URL,
                'surrogateProductId', SURROGATE_PRODUCT_ID,
                'title', TITLE
            ) from SURROGATE_PRODUCTS
        )
        overwrite = true
        max_file_size=12000000
        -- max_file_size=2097152; -- 2mb
        -- max_file_size=20480;
        """

        try:
            result, total_time = self.session.run_query(query)
            data = self.log.set_log_data(
                self.day,
                result,
                total_time,
                DataType.SURROGATE_PRODUCT.value,
                2,
                "copy surrogate products into stage: S3_STAGE_SURROGATE_PRODUCTS",
            )
            self.log.log(data)

            print(
                f"{result[0][0]} surrogate products copied into S3_STAGE_SURROGATE_PRODUCTS"
            )
            return result, self.day
        except Exception as e:
            print(e)
