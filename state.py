from typing import TypedDict, List
from schemas import ReviewResult

class PRState(TypedDict):
    pr_id: str
    changes: str
    chunks: List[str]
    review_results:List[ReviewResult]
    #review_results: list
