from __future__ import absolute_import

from kognic.io.client import KognicIOClient
from kognic.io.logger import setup_logging


def run(client: KognicIOClient, task_id: str) -> None:
    client.task.unassign_task(task_id=task_id)


if __name__ == "__main__":
    setup_logging(level="INFO")
    client = KognicIOClient()

    # The task id is found on the current task of a request input. Only inputs of requests on flexible workflows are supported
    request_input = client.input.get_request_input(request_input_id="<request-input-id>")
    current_task = request_input.progress_details.current_task if request_input.progress_details else None
    if current_task is None:
        raise SystemExit("The input has no uncompleted task, or you have no access to its current phase")
    print(f"Task {current_task.task_id} is assigned to user {current_task.assigned_user_id}")

    run(client, task_id=current_task.task_id)
