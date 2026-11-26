from typing import Dict

from kognic.io.client import KognicIOClient
from kognic.io.model.annotation_instruction import RevisionContent, RevisionStatus


def run(client: KognicIOClient, project_id: str) -> Dict[str, RevisionContent]:
    print("Listing annotation instructions...")
    contents = {}
    for instruction in client.annotation_instruction.get_instructions(project_id):
        revisions = client.annotation_instruction.get_revisions(instruction.id)
        ready = [r for r in revisions if r.status == RevisionStatus.READY_FOR_PRODUCTION]
        if not ready:
            continue
        latest = max(ready, key=lambda r: r.created)
        print(f"Instruction {instruction.name!r} uses revision {latest.name!r}")
        contents[instruction.id] = client.annotation_instruction.get_revision_content(latest.id)
    return contents


if __name__ == "__main__":
    client = KognicIOClient()

    project_uuid = "00000000-0000-0000-0000-000000000000"
    run(client, project_id=project_uuid)
