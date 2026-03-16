from providers.provider_factory import get_provider
from state import PRState


provider = get_provider()


def fetch_changes(state: PRState):

    pr_id = state["pr_id"]

    changes = provider.get_pr_changes(pr_id)

    return {"changes": changes}
