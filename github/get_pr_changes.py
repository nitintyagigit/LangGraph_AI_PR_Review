import requests
from config import GITHUB_TOKEN, GITHUB_OWNER, GITHUB_REPO


def get_pr_files(pr_number):

    url = f"https://api.github.com/repos/{GITHUB_OWNER}/{GITHUB_REPO}/pulls/{pr_number}/files"

    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json",
    }

    response = requests.get(url, headers=headers)

    return response.json()


def extract_changes(pr_number):

    files = get_pr_files(pr_number)

    changes = []

    for file in files:

        filename = file["filename"]

        patch = file.get("patch")

        if patch:
            changes.append(
                f"""
File: {filename}

Changes:
{patch}
"""
            )

    return "\n\n".join(changes)
