from typing import Optional
from pydantic import BaseModel


class GitLabUserModel(BaseModel):
    id: int
    name: Optional[str] = None
    email: Optional[str] = None
    username: Optional[str] = None
    avatar_url: Optional[str] = None
