from pydantic import BaseModel
from typing import List


class ReviewIssue(BaseModel):
    file: str
    severity: str
    category: str
    issue: str
    recommendation: str


class ReviewResult(BaseModel):
    summary: str
    issues: List[ReviewIssue]
