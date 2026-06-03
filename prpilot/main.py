"""PRPilot application entrypoint.

Boots the FastAPI app and wires together the webhook router and any
startup/shutdown hooks. Run locally with:

    uvicorn prpilot.main:app --reload
"""

from fastapi import FastAPI

from prpilot.webhook import router as webhook_router

app = FastAPI(
    title="PRPilot",
    description="AI-powered GitHub pull request reviewer.",
    version="0.1.0",
)

app.include_router(webhook_router)


@app.get("/health")
async def health() -> dict:
    """Lightweight liveness probe used by deploy platforms."""
    return {"status": "ok"}
