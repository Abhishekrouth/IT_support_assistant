import faiss
import pickle
from build_faiss import model

index = faiss.read_index("faiss_data/it_support.index")

with open("faiss_data/it_support_docs.pkl", "rb") as f:
    documents = pickle.load(f)

def query_faiss(query, top_k=3):
    query_embedding = model.encode([query])
    distances, indices = index.search(query_embedding, top_k)
    return [documents[i] for i in indices[0]]
