from typing import TypedDict, List


class PRState(TypedDict):
    pr_id: str
    changes: str
    chunks: List[str]
    review_results: list
