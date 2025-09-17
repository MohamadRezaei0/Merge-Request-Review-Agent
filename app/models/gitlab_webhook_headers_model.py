from pydantic import BaseModel
from typing import Literal, Optional


class GitLabWebhookHeadersModel(BaseModel):
    """Headers GitLab includes with webhook deliveries."""

    model_config = {"extra": "forbid"}
    x_gitlab_event: Literal["Merge Request Hook"]
    x_gitlab_token: Optional[str] = None
    x_gitlab_event_uuid: Optional[str] = None
    idempotency_key: Optional[str] = None
