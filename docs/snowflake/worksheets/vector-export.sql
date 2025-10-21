-- =============================================
-- ====== CREATE TABLES AND STAGE ==============
-- =============================================
CREATE OR REPLACE TABLE VECTOR_EXPORT
(
  DESCRIPTION varchar,
  IMAGE_URL varchar,
  SURROGATE_PRODUCT_ID binary,
  TITLE varchar
);

-- test environment -- savviestage AWS account -- vector data export
CREATE OR REPLACE STAGE SAVVIE_T3.PUBLIC.DY_JSON_EXPORT_VECTOR_TEST
  url='s3://dy-export-vector-test/'
  credentials=(aws_key_id='' aws_secret_key='')
  file_format=dy_json_format;

-- =============================================
-- ================ PROCESS ====================
-- =============================================
TRUNCATE TABLE VECTOR_EXPORT;
INSERT INTO VECTOR_EXPORT (
  DESCRIPTION,
  IMAGE_URL,
  SURROGATE_PRODUCT_ID,
  TITLE
) SELECT DESCRIPTION, IMAGE_URL, SURROGATE_PRODUCT_ID, TITLE
  FROM PRODUCTS_LOAD
  GROUP BY DESCRIPTION, IMAGE_URL, SURROGATE_PRODUCT_ID, TITLE
  -- GROUP BY SURROGATE_PRODUCT_ID
  -- LIMIT 100
; -- 17160

COPY INTO @SAVVIE_T3.PUBLIC.DY_JSON_EXPORT_VECTOR_TEST FROM ( -- test env
  SELECT OBJECT_CONSTRUCT(
    'description', DESCRIPTION,
    'imageUrl', IMAGE_URL,
    'surrogateProductId', SURROGATE_PRODUCT_ID,
    'title', TITLE
  ) from VECTOR_EXPORT
)
overwrite = false
-- max_file_size=12000000;
-- max_file_size=2097152; -- 2mb
max_file_size=20480; -- 20KB

-- =============================================
-- ================ TESTING ====================
-- =============================================
LIST @DY_JSON_EXPORT_VECTOR_TEST;

SHOW FILE FORMATS;
SHOW STAGES;

SELECT COUNT(1) FROM VECTOR_EXPORT; --

SELECT SURROGATE_PRODUCT_ID, SEARCH_DATA
FROM PRODUCTS_LOAD
GROUP BY SURROGATE_PRODUCT_ID, SEARCH_DATA
LIMIT 100
-- GROUP BY SURROGATE_PRODUCT_ID
;

SELECT COUNT(1) FROM VECTOR_EXPORT; --

SELECT COUNT(DISTINCT SURROGATE_PRODUCT_ID)
FROM PRODUCTS_LOAD
; -- 36133

SELECT * FROM PRODUCTS_LOAD
LIMIT 10
;
