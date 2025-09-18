from functools import lru_cache
import os
from dotenv import load_dotenv

from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai.providers.openrouter import OpenRouterProvider

from app.core.gitlab_webhook_verifier import GitLabWebhookVerifier


load_dotenv()


@lru_cache(maxsize=1)
def get_webhook_verifier() -> GitLabWebhookVerifier:
    return GitLabWebhookVerifier(
        # disable token verification
        # to test webhooks without setting up a token
        # required=True,
        secret_env_var="GITLAB_WEBHOOK_TOKEN",
    )


@lru_cache(maxsize=5)
def get_llm_model(model_name: str):
    return OpenAIChatModel(
        model_name=model_name,
        provider=os.getenv("API_PROVIDER", "openrouter"),
    )


@lru_cache
def get_mr_agent() -> Agent:
    from app.agents.merge_request_agent import merge_request_agent

    return merge_request_agent


@lru_cache
def load_markdown_file(instrution_file_dir: str) -> str:
    try:
        with open(instrution_file_dir, "r", encoding="utf-8") as file:
            return file.read()
    except:
        return ""
