import re
from llm_client import llm_generate
from conversation_store import get_context, set_context
from agent import run_agent

def extract_incident_id(text):
    match = re.search(r"inc\d+", text.lower())
    return match.group(0).upper() if match else None

def chat_handler(session_id, user_message):
    incident_id = extract_incident_id(user_message)

    if incident_id:
        set_context(session_id, incident_id)
    else:
        incident_id = get_context(session_id)

    if not incident_id:
        return {
            "answer": "Please provide an incident ID to continue."
        }

    agent_result = run_agent(incident_id)

    if "error" in agent_result:
        return agent_result

    clean_prompt = f"""
Explain the following IT incident clearly for a non-technical stakeholder.

Incident ID: {incident_id}
Service: {agent_result['service_name']}
Error Code: {agent_result['error_code']}
Severity: {agent_result['severity']}
Environment: {agent_result['environment']}

Root Cause:
{agent_result['root_cause']}

"""

    final_answer = llm_generate(clean_prompt.strip())

    return {
        "incident_id": incident_id,
        "answer": final_answer
    }


