from app.models import llm

def summarize(text):
    prompt = f"Summarize in 2-3 lines:\n{text[:2000]}"
    return llm.invoke(prompt).content