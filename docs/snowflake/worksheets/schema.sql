-- CREATE DATABASE SAVVIE_T3;

USE DATABASE SAVVIE_T3;
USE SCHEMA PUBLIC;

CREATE OR REPLACE TABLE LISTINGS_EXTRACT1
-- CREATE OR REPLACE TABLE LISTINGS_EXTRACT2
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
);

CREATE OR REPLACE TABLE PRODUCTS_EXPORT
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

-- CREATE OR REPLACE TABLE PRODUCTS_MERGE -- this is a stream and mods should be done to it, not replace it
CREATE OR REPLACE TABLE PRODUCTS_LOAD
(
  PRODUCT_ID varchar,
  SURROGATE_PRODUCT_ID varchar,
  BRAND varchar,
  CAT_L0 varchar,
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

CREATE STREAM PRODUCTS_STREAM ON TABLE PRODUCTS_MERGE;
-- DROP STREAM PRODUCTS_STREAM;

Entire tablestatus
Result row 1Stream PRODUCTS_STREAM successfully created.
Result row 2
Query Details
Query duration
274ms
Rows
1
Query ID
01b1bc8c-0604-e598-003f-4b07003de02e
status
100% filled

Sorted by descending