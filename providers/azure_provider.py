from providers.base_provider import SCMProvider
import requests
class AzureDevOpsProvider(SCMProvider):

    def __init__(self, organization, project, repo_id, pat):
        self.organization = organization
        self.project = project
        self.repo_id = repo_id
        self.pat = pat

    def get_pr_changes(self, pr_id: str):

        url = f"https://dev.azure.com/{self.organization}/{self.project}/_apis/git/repositories/{self.repo_id}/pullRequests/{pr_id}/changes?api-version=7.0"

        response = requests.get(url, auth=("", self.pat))

        return response.json()

    def post_comment(self, pr_id: str, comment: str):

        url = f"https://dev.azure.com/{self.organization}/{self.project}/_apis/git/repositories/{self.repo_id}/pullRequests/{pr_id}/threads?api-version=7.0"

        body = {
            "comments": [
                {
                    "content": comment,
                    "commentType": 1
                }
            ],
            "status": 1
        }

        requests.post(url, json=body, auth=("", self.pat))