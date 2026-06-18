import os
from dotenv import load_dotenv
from cognite.client import CogniteClient, ClientConfig
from cognite.client.credentials import OAuthClientCredentials


def get_client() -> CogniteClient:
    load_dotenv()

    credentials = OAuthClientCredentials(
        token_url=(
            f"https://login.microsoftonline.com/"
            f"{os.environ['CDF_TENANT_ID']}/oauth2/v2.0/token"
        ),
        client_id=os.environ["CDF_CLIENT_ID"],
        client_secret=os.environ["CDF_CLIENT_SECRET"],
        scopes=[
            f"https://{os.environ['CDF_CLUSTER']}.cognitedata.com/.default"
        ],
    )

    config = ClientConfig(
        client_name="cognite-cdf-learning-lab",
        project=os.environ["CDF_PROJECT"],
        credentials=credentials,
        base_url=f"https://{os.environ['CDF_CLUSTER']}.cognitedata.com",
    )

    return CogniteClient(config)