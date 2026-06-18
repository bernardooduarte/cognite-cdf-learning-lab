from cognite.client import CogniteClient
from examples.authentication.client import get_client


def list_root_assets(client: CogniteClient) -> None:
    assets = client.assets.list(root=True, limit=25)
    for asset in assets:
        print(f"{asset.external_id} | {asset.name}")


def get_asset_subtree(client: CogniteClient, root_external_id: str) -> None:
    subtree = client.assets.retrieve_subtree(external_id=root_external_id)
    for asset in subtree:
        indent = "  " * (asset.depth or 0)
        print(f"{indent}{asset.name} ({asset.external_id})")


def search_assets_by_name(client: CogniteClient, query: str) -> None:
    results = client.assets.search(name=query, limit=10)
    for asset in results:
        print(f"{asset.external_id} | {asset.name} | {asset.description}")


if __name__ == "__main__":
    client = get_client()
    list_root_assets(client)