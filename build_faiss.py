from sentence_transformers import SentenceTransformer
import faiss
import pickle
import os

os.makedirs("faiss_data", exist_ok=True)

documents = [
    "AUTH_503 errors usually indicate authentication service unavailability caused by upstream dependency failures or resource exhaustion during traffic spikes.",    
    "Authentication service incidents in production environments are often caused by expired certificates, database connection pool exhaustion, or identity provider outages.",
    "AUTH_503 issues are commonly resolved by restarting authentication pods, increasing connection pool limits, and validating SSL certificate expiry.",
    "PAY_TIMEOUT errors typically occur when payment gateways fail to respond within timeout limits due to network latency or slow downstream services.",
    "Payment service incidents with high severity often correlate with peak traffic hours and slow database queries.",
    "PAY_TIMEOUT issues are usually fixed by increasing timeout thresholds and optimizing long-running database queries.",
    "SMTP_CONN_FAIL errors usually indicate failed connections to mail servers caused by network issues or incorrect SMTP configuration.",
    "Email service issues in staging environments generally have lower business impact unless they block release or testing pipelines.",
    "Incidents affecting authentication services in production are considered critical because they block access to all downstream services.",
    "Production incidents with unresolved status should be prioritized higher than similar issues in staging or development environments."
]

model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(documents)

dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

faiss.write_index(index, "faiss_data/it_support.index")

with open("faiss_data/it_support_docs.pkl", "wb") as f:
    pickle.dump(documents, f)
