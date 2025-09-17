from pydantic import BaseModel
from typing import Any, Dict, List, Literal, Optional
from app.api.models.mr_label_model import MRLabelModel
from app.api.models.gitlab_user_model import GitLabUserModel
from app.api.models.gitlab_project_model import GitLabProjectModel
from app.api.models.mr_object_attr_model import MRObjectAttributesModel
from app.api.models.gitlab_repository_model import GitLabRepositoryModel


class MergeRequestEventModel(BaseModel):
    """Top-level Merge Request webhook payload."""

    model_config = {"extra": "ignore"}
    event_type: Literal["merge_request"]
    object_kind: Literal["merge_request"]
    user: GitLabUserModel
    project: GitLabProjectModel
    object_attributes: MRObjectAttributesModel
    changes: Optional[Dict[str, Any]] = None
    labels: Optional[List[MRLabelModel]] = None
    repository: Optional[GitLabRepositoryModel] = None
    assignees: Optional[List[GitLabUserModel]] = None
    reviewers: Optional[List[GitLabUserModel]] = None
