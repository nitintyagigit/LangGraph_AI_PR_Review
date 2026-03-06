from state import PRState
from azure.get_pr_changes import get_pr_changes, get_file_content


def fetch_changes(state: PRState):

    pr_id = state["pr_id"]

    files = get_pr_changes(pr_id)

    changes = []

    for file in files:

        code = get_file_content(file)

        changes.append(f"File: {file}\n{code}")

    return {"changes": "\n\n".join(changes)}
