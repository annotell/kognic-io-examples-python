from kognic.io.client import KognicIOClient
from kognic.io.model import Request


def run(client: KognicIOClient, project_id: str, external_id: str) -> Request:
    print("Listing requests...")
    requests = client.request.get_requests(project_id=project_id)
    request = next((r for r in requests if r.external_id == external_id), None)
    if request is None:
        raise ValueError(f"No request with external id {external_id!r} in project {project_id}")

    archived_external_id = f"{external_id}-archived"
    print(f"Renaming request {request.id} to {archived_external_id!r} to free its external id...")
    client.request.update_request_external_id(request.id, archived_external_id)

    print(f"Archiving request {request.id}...")
    client.request.archive_request(request.id)
    return request


if __name__ == "__main__":
    client = KognicIOClient()

    project_id = "00000000-0000-0000-0000-000000000000"
    run(client, project_id=project_id, external_id="my-request")
