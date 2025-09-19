# app/tools/git_info.py
import logging
import subprocess
from typing import List, Literal, Optional, Tuple
from pydantic import BaseModel, Field, ValidationError

from app.models.mr_event_model import MergeRequestEventModel

logger = logging.getLogger(__name__)


class GitInfoContextModel(BaseModel):
    repo_dir: str
    last_commit_id: str
    target_branch: str
    source_branch: str
    allowed_prefixes: List[Literal["git", "cat", "ls"]] = Field(
        default_factory=lambda: ["git", "cat", "ls"]
    )

    @staticmethod
    def from_mr_event(
        repo_dir: str, event: MergeRequestEventModel
    ) -> "GitInfoContextModel":
        return GitInfoContextModel(
            repo_dir=repo_dir,
            last_commit_id=event.object_attributes.last_commit.id,
            target_branch=event.object_attributes.target_branch,
            source_branch=event.object_attributes.source_branch,
        )
