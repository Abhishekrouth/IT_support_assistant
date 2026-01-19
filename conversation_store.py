conversation_store = {}

def get_context(session_id):
    return conversation_store.get(session_id)

def set_context(session_id, incident_id):
    conversation_store[session_id] = incident_id
