import sqlite3

def get_db_connection():
    return sqlite3.connect("databases/IT_support.db")

def fetch_incident(incident_id):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 
            i.incident_id,
            i.service_name,
            i.error_code,
            i.severity,
            i.reported_at,
            i.status,
            s.owner_team,
            s.environment,
            s.criticality
        FROM incidents i
        JOIN systems s
        ON i.service_name = s.service_name
        WHERE i.incident_id = ?
    """, (incident_id,))

    result = cur.fetchone()
    conn.close()
    return result
