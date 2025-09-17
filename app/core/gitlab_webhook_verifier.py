import os, hmac
from typing import Optional
from dotenv import load_dotenv

from fastapi import Header, HTTPException, status
from app.api.models.gitlab_webhook_headers_model import GitLabWebhookHeadersModel


class GitLabWebhookVerifier:
    """
    FastAPI dependency that parses GitLab webhook headers and (optionally)
    verifies X-Gitlab-Token against an expected secret.

    If `required` is False, no token verification is performed.
    """

    def __init__(
        self,
        required: bool = False,
        secret_env_var: str = "GITLAB_WEBHOOK_TOKEN",
    ):
        load_dotenv()
        self.required = required
        self.expected = os.getenv(secret_env_var, None)

    def __call__(
        self,
        x_gitlab_event: str = Header(..., alias="X-Gitlab-Event"),
        x_gitlab_token: Optional[str] = Header(None, alias="X-Gitlab-Token"),
        x_gitlab_event_uuid: Optional[str] = Header(None, alias="X-Gitlab-Event-UUID"),
        idempotency_key: Optional[str] = Header(None, alias="Idempotency-Key"),
    ) -> GitLabWebhookHeadersModel:

        if self.required:
            if not self.expected:
                raise HTTPException(
                    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                    detail="Webhook secret not configured on server",
                )
            if not x_gitlab_token:
                raise HTTPException(status_code=401, detail="Missing X-Gitlab-Token")
            if not hmac.compare_digest(x_gitlab_token, self.expected):
                raise HTTPException(status_code=401, detail="Invalid X-Gitlab-Token")

        return GitLabWebhookHeadersModel(
            x_gitlab_event=x_gitlab_event,
            x_gitlab_token=x_gitlab_token,
            x_gitlab_event_uuid=x_gitlab_event_uuid,
            idempotency_key=idempotency_key,
        )
