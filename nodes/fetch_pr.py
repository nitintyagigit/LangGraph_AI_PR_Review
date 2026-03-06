import requests
from state import PRState


def fetch_pr(state: PRState):
    pr_url = state["pr_url"]
    response = requests.get(pr_url)
    diff = response.text
    return {"diff": diff}
