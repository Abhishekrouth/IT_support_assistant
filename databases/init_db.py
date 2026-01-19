import sqlite3
import os

os.makedirs("databases", exist_ok=True)

conn = sqlite3.connect("databases/IT_support.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS systems (
    service_name TEXT PRIMARY KEY,
    owner_team TEXT,
    environment TEXT,
    criticality TEXT
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS incidents (
    incident_id TEXT PRIMARY KEY,
    service_name TEXT NOT NULL,
    error_code TEXT NOT NULL,
    severity TEXT,
    reported_at DATETIME,
    status TEXT
);
""")

cur.execute("""
INSERT OR IGNORE INTO systems VALUES
('payment-service', 'finance-team', 'prod', 'high'),
('auth-service', 'platform-team', 'prod', 'critical'),
('email-service', 'growth-team', 'staging', 'medium');
""")

cur.execute("""
INSERT OR IGNORE INTO incidents VALUES
('INC001', 'aut`h-service', 'AUTH_503', 'critical', '2026-01-18 10:15:00', 'open'),
('INC002', 'payment-service', 'PAY_TIMEOUT', 'high', '2026-01-18 11:40:00', 'investigating'),
('INC003', 'email-service', 'SMTP_CONN_FAIL', 'medium', '2026-01-17 09:20:00', 'resolved');
""")

conn.commit()
conn.close()