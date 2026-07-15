import json
from langchain.tools import tool
from .database import SessionLocal
from .models import Interaction
from pydantic import BaseModel, Field
from typing import List, Optional

def get_session():
    return SessionLocal()

@tool
def log_interaction(hcp_name: str, hcp_specialty: str, discussion_topics: List[str], summary: str, next_steps: str, sentiment: str) -> str:
    """Logs a new interaction with an HCP (Healthcare Professional) into the CRM database."""
    session = get_session()
    try:
        new_interaction = Interaction(
            hcp_name=hcp_name,
            hcp_specialty=hcp_specialty,
            discussion_topics=discussion_topics,
            summary=summary,
            next_steps=next_steps,
            sentiment=sentiment
        )
        session.add(new_interaction)
        session.commit()
        session.refresh(new_interaction)
        return f"Successfully logged interaction with ID {new_interaction.id} for {hcp_name}."
    except Exception as e:
        session.rollback()
        return f"Error logging interaction: {str(e)}"
    finally:
        session.close()

@tool
def edit_interaction(interaction_id: int, field_to_update: str, new_value: str) -> str:
    """Edits an existing interaction in the CRM database.
    field_to_update must be one of: 'hcp_name', 'hcp_specialty', 'summary', 'next_steps', 'sentiment'."""
    session = get_session()
    try:
        interaction = session.query(Interaction).filter(Interaction.id == interaction_id).first()
        if not interaction:
            return f"Interaction with ID {interaction_id} not found."
        
        if hasattr(interaction, field_to_update):
            setattr(interaction, field_to_update, new_value)
            session.commit()
            return f"Successfully updated '{field_to_update}' for interaction {interaction_id}."
        else:
            return f"Field '{field_to_update}' does not exist on Interaction model."
    except Exception as e:
        session.rollback()
        return f"Error editing interaction: {str(e)}"
    finally:
        session.close()

@tool
def get_hcp_history(hcp_name: str) -> str:
    """Retrieves the history of past interactions with a specific HCP."""
    session = get_session()
    try:
        interactions = session.query(Interaction).filter(Interaction.hcp_name.ilike(f"%{hcp_name}%")).order_by(Interaction.interaction_date.desc()).all()
        if not interactions:
            return f"No past interactions found for HCP: {hcp_name}."
        
        history = []
        for i in interactions:
            topics = ", ".join(i.discussion_topics) if i.discussion_topics else "None"
            history.append(f"Date: {i.interaction_date.strftime('%Y-%m-%d')}, Topics: {topics}, Summary: {i.summary}, Next Steps: {i.next_steps}")
        return "\n".join(history)
    except Exception as e:
        return f"Error retrieving history: {str(e)}"
    finally:
        session.close()

@tool
def suggest_detailing_content(hcp_specialty: str, discussion_topics: List[str]) -> str:
    """Suggests scientific publications, FDA labels, or sales brochures to send to the HCP based on their specialty and discussed topics."""
    # Mock logic for suggestions
    suggestions = []
    if "Oncology" in hcp_specialty or "oncology" in hcp_specialty.lower():
        suggestions.append("Recent Phase-3 Clinical Trial Data for Oncology Drug X")
        suggestions.append("FDA Label Update for Oncology Drug X")
    elif "Cardiology" in hcp_specialty or "cardiology" in hcp_specialty.lower():
        suggestions.append("Heart Health Brochure 2026")
    
    if not suggestions:
        suggestions.append("General Company Product Overview Brochure")
        
    return f"Suggested Content to send:\n- " + "\n- ".join(suggestions)

@tool
def schedule_follow_up(hcp_name: str, next_steps: str) -> str:
    """Drafts a calendar task or follow-up email reminder based on the next steps."""
    # Mock scheduling logic
    task = f"Drafted calendar invite: Follow-up with {hcp_name}. Action: {next_steps}"
    return task

TOOLS = [
    log_interaction,
    edit_interaction,
    get_hcp_history,
    suggest_detailing_content,
    schedule_follow_up
]
