import logging
from typing_extensions import Annotated
from fastapi import APIRouter, Depends

from app.api.core.dependencies import get_webhook_verifier
from app.api.models.mr_event_model import MergeRequestEventModel
from app.api.models.gitlab_webhook_headers_model import GitLabWebhookHeadersModel


logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
router = APIRouter(tags=["gitlab linter"])


@router.post("/gitlab")
async def gitlab_webhook(
    headers: Annotated[GitLabWebhookHeadersModel, Depends(get_webhook_verifier())],
    payload: MergeRequestEventModel,
):
    logging.info(f"Received GitLab webhook: {payload}")
    return {"received": True}
