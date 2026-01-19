# IT Support Assistant: Agentic RAG

This project is built using an agentic RAG architecture. It explains IT incidents by combining:

* Structured incident data (SQLite)
* Historical incident knowledge (FAISS)
* Natural language explanations using gemini

The system is designed to simulate how real IT support teams analyze, explain, and communicate incident impact and resolution.

## Features:

* db.py: To connect the database and fetch the incident_id.
* init_db.py: To enter the data of two tables (systems and incidents).
* agent.py:  fetches incident facts from SQLite, system metadata, calls FAISS reasoning via resolve_issue.py, and returns
everything into a single structured response
* build_faiss.py: To convert incident explanations into vectors, embedd them using all-MiniLM-L6-v2, and save them.
* faiss_helper.py: To load the saved data and run a query for the incident_id provided.
* llm_client: To initialise gemini-2.5-flash model.
* chat_router.py: To extract incident_id and ask the llm to generate the response.
* conversation_store.py: To save the memory and remember the incident_id.
* resolve_issue.py: To genarate a reason for the issue.
* run_agent.py: To run the agent and saved in answer.log file.


## Database Schema

### incidents table

* incident_id
* service_name
* error_code
* severity
* reported_at
* status

### systems table

* service_name
* owner_team
* environment
* criticality

## FAISS

FAISS stores:

1. Error code explanations
2. Root cause patterns
3. Resolution strategies

### Technologies Used:

1. Sqlite3
2. gemini-2.5-flash
3. FAISS
4. sentence_transformers 