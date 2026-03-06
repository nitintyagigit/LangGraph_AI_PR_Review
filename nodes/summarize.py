from state import PRState

# def summarize_review(state: PRState):

#     summary = "\n\n".join(state["review_comments"])


#     return {"review_comments": summary}
def summarize(state: PRState):

    summaries = []
    issues = []

    for r in state["review_results"]:

        summaries.append(r.summary)
        issues.extend(r.issues)

    summary = "\n".join(summaries)

    formatted_issues = []

    for issue in issues:

        formatted_issues.append(
            f"""
File: {issue.file}
Severity: {issue.severity}
Category: {issue.category}

Issue:
{issue.issue}

Recommendation:
{issue.recommendation}
"""
        )

    return {"summary": summary, "issues": formatted_issues}
