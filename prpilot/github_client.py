"""GitHub API wrapper.

Thin layer over PyGithub for fetching pull request diffs, files, and
metadata, and for posting review comments back to GitHub.
"""

from github import Github


def get_client(token: str) -> Github:
    """Create an authenticated PyGithub client.

    Placeholder: should construct a ``Github`` instance from the given
    access token (or a GitHub App installation token).
    """
    raise NotImplementedError


def fetch_pull_request(client: Github, repo_full_name: str, pr_number: int):
    """Fetch a pull request object.

    Placeholder: should return the PyGithub ``PullRequest`` for the
    given repo and number.
    """
    raise NotImplementedError


def fetch_diff(client: Github, repo_full_name: str, pr_number: int) -> str:
    """Fetch the unified diff for a pull request.

    Placeholder: should return the raw diff text used as review input.
    """
    raise NotImplementedError


def post_review_comment(
    client: Github,
    repo_full_name: str,
    pr_number: int,
    body: str,
) -> None:
    """Post a review comment on a pull request.

    Placeholder: should publish the AI-generated review back to GitHub.
    """
    raise NotImplementedError
