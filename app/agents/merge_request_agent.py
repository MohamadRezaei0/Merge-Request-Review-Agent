import logging
from pydantic_ai import Agent
from app.core.dependencies import get_llm_model, load_markdown_file
from app.models.mr_event_model import MergeRequestEventModel


logger = logging.getLogger(__name__)

merge_request_agent = Agent(
    model=get_llm_model("openai/gpt-5-mini"),
    deps_type=MergeRequestEventModel,
    output_type=str,
    system_prompt=(
        "You write concise, high-quality Merge Request descriptions.\n"
        "You can call the `git_info` tool to fetch last-commit details."
        "(files changed, stats, commit message). Then produce merge request description.\n"
        "Use brief one line instructions."
    ),
    instructions=load_markdown_file("rbot.md"),
)
