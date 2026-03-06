# from langgraph.graph import StateGraph
# from state import PRState

# from nodes.fetch_pr import fetch_pr
# from nodes.split_files import split_files
# from nodes.review_code import review_code
# from nodes.summarize import summarize_review


# def build_graph():
#     builder = StateGraph(PRState)

#     builder.add_node("fetch_pr", fetch_pr)
#     builder.add_node("split_files", split_files)
#     builder.add_node("review_code", review_code)
#     builder.add_node("summarize", summarize_review)

#     builder.set_entry_point("fetch_pr")

#     builder.add_edge("fetch_pr", "split_files")
#     builder.add_edge("split_files", "review_code")
#     builder.add_edge("review_code", "summarize")

#     graph = builder.compile()
#     return graph

from langgraph.graph import StateGraph
from state import PRState

from nodes.fetch_changes import fetch_changes
from nodes.chunk_changes import chunk_changes
from nodes.architect_review import architect_review
from nodes.summarize import summarize


def build_graph():

    builder = StateGraph(PRState)

    builder.add_node("fetch_changes", fetch_changes)
    builder.add_node("chunk_changes", chunk_changes)
    builder.add_node("architect_review", architect_review)
    builder.add_node("summarize", summarize)

    builder.set_entry_point("fetch_changes")

    builder.add_edge("fetch_changes", "chunk_changes")
    builder.add_edge("chunk_changes", "architect_review")
    builder.add_edge("architect_review", "summarize")

    return builder.compile()
