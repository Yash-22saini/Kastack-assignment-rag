from app.models import llm

def rerank(query, docs):
    scored = []

    for doc in docs:
        prompt = f"""
Score relevance from 0 to 10:

Query: {query}
Doc: {doc}
"""
        score = llm.invoke(prompt).content

        try:
            score = float(score.strip())
        except:
            score = 5

        scored.append((doc, score))

    scored.sort(key=lambda x: x[1], reverse=True)

    return [d[0] for d in scored[:5]]