# SSO via SAML for Django and Fast API



## Getting started

### 1. Setup Keycloak
Configuration [manual](https://www.keycloak.org/getting-started/getting-started-docker) used

1. Run docker 
    ```bash
      docker compose up -d
    ```

2. Create a realm
Following manual, you should create a new realm named **"test"**, or whatever you like name it

3. Create two SAML clients
In manual this step named: **Secure the first application**, but in **Client type** you should select **SAML**

For Django in client editing window I set:  


#### General settings:
Client ID: http://127.0.0.1:8000/saml2/metadata/
Root URL: http://127.0.0.1:8000/  
Valid Redirect URIs: http://127.0.0.1:8000/saml2/acs/ 
Master SAML Processing URL: http://127.0.0.1:8000/saml2/acs/  
#### SAML capabilities:  
Name ID format: **email**
#### Signature and Encryption
Sign assertions: **ON**

