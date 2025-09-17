from functools import lru_cache
from app.api.core.gitlab_webhook_verifier import GitLabWebhookVerifier


@lru_cache(maxsize=1)
def get_webhook_verifier() -> GitLabWebhookVerifier:
    return GitLabWebhookVerifier(
        # disable token verification
        # to test webhooks without setting up a token
        # required=True,
        secret_env_var="GITLAB_WEBHOOK_TOKEN",
    )
