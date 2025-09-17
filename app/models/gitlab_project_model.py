from typing import Optional
from pydantic import BaseModel


class GitLabProjectModel(BaseModel):
    id: int
    url: Optional[str] = None
    name: Optional[str] = None
    web_url: Optional[str] = None
    ssh_url: Optional[str] = None
    http_url: Optional[str] = None
    homepage: Optional[str] = None
    namespace: Optional[str] = None
    avatar_url: Optional[str] = None
    description: Optional[str] = None
    git_ssh_url: Optional[str] = None
    git_http_url: Optional[str] = None
    default_branch: Optional[str] = None
    ci_config_path: Optional[str] = None
    visibility_level: Optional[int] = None
    path_with_namespace: Optional[str] = None
