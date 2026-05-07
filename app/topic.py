from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

def detect_topics(messages, threshold=0.7):

    messages = messages[:5000]   # 🔥 safety limit

    # 🔥 batch encode (FAST)
    embeddings = model.encode(messages, batch_size=64, show_progress_bar=True)

    topics = []
    current = [messages[0]]

    for i in range(1, len(messages)):
        emb1 = embeddings[i-1]
        emb2 = embeddings[i]

        sim = np.dot(emb1, emb2) / (
            np.linalg.norm(emb1) * np.linalg.norm(emb2)
        )

        if sim < threshold:
            topics.append(current)
            current = []

        current.append(messages[i])

    if current:
        topics.append(current)

    return topics


def get_relevant_topics(query, topic_data, top_k=3):
    q_emb = model.encode(query)

    scores = []
    for t in topic_data:
        t_emb = model.encode(t["summary"])

        sim = np.dot(q_emb, t_emb) / (
            np.linalg.norm(q_emb) * np.linalg.norm(t_emb)
        )

        scores.append((t["summary"], sim))

    scores.sort(key=lambda x: x[1], reverse=True)
    return [s[0] for s in scores[:top_k]]