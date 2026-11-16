from typing import Optional

from kognic.io.client import KognicIOClient
from kognic.io.model import Request


def run(client: KognicIOClient, project_id: str, external_id: str, title: str, template_request_id: Optional[str] = None) -> Request:
    print(f"Create request '{title}' ({external_id}) from template request {template_request_id or '(project default)'}")
    return client.request.create_request(
        project_id=project_id, title=title, external_id=external_id, template_request_id=template_request_id
    )


if __name__ == "__main__":
    client = KognicIOClient()

    project_id = "00000000-0000-0000-0000-000000000000"
    created = run(client, project_id=project_id, external_id="New-Request-Identifier", title="New request")
    print(f"Created request {created.id} '{created.title}'")
