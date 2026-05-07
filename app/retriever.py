from app.topic import get_relevant_topics

def retrieve(query, db, bm25, topic_data):

    dense_docs = db.similarity_search(query, k=5)
    dense_texts = [d.page_content for d in dense_docs]

    sparse_docs = bm25.search(query, k=5)

    combined = list(set(dense_texts + sparse_docs))

    topic_hits = get_relevant_topics(query, topic_data)

    return combined[:5], topic_hits[:2]