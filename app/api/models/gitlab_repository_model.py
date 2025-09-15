from typing import Optional
from pydantic import BaseModel


class GitLabRepositoryModel(BaseModel):
    url: Optional[str] = None
    name: Optional[str] = None
    homepage: Optional[str] = None
    description: Optional[str] = None
