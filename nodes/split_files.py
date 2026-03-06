from state import PRState


def split_files(state: PRState):
    diff = state["diff"]
    files = diff.split("diff --git")
    return {"files": files}
