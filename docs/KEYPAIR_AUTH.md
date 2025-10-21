# Key-pair Authentication

[Snowflake Key-pair authentication docs](https://docs.snowflake.com/en/user-guide/key-pair-auth#configuring-key-pair-authentication)

Steps to configure Key-pair authentication:

1. Create a public/private key pair

```bash
# production keypair
openssl genrsa 2048 | openssl pkcs8 -topk8 -v2 des3 -inform PEM -out prod_key.p8
openssl rsa -in prod_key.p8 -pubout -out prod_key.pub

# stage keypair
openssl genrsa 2048 | openssl pkcs8 -topk8 -v2 des3 -inform PEM -out stage_key.p8
openssl rsa -in stage_key.p8 -pubout -out stage_key.pub

# develop keypair
openssl genrsa 2048 | openssl pkcs8 -topk8 -v2 des3 -inform PEM -out develop_key.p8
openssl rsa -in develop_key.p8 -pubout -out develop_key.pub
```

Make sure to copy the password used to generate the key pair. You will need it later.
Currently, they are located in the .keys/passwords.md file.

Test pubic key fingerprint
  
```bash
openssl rsa -pubin -in rsa_key.pub -outform DER | openssl dgst -sha256 -binary | openssl enc -base64
```
