# AI-First CRM HCP Module

An advanced, AI-powered Customer Relationship Management (CRM) module tailored for Life Sciences and Pharmaceutical Medical Representatives. It allows users to log interactions with Healthcare Professionals (HCPs) manually or conversationally using a LangGraph-powered AI agent.

## Features
- **Modern UI**: Built with React, Vite, and Tailwind CSS. Responsive, premium look and feel.
- **AI Co-Pilot**: Integrated chat interface powered by Groq (gemma2-9b-it) and LangGraph.
- **Agentic Routing**: The LangGraph agent routes user input to 5 specific tools:
  1. `log_interaction`: Extracts data and saves it.
  2. `edit_interaction`: Modifies existing logs.
  3. `get_hcp_history`: Retrieves past context.
  4. `suggest_detailing_content`: Recommends scientific literature.
  5. `schedule_follow_up`: Drafts follow-ups.

## Architecture
The system follows a full-stack architecture:
- **Frontend**: React + Vite + Redux Toolkit. Communicates with the backend via REST API.
- **Backend**: FastAPI + SQLAlchemy (SQLite by default, ready for PostgreSQL).
- **AI Agent**: LangGraph orchestrates the conversational state and tool execution.

## Setup Instructions

### 1. Backend Setup
1. Open a terminal and navigate to the backend directory:
   ```bash
   cd hcp-crm-app/backend
   ```
2. Create and activate a virtual environment:
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate
   
   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up environment variables:
   - Copy `.env.example` to `.env`
   - Add your `GROQ_API_KEY` to the `.env` file.
5. Run the FastAPI server:
   ```bash
   uvicorn app.main:app --reload
   ```
   The backend will be available at `http://localhost:8000`.

### 2. Frontend Setup
1. Open a new terminal and navigate to the frontend directory:
   ```bash
   cd hcp-crm-app/frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```
   The frontend will be available at `http://localhost:5173`.

## Video Demonstration Flow
To demonstrate the LangGraph routing capabilities:
1. Open the UI. Show the manual entry form on the left and the AI Co-Pilot on the right.
2. In the AI Co-Pilot, paste a raw meeting transcript:
   > "Met Dr. Sharma today. She was highly interested in our oncology drug X, but requested clinical trial phase-3 data. Follow up next Monday. She seemed positive."
3. Observe the AI extracting the entities and using the `log_interaction` tool.
4. Refresh the history table to see the new entry.
5. Ask the AI: "Suggest detailing content for Dr. Sharma." (Triggers `suggest_detailing_content`).
6. Ask the AI: "Change the sentiment of Dr. Sharma's interaction to Hesitant." (Triggers `edit_interaction`).
