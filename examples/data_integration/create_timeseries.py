from cognite.client import CogniteClient
from cognite.client.data_classes import TimeSeriesWrite
from examples.authentication.client import get_client


def create_timeseries_for_pump(client: CogniteClient) -> None:
    # Uma série só aceita o id interno do ativo, não o external_id.
    pump = client.assets.retrieve(external_id="pump-001")
    if pump is None:
        raise SystemExit("Crie os ativos antes: python -m examples.data_integration.create_assets")

    time_series = [
        TimeSeriesWrite(
            external_id="pump-001:pressure",
            name="Pump 001 – Pressure",
            description="Suction pressure at pump inlet",
            asset_id=pump.id,
            unit="bar",
            is_step=False,
            metadata={"sensor_type": "pressure", "location": "inlet"},
        ),
        TimeSeriesWrite(
            external_id="pump-001:temperature",
            name="Pump 001 – Temperature",
            description="Fluid temperature at pump outlet",
            asset_id=pump.id,
            unit="degC",
            is_step=False,
            metadata={"sensor_type": "temperature", "location": "outlet"},
        ),
        TimeSeriesWrite(
            external_id="pump-001:status",
            name="Pump 001 – Operational Status",
            description="Running state: 1 = running, 0 = stopped",
            asset_id=pump.id,
            is_step=True,
            metadata={"sensor_type": "status"},
        ),
    ]

    created = client.time_series.create(time_series)
    for ts in created:
        print(f"Created: {ts.external_id}")


if __name__ == "__main__":
    client = get_client()
    create_timeseries_for_pump(client)
