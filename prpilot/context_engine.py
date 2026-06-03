"""Context engine.

Gathers the additional context that makes reviews smarter: related
files, prior review history, coding conventions, and any stored
project knowledge.
"""


def gather_context(repo_full_name: str, pr_number: int, diff: str) -> dict:
    """Build the context bundle for a pull request review.

    Placeholder: should collect related files, past reviews, and
    project conventions relevant to the changed code.
    """
    raise NotImplementedError


def find_related_files(repo_full_name: str, changed_paths: list[str]) -> list[str]:
    """Find files related to the ones changed in the PR.

    Placeholder: should return paths worth including as extra context.
    """
    raise NotImplementedError
