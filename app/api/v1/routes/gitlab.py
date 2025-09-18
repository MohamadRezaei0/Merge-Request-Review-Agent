import logging
from pydantic_ai import Agent
from typing_extensions import Annotated
from fastapi import APIRouter, Depends

from app.models.mr_event_model import MergeRequestEventModel
from app.core.dependencies import get_mr_agent, get_webhook_verifier
from app.models.gitlab_webhook_headers_model import GitLabWebhookHeadersModel


logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
router = APIRouter(tags=["gitlab linter"])


@router.post("/gitlab")
async def gitlab_webhook(
    payload: MergeRequestEventModel,
    headers: Annotated[GitLabWebhookHeadersModel, Depends(get_webhook_verifier())],
    agent: Annotated[Agent, Depends(get_mr_agent)],
):
    output = await agent.run(deps=payload)
    logging.info(f"Generated MR description: {output}")
    return {"result": output}
