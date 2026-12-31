from cognite.client import CogniteClient
from cognite.client.data_classes import AssetWrite
from examples.authentication.client import get_client


def create_asset_hierarchy(client: CogniteClient) -> None:
    assets = [
        AssetWrite(
            external_id="plant-br-01",
            name="Plant BR-01",
            description="Industrial plant – Brazil",
            metadata={"country": "Brazil", "site": "Juiz de Fora"},
        ),
        AssetWrite(
            external_id="unit-a",
            name="Unit A",
            description="Processing unit A",
            parent_external_id="plant-br-01",
        ),
        AssetWrite(
            external_id="pump-001",
            name="Pump 001",
            description="Centrifugal pump – Unit A",
            parent_external_id="unit-a",
            metadata={"manufacturer": "Grundfos", "model": "CM5"},
        ),
    ]

    created = client.assets.create(assets)
    for asset in created:
        print(f"Created: {asset.external_id} (id: {asset.id})")


def upsert_asset_metadata(
    client: CogniteClient,
    external_id: str,
    new_metadata: dict,
) -> None:
    asset = client.assets.retrieve(external_id=external_id)
    if asset is None:
        print(f"Asset '{external_id}' não encontrado.")
        return

    merged = {**(asset.metadata or {}), **new_metadata}
    asset.metadata = merged
    client.assets.update(asset)
    print(f"Metadata atualizado para '{external_id}': {merged}")


if __name__ == "__main__":
    client = get_client()
    create_asset_hierarchy(client)
