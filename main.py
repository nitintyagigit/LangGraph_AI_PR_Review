

from graph import build_graph
from github.post_pr_comment import post_comment
from providers.provider_factory import get_provider

graph = build_graph()

pr_number = 1

result = graph.invoke({"pr_id": "1", "changes": "", "chunks": [], "review_results": []})
review_comment = ""
# review_comment = "\n".join(result["issues"])
for review in result["review_results"]:
    review_comment += f"\n### Summary\n{review.summary}\n"

    for issue in review.issues:
        review_comment += (
            f"\n**File:** {issue.file}\n"
            f"**Severity:** {issue.severity}\n"
            f"**Category:** {issue.category}\n"
            f"**Issue:** {issue.issue}\n"
            f"**Recommendation:** {issue.recommendation}\n"
        )

provider = get_provider()
provider.post_comment(pr_number, review_comment)

print("PR Review posted successfully")
