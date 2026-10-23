from __future__ import absolute_import

from kognic.io.client import KognicIOClient
from kognic.io.logger import setup_logging
from kognic.io.model.annotation.annotation import Annotation


def run(client: KognicIOClient, annotation_id: str) -> Annotation:
    return client.annotation.get_annotation_by_id(annotation_id=annotation_id)


if __name__ == "__main__":
    setup_logging(level="INFO")
    client = KognicIOClient()

    annotation_id = "<annotation-id>"
    annotation = run(client, annotation_id)
