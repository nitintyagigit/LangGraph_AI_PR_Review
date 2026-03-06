import requests
from config import AZURE_DEVOPS_PAT, AZURE_ORG, AZURE_PROJECT, AZURE_REPO

def post_comment(pr_id, comment):

    url = f"https://dev.azure.com/{AZURE_ORG}/{AZURE_PROJECT}/_apis/git/repositories/{AZURE_REPO}/pullRequests/{pr_id}/threads?api-version=7.1-preview.1"

    payload = {
        "comments": [
            {
                "content": comment,
                "commentType": 1
            }
        ],
        "status": 1
    }

    requests.post(
        url,
        json=payload,
        auth=("", AZURE_DEVOPS_PAT)
    )