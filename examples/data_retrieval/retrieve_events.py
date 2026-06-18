from cognite.client import CogniteClient
from examples.authentication.client import get_client


def list_events_for_asset(
    client: CogniteClient,
    asset_external_id: str
) -> None:
    events = client.events.list(
        asset_external_ids=[asset_external_id],
        limit=25
    )
    for event in events:
        print(
            f"[{event.type}] {event.description} | "
            f"start: {event.start_time} | end: {event.end_time}"
        )


def list_events_by_type(
    client: CogniteClient,
    event_type: str
) -> None:
    events = client.events.list(type=event_type, limit=25)
    for event in events:
        print(f"{event.external_id} | {event.description}")


if __name__ == "__main__":
    client = get_client()
    list_events_for_asset(client, asset_external_id="pump-001")