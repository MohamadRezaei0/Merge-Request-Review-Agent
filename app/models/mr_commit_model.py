from typing import Optional
from pydantic import BaseModel


class MRCommitAuthor(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None


class MRCommitModel(BaseModel):
    id: str
    url: Optional[str] = None
    title: Optional[str] = None
    message: Optional[str] = None
    timestamp: Optional[str] = None
    author: Optional[MRCommitAuthor] = None
