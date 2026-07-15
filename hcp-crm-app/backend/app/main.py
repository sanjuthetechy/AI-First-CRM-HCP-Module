from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

from . import models, schemas, database
from .agent import app_agent
from langchain_core.messages import HumanMessage
import os

# Create DB tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="AI-First CRM HCP Module")

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/api/interactions", response_model=schemas.InteractionResponse)
def create_interaction(interaction: schemas.InteractionCreate, db: Session = Depends(get_db)):
    db_interaction = models.Interaction(**interaction.model_dump())
    db.add(db_interaction)
    db.commit()
    db.refresh(db_interaction)
    return db_interaction

@app.get("/api/interactions", response_model=List[schemas.InteractionResponse])
def get_interactions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    interactions = db.query(models.Interaction).order_by(models.Interaction.interaction_date.desc()).offset(skip).limit(limit).all()
    return interactions

import re

@app.post("/api/chat", response_model=schemas.ChatResponse)
def chat_with_agent(request: schemas.ChatRequest, db: Session = Depends(get_db)):
    api_key = os.environ.get("GROQ_API_KEY")
    
    # Fallback to a "Smart Mock Agent" if API Key is missing or invalid
    if not api_key or api_key == "your_groq_api_key_here":
        msg = request.message.lower()
        
        # Try to extract a name (e.g. Dr. Name)
        name_match = re.search(r'dr\.?\s*([a-zA-Z]+)', request.message, re.IGNORECASE)
        hcp_name = name_match.group(0).title() if name_match else "Unknown HCP"
        
        if "history" in msg or "information" in msg or "info" in msg:
            interactions = db.query(models.Interaction).filter(models.Interaction.hcp_name.ilike(f"%{hcp_name}%")).all()
            if interactions:
                return schemas.ChatResponse(response=f"Here is the history for {hcp_name}: I found {len(interactions)} past interaction(s) in the database. (Mock AI Mode)")
            else:
                return schemas.ChatResponse(response=f"I checked the database, but I couldn't find any past interactions for {hcp_name}. (Mock AI Mode)")
                
        elif "log" in msg or "met" in msg or "discussed" in msg or "today" in msg:
            mock_interaction = models.Interaction(
                hcp_name=hcp_name,
                hcp_specialty="General Practice" if "oncology" not in msg else "Oncology",
                discussion_topics=["Product Discussion"],
                summary=request.message,
                next_steps="Follow up requested",
                sentiment="Positive" if "positive" in msg or "interested" in msg else "Neutral"
            )
            db.add(mock_interaction)
            db.commit()
            return schemas.ChatResponse(response=f"I have successfully extracted the data and logged the interaction for {hcp_name} into the CRM! Refresh the history table below to see it. (Mock AI Mode)")
            
        else:
            return schemas.ChatResponse(response=f"Hello! I see you mentioned {hcp_name}. Since I'm currently running in Demo Mode (no Groq API Key), try asking me to 'log a meeting with {hcp_name} today' or 'get information on {hcp_name}'!")
        
    try:
        inputs = {"messages": [HumanMessage(content=request.message)]}
        result = app_agent.invoke(inputs)
        final_message = result["messages"][-1].content
        return schemas.ChatResponse(response=final_message)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
