from datetime import datetime, timedelta, timezone
import random
from cognite.client import CogniteClient
from cognite.client.data_classes import Datapoints
from examples.authentication.client import get_client


def _generate_sample_datapoints(
    hours: int = 24,
    interval_minutes: int = 5,
) -> list[tuple[datetime, float]]:
    now = datetime.now(tz=timezone.utc)
    points = []
    for i in range(0, hours * 60, interval_minutes):
        timestamp = now - timedelta(minutes=i)
        value = round(2.5 + random.uniform(-0.3, 0.3), 4)
        points.append((timestamp, value))
    return points


def ingest_pressure_datapoints(client: CogniteClient) -> None:
    raw_points = _generate_sample_datapoints(hours=24, interval_minutes=5)

    timestamps = [int(ts.timestamp() * 1000) for ts, _ in raw_points]
    values = [v for _, v in raw_points]

    client.time_series.data.insert(
        external_id="pump-001:pressure",
        datapoints=list(zip(timestamps, values)),
    )
    print(f"Ingeridos {len(timestamps)} datapoints em pump-001:pressure")


def ingest_multiple_timeseries(client: CogniteClient) -> None:
    now = datetime.now(tz=timezone.utc)

    datapoints_per_ts = {
        "pump-001:pressure": [
            (int((now - timedelta(minutes=i)).timestamp() * 1000),
             round(2.5 + random.uniform(-0.3, 0.3), 4))
            for i in range(60)
        ],
        "pump-001:temperature": [
            (int((now - timedelta(minutes=i)).timestamp() * 1000),
             round(65.0 + random.uniform(-2.0, 2.0), 4))
            for i in range(60)
        ],
    }

    for external_id, datapoints in datapoints_per_ts.items():
        client.time_series.data.insert(
            external_id=external_id,
            datapoints=datapoints,
        )
        print(f"Ingeridos {len(datapoints)} datapoints em {external_id}")


if __name__ == "__main__":
    client = get_client()
    ingest_multiple_timeseries(client)