from pydantic import BaseModel, Field
from typing import List, Literal, Optional

from app.api.models.mr_label_model import MRLabelModel
from app.api.models.mr_commit_model import MRCommitModel
from app.api.models.gitlab_project_model import GitLabProjectModel


class MRObjectAttributesModel(BaseModel):
    id: int
    iid: int
    action: Literal[
        "open",
        "close",
        "reopen",
        "update",
        "approved",
        "unapproved",
        "approval",
        "unapproval",
        "merge",
    ]
    title: Optional[str] = None
    state: Optional[str] = None
    state_id: Optional[int] = None

    # branches & projects
    target_branch: Optional[str] = None
    source_branch: Optional[str] = None
    target_project_id: Optional[int] = None
    source_project_id: Optional[int] = None

    # timing/meta
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    last_edited_at: Optional[str] = None
    last_edited_by_id: Optional[int] = None
    prepared_at: Optional[str] = None

    # merge status (GitLab notes merge_status is deprecated; prefer detailed_merge_status)
    merge_status: Optional[str] = Field(default=None)  # deprecated
    detailed_merge_status: Optional[str] = None

    url: Optional[str] = None
    description: Optional[str] = None
    blocking_discussions_resolved: Optional[bool] = None
    work_in_progress: Optional[bool] = None
    draft: Optional[bool] = None
    first_contribution: Optional[bool] = None

    # time tracking (optional)
    total_time_spent: Optional[int] = None
    time_change: Optional[int] = None
    human_total_time_spent: Optional[str] = None
    human_time_change: Optional[str] = None
    human_time_estimate: Optional[str] = None

    # nested objects used in logs
    source: Optional[GitLabProjectModel] = None
    target: Optional[GitLabProjectModel] = None
    last_commit: Optional[MRCommitModel] = None
    labels: Optional[List[MRLabelModel]] = None

    # present only when there are *actual* code changes (push, applied suggestion)
    oldrev: Optional[str] = None
