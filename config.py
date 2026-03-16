import os
from dotenv import load_dotenv

load_dotenv()
Provider = os.getenv("PROVIDER", "github")  # Default to GitHub if not set
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
AZURE_DEVOPS_PAT = os.getenv("AZURE_DEVOPS_PAT")
AZURE_ORG = os.getenv("AZURE_ORG")
AZURE_PROJECT = os.getenv("AZURE_PROJECT")
AZURE_REPO = os.getenv("AZURE_REPO")
######################
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_OWNER = os.getenv("GITHUB_OWNER")
GITHUB_REPO = os.getenv("GITHUB_REPO")