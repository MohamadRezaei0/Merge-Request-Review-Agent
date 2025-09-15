import json, logging
import os
from typing import Any, Dict, Optional
from typing_extensions import Annotated
from fastapi import APIRouter, Depends
from fastapi import Request, Header, HTTPException, BackgroundTasks

from app.api.models.gitlab_webhook_headers_model import GitLabWebhookHeadersModel
from app.api.models.mr_event_model import MergeRequestEventModel

router = APIRouter(tags=["gitlab linter"])

SECRET = os.environ.get("GITLAB_WEBHOOK_TOKEN", "")

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

SECRET = os.getenv("GITLAB_WEBHOOK_TOKEN", "")


def get_gitlab_headers(
    x_gitlab_event: str = Header(..., alias="X-Gitlab-Event"),
    x_gitlab_token: Optional[str] = Header(None, alias="X-Gitlab-Token"),
    x_gitlab_event_uuid: Optional[str] = Header(None, alias="X-Gitlab-Event-UUID"),
    idempotency_key: Optional[str] = Header(None, alias="Idempotency-Key"),
) -> GitLabWebhookHeadersModel:
    # Build the Pydantic model (validates Literal["Merge Request Hook"] etc.)
    headers = GitLabWebhookHeadersModel(
        x_gitlab_event=x_gitlab_event,
        x_gitlab_token=x_gitlab_token,
        x_gitlab_event_uuid=x_gitlab_event_uuid,
        idempotency_key=idempotency_key,
    )

    # Optional auth check (only if you configured a secret on the GitLab webhook)
    if SECRET and (headers.x_gitlab_token or "") != SECRET:
        raise HTTPException(status_code=401, detail="Invalid X-Gitlab-Token")

    return headers


@router.post("/gitlab")
async def gitlab_webhook(
    headers: Annotated[GitLabWebhookHeadersModel, Depends(get_gitlab_headers)],
    payload: MergeRequestEventModel,
):
    # `headers` and `payload` are fully validated Pydantic instances here
    summary = {
        "delivery_uuid": headers.x_gitlab_event_uuid or headers.idempotency_key,
        "action": payload.object_attributes.action,
        "mr": {
            "iid": payload.object_attributes.iid,
            "title": payload.object_attributes.title,
            "state": payload.object_attributes.state,
            "detailed_merge_status": payload.object_attributes.detailed_merge_status,
            "url": payload.object_attributes.url,
        },
        "project": payload.project.path_with_namespace,
        "user": payload.user.username or payload.user.name,
        "oldrev": payload.object_attributes.oldrev,
        "change_keys": sorted(list((payload.changes or {}).keys())),
    }
    logging.info("gitlab.mr %s", json.dumps(summary, ensure_ascii=False))
    return {"received": True}
