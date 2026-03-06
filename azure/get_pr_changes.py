import requests
from config import AZURE_DEVOPS_PAT, AZURE_ORG, AZURE_PROJECT, AZURE_REPO


def get_pr_changes(pr_id):

    url = f"https://dev.azure.com/{AZURE_ORG}/{AZURE_PROJECT}/_apis/git/repositories/{AZURE_REPO}/pullRequests/{pr_id}/changes?api-version=7.1-preview.1"
    response = requests.get(url, auth=("", AZURE_DEVOPS_PAT))
    data = response.json()
    changes = []
    for change in data["changes"]:

        if "item" in change:

            path = change["item"]["path"]

            changes.append(path)

    return changes


def get_file_content(path):

    url = f"https://dev.azure.com/{AZURE_ORG}/{AZURE_PROJECT}/_apis/git/repositories/{AZURE_REPO}/items?path={path}&api-version=7.1-preview.1"

    response = requests.get(
        url,
        auth=("", AZURE_DEVOPS_PAT)
    )

    return response.text