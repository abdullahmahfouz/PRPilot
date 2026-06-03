"""AI review generation.

Uses the Anthropic API to turn a pull request diff plus surrounding
context into a structured code review.
"""

from anthropic import Anthropic


def get_client(api_key: str) -> Anthropic:
    """Create an authenticated Anthropic client.

    Placeholder: should construct an ``Anthropic`` instance from the
    given API key.
    """
    raise NotImplementedError


def build_prompt(diff: str, context: dict) -> str:
    """Assemble the review prompt.

    Placeholder: should combine the PR diff with context-engine output
    into a prompt for the model.
    """
    raise NotImplementedError


def review_pull_request(client: Anthropic, diff: str, context: dict) -> str:
    """Generate a code review for a pull request.

    Placeholder: should call the Anthropic API and return the review
    text to be posted back to GitHub.
    """
    raise NotImplementedError
