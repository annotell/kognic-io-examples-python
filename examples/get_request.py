from kognic.io.client import KognicIOClient
from kognic.io.model import Request


def run(client: KognicIOClient, request_id: str) -> Request:
    print(f"Getting request {request_id}...")
    return client.request.get_request(request_id)


if __name__ == "__main__":
    client = KognicIOClient()

    request_id = "00000000-0000-0000-0000-000000000000"
    request = run(client, request_id=request_id)

    state = "archived" if request.is_archived else "active"
    print(f"{request.title} ({state}) in project {request.project_id}")
