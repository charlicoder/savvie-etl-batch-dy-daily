USE DATABASE SAVVIE_T3;
USE SCHEMA PUBLIC;

-- json file format
CREATE OR REPLACE FILE FORMAT DY_JSON_FORMAT
  type = json
  null_if = ('')
  compression = gzip;

-- products source -- production environment -- savviestage AWS account
-- CREATE OR REPLACE STAGE SAVVIE_T3.PUBLIC.DY_JSON_EXPORT_PROD
--   url='s3://dy-export-source-prod/' 
--   credentials=(aws_key_id='[replace with id]' aws_secret_key='[replace with key]')
--   file_format=dy_json_format;

-- products source -- test environment -- savviestage AWS account
CREATE OR REPLACE STAGE SAVVIE_T3.PUBLIC.DY_JSON_EXPORT_TEST
  url='s3://dy-export-source-test/' 
  credentials=(aws_key_id='[replace with id]' aws_secret_key='[replace with key]')
  file_format=dy_json_format;

-- production stage for savviestage AWS account for banner and store export
-- CREATE OR REPLACE STAGE SAVVIE_T3.PUBLIC.DY_JSON_EXPORT_OTHER_PROD
--   url='s3://dy-export-other-source-prod/' 
--   credentials=(aws_key_id='[replace with id]' aws_secret_key='[replace with key]')
--   file_format=dy_json_format;

-- production stage for savviestage AWS account for banner and store export
CREATE OR REPLACE STAGE SAVVIE_T3.PUBLIC.DY_JSON_EXPORT_OTHER_TEST
  url='s3://dy-export-other-source-test/' 
  credentials=(aws_key_id='[replace with id]' aws_secret_key='[replace with key]')
  file_format=dy_json_format;
 

-- DROP STAGE SAVVIE_T2.PUBLIC.DY_JSON_EXPORT_PRODUCTS_PROD;
  
list @DY_JSON_EXPORT_TEST;

SHOW FILE FORMATS;
SHOW STAGES;