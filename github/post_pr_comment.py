import requests
from config import GITHUB_TOKEN, GITHUB_OWNER, GITHUB_REPO


def post_comment(pr_number, comment):

    url = f"https://api.github.com/repos/{GITHUB_OWNER}/{GITHUB_REPO}/issues/{pr_number}/comments"

    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json"
    }

    payload = {
        "body": comment
    }

    requests.post(url, headers=headers, json=payload)