import time
from typing import Optional

from kognic.io.client import KognicIOClient
from kognic.io.model.annotation_instruction import Revision, RevisionContentStatus


def run(
    client: KognicIOClient,
    project_id: str,
    source_revision_id: str,
    name: str,
    instruction_id: Optional[str] = None,
    timeout_seconds: int = 60,
) -> Revision:
    print(f"Reading the content of revision {source_revision_id}...")
    content = client.annotation_instruction.get_revision_content(source_revision_id)

    print(f"Creating revision {name!r}...")
    created = client.annotation_instruction.create_revision(project_id, name, content, instruction_id=instruction_id)

    deadline = time.monotonic() + timeout_seconds
    revision = client.annotation_instruction.get_revision(created.revision_id)
    while revision.content_status not in (RevisionContentStatus.READY, RevisionContentStatus.FAILED):
        if time.monotonic() > deadline:
            raise TimeoutError(f"Content of revision {created.revision_id} was not added within {timeout_seconds} seconds")
        time.sleep(2)
        revision = client.annotation_instruction.get_revision(created.revision_id)

    if revision.content_status == RevisionContentStatus.FAILED:
        raise RuntimeError(f"Content of revision {created.revision_id} could not be added: {revision.content_error_message}")
    print(f"Revision {revision.id} is ready")
    return revision


if __name__ == "__main__":
    client = KognicIOClient()

    project_uuid = "00000000-0000-0000-0000-000000000000"
    # Leave out instruction_id to create the revision in a new instruction instead
    run(client, project_id=project_uuid, source_revision_id="<revision-id>", name="My revision", instruction_id="<instruction-id>")
