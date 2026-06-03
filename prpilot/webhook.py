"""GitHub webhook handling.

Exposes the ``/webhook`` endpoint that GitHub calls on pull request
events. Responsible for verifying the payload, extracting the relevant
PR information, and dispatching it to the review pipeline.
"""

from fastapi import APIRouter, Request

router = APIRouter()


def verify_signature(request: Request) -> bool:
    """Verify the GitHub webhook HMAC signature.

    Placeholder: should validate the ``X-Hub-Signature-256`` header
    against the configured webhook secret.
    """
    raise NotImplementedError


def parse_pull_request_event(payload: dict) -> dict:
    """Extract the fields we care about from a GitHub PR event payload.

    Placeholder: should return repo, PR number, action, head/base refs,
    and the sender.
    """
    raise NotImplementedError


@router.post("/webhook")
async def handle_webhook(request: Request) -> dict:
    """Receive GitHub pull request events.

    Placeholder: should verify the signature, parse the event, and
    trigger an asynchronous review when a PR is opened or updated.
    """
    return {"status": "received"}
