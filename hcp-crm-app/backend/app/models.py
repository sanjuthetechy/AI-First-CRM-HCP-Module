from sqlalchemy import Column, Integer, String, DateTime, Text, JSON
from .database import Base
from datetime import datetime

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    hcp_name = Column(String, index=True)
    hcp_specialty = Column(String)
    interaction_date = Column(DateTime, default=datetime.utcnow)
    discussion_topics = Column(JSON) # e.g., ["Drug X", "Trial Y"]
    summary = Column(Text)
    next_steps = Column(Text)
    sentiment = Column(String)
