import logging
from typing_extensions import Annotated
from fastapi import APIRouter, Depends

from app.agents.merge_request_agent import merge_request_agent
from app.models.mr_event_model import MergeRequestEventModel
from app.core.dependencies import get_webhook_verifier
from app.models.gitlab_webhook_headers_model import GitLabWebhookHeadersModel


logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
router = APIRouter(tags=["gitlab linter"])


@router.post("/gitlab")
async def gitlab_webhook(
    payload: MergeRequestEventModel,
    headers: Annotated[GitLabWebhookHeadersModel, Depends(get_webhook_verifier())],
):
    logging.info(f"Received MR event: {payload.object_attributes.title}")
    output = await merge_request_agent.run(deps=payload)
    result = {
        "result": output.output,
        "usage_info": output.usage(),
    }
    logging.info(f"Generated result: {result}")
    return result
