from fastapi import FastAPI
from app.dataloader import load_messages
from app.chunking import build_chunks
from app.vectorstore import build_vector_db
from app.checkpoint import build_checkpoints
from app.persona import extract_persona
from app.rag import answer_query
from app.bm25_retriever import BM25Retriever
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

print("🚀 Starting system...")

messages = load_messages("data/conversations.csv")

messages = messages[:50000]   # 🔥 LIMIT

docs = build_chunks(messages)
docs = docs[:1000]   # 🔥 LIMIT (VERY IMPORTANT)

db = build_vector_db(docs)

bm25_docs = [d.page_content for d in docs]
bm25 = BM25Retriever(bm25_docs)

print("👉 Building checkpoints...")

topic_data, checkpoints = build_checkpoints(messages)

print("👉 Extracting persona...")

persona = extract_persona(messages)

print("🎯 System ready!")


@app.get("/")
def home():
    return {"status": "running"}


@app.get("/ask")
def ask(q: str):
    return {"answer": answer_query(q, db, bm25, topic_data, persona)}


@app.get("/persona")
def get_persona():
    return {"persona": persona}