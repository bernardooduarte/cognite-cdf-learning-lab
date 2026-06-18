from datetime import datetime, timedelta
from cognite.client import CogniteClient
from examples.authentication.client import get_client


def list_timeseries_for_asset(
    client: CogniteClient,
    asset_external_id: str
) -> None:
    ts_list = client.time_series.list(
        asset_external_ids=[asset_external_id],
        limit=100
    )
    for ts in ts_list:
        print(f"{ts.external_id} | unit: {ts.unit} | {ts.description}")


def get_latest_datapoints(
    client: CogniteClient,
    ts_external_id: str
) -> None:
    datapoints = client.time_series.data.retrieve(
        external_id=ts_external_id,
        limit=100
    )
    for dp in datapoints:
        print(f"{dp.timestamp} | {dp.value}")


def get_datapoints_in_range(
    client: CogniteClient,
    ts_external_id: str,
    hours_back: int = 24
) -> None:
    end = datetime.utcnow()
    start = end - timedelta(hours=hours_back)

    datapoints = client.time_series.data.retrieve(
        external_id=ts_external_id,
        start=start,
        end=end,
    )
    print(f"Total de datapoints: {len(datapoints)}")
    for dp in datapoints:
        print(f"  {dp.timestamp} | {dp.value}")


if __name__ == "__main__":
    client = get_client()
    list_timeseries_for_asset(client, asset_external_id="pump-001")