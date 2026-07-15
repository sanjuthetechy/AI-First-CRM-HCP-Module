from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class InteractionBase(BaseModel):
    hcp_name: str
    hcp_specialty: Optional[str] = None
    discussion_topics: Optional[List[str]] = []
    summary: Optional[str] = None
    next_steps: Optional[str] = None
    sentiment: Optional[str] = None

class InteractionCreate(InteractionBase):
    pass

class InteractionUpdate(InteractionBase):
    hcp_name: Optional[str] = None

class InteractionResponse(InteractionBase):
    id: int
    interaction_date: datetime

    class Config:
        from_attributes = True

class ChatRequest(BaseModel):
    message: str
    thread_id: str = "default_thread"

class ChatResponse(BaseModel):
    response: str
