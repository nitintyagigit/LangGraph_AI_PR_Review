from providers.github_provider import GitHubProvider
from providers.azure_provider import AzureDevOpsProvider

from config import (
    GITHUB_TOKEN,
    GITHUB_OWNER,
    GITHUB_REPO,
    Provider,
    AZURE_DEVOPS_PAT,
    AZURE_ORG,
    AZURE_PROJECT,
    AZURE_REPO,
)


def get_provider():

    if Provider == "github":

        return GitHubProvider(repo=GITHUB_REPO, token=GITHUB_TOKEN)

    if Provider == "azure":

        return AzureDevOpsProvider(
            organization=AZURE_ORG,
            project=AZURE_PROJECT,
            repo_id=AZURE_REPO,
            pat=AZURE_DEVOPS_PAT,
        )
