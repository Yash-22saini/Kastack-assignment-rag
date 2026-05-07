# app/checkpoint.py

from app.topic import detect_topics

def build_checkpoints(messages):
    messages = messages[:10000]  # 🔥 reduce load

    topic_segments = detect_topics(messages)

    topic_data = []

    for i, seg in enumerate(topic_segments[:20]):  # 🔥 limit topics
        summary = " ".join(seg[:5])  # ❌ no LLM, just first few msgs

        topic_data.append({
            "topic_id": i,
            "messages": seg,
            "summary": summary
        })

    checkpoints_100 = []

    for i in range(0, len(messages), 100):
        chunk = messages[i:i+100]
        summary = " ".join(chunk[:5])  # ❌ no LLM
        checkpoints_100.append(summary)

    return topic_data, checkpoints_100