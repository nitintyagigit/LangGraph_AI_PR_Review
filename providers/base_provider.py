from abc import ABC, abstractmethod


class SCMProvider(ABC):

    @abstractmethod
    def get_pr_changes(self, pr_id: str) -> str:
        pass

    @abstractmethod
    def post_comment(self, pr_id: str, comment: str):
        pass
