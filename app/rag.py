from app.retriever import retrieve
from app.models import llm

def answer_query(query, db, bm25, topic_data, persona):

    docs, topics = retrieve(query, db, bm25, topic_data)

    context = "\n".join(docs)
    topic_context = "\n".join(topics)

    prompt = f"""
Answer concisely (max 5 lines).

Persona:
{persona}

Topics:
{topic_context}

Context:
{context}

Question:
{query}
"""

    return llm.invoke(prompt).content