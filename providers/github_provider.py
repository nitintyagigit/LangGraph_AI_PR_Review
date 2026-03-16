import requests
from config import GITHUB_TOKEN, GITHUB_OWNER, GITHUB_REPO
from providers.base_provider import SCMProvider


class GitHubProvider(SCMProvider):
    def __init__(self, repo, token):
        self.repo = repo
        self.token = token

    def get_pr_files(self, pr_number):

        url = f"https://api.github.com/repos/{GITHUB_OWNER}/{GITHUB_REPO}/pulls/{pr_number}/files"

        headers = {
            "Authorization": f"Bearer {GITHUB_TOKEN}",
            "Accept": "application/vnd.github+json",
        }

        response = requests.get(url, headers=headers)

        return response.json()

    # ✅ THIS METHOD NAME MUST MATCH BASE CLASS
    def get_pr_changes(self, pr_number):

        files = self.get_pr_files(pr_number)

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

    def post_comment(self, pr_number, comment):

        url = f"https://api.github.com/repos/{GITHUB_OWNER}/{GITHUB_REPO}/issues/{pr_number}/comments"

        headers = {
            "Authorization": f"Bearer {GITHUB_TOKEN}",
            "Accept": "application/vnd.github+json",
        }

        data = {"body": comment}

        requests.post(url, headers=headers, json=data)
