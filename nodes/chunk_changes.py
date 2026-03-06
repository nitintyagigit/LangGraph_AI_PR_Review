from state import PRState


def chunk_changes(state: PRState):

    text = state["changes"]

    chunks = []

    size = 4000

    for i in range(0, len(text), size):

        chunks.append(text[i : i + size])

    return {"chunks": chunks}
