from typing import Optional
from pydantic import BaseModel


class MRLabelModel(BaseModel):
    id: int
    title: str
    type: Optional[str] = None
    color: Optional[str] = None
    group_id: Optional[int] = None
    template: Optional[bool] = None
    project_id: Optional[int] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    description: Optional[str] = None
