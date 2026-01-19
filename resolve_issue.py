from faiss_helper import query_faiss

def resolve_query(context):
    faiss_results = query_faiss(context, top_k=3)

    reasoning = "\n".join(faiss_results)

    return {
        "reasoning": reasoning
    }