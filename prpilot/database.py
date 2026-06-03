"""Database access.

Wraps the Supabase client used to persist review history, project
configuration, and cached context.
"""

from supabase import Client, create_client


def get_client(url: str, key: str) -> Client:
    """Create a Supabase client.

    Placeholder: should construct a ``Client`` from the project URL and
    API key.
    """
    raise NotImplementedError


def save_review(client: Client, repo_full_name: str, pr_number: int, review: str) -> None:
    """Persist a generated review.

    Placeholder: should insert the review into the reviews table.
    """
    raise NotImplementedError


def get_review_history(client: Client, repo_full_name: str, pr_number: int) -> list[dict]:
    """Fetch prior reviews for a pull request.

    Placeholder: should return stored reviews used as context.
    """
    raise NotImplementedError
