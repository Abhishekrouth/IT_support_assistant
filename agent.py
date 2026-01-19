import sqlite3
from resolve_issue import resolve_query

DB_PATH = "databases/IT_support.db"

def run_agent(incident_id):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        SELECT incident_id, service_name, error_code, severity, status
        FROM incidents
        WHERE incident_id = ?
    """, (incident_id,))
    incident = cur.fetchone()

    if not incident:
        return {"error": "Incident not found"}

    incident_id, service_name, error_code, severity, status = incident

    cur.execute("""
        SELECT owner_team, environment, criticality
        FROM systems
        WHERE service_name = ?
    """, (service_name,))
    system = cur.fetchone()

    conn.close()

    if not system:
        return {"error": "System metadata not found"}

    owner_team, environment, criticality = system

    context = f"{error_code} {service_name} {environment}"
    faiss_result = resolve_query(context)

    return {
        "incident_id": incident_id,
        "service_name": service_name,
        "error_code": error_code,
        "severity": severity,
        "status": status,
        "environment": environment,
        "criticality": criticality,
        "root_cause": faiss_result["reasoning"]
    }


