"""Roda os exemplos contra o cliente simulado do próprio SDK, sem projeto CDF."""
import pytest
from cognite.client.data_classes import Asset, AssetList, AssetWrite, TimeSeriesWrite
from cognite.client.testing import monkeypatch_cognite_client

from examples.data_integration.create_assets import create_asset_hierarchy
from examples.data_integration.create_timeseries import create_timeseries_for_pump
from examples.data_integration.ingest_datapoints import ingest_multiple_timeseries
from examples.data_retrieval.retrieve_assets import get_asset_subtree


def asset(id: int, name: str, parent_id: int | None = None) -> Asset:
    return Asset(
        id=id, created_time=0, last_updated_time=0, root_id=1,
        name=name, external_id=name.lower(), parent_id=parent_id,
    )


@pytest.fixture
def client():
    with monkeypatch_cognite_client() as mock:
        yield mock


def test_creates_the_asset_hierarchy(client):
    client.assets.create.return_value = []
    create_asset_hierarchy(client)
    sent = client.assets.create.call_args.args[0]
    assert all(isinstance(item, AssetWrite) for item in sent)
    assert [(a.external_id, a.parent_external_id) for a in sent] == [
        ("plant-br-01", None), ("unit-a", "plant-br-01"), ("pump-001", "unit-a"),
    ]


def test_links_the_time_series_to_the_pump(client):
    client.assets.retrieve.return_value = asset(7, "Pump")
    client.time_series.create.return_value = []
    create_timeseries_for_pump(client)
    sent = client.time_series.create.call_args.args[0]
    assert len(sent) == 3
    assert all(isinstance(item, TimeSeriesWrite) and item.asset_id == 7 for item in sent)


def test_time_series_need_the_pump_first(client):
    client.assets.retrieve.return_value = None
    with pytest.raises(SystemExit):
        create_timeseries_for_pump(client)
    client.time_series.create.assert_not_called()


def test_ingests_sixty_points_per_series(client):
    ingest_multiple_timeseries(client)
    calls = client.time_series.data.insert.call_args_list
    assert [c.kwargs["external_id"] for c in calls] == ["pump-001:pressure", "pump-001:temperature"]
    assert all(len(c.kwargs["datapoints"]) == 60 for c in calls)


def test_indents_the_subtree_by_depth(client, capsys):
    client.assets.retrieve_subtree.return_value = AssetList(
        [asset(3, "Pump", 2), asset(1, "Plant"), asset(2, "Unit", 1)]
    )
    get_asset_subtree(client, "plant")
    assert capsys.readouterr().out.splitlines() == ["    Pump (pump)", "Plant (plant)", "  Unit (unit)"]
