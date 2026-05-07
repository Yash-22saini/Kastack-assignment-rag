import os

# Project structure
structure = {
    "kastack-rag": {
        "app": [
            "main.py",
            "rag.py",
            "persona.py",
            "topic.py",
            "retriever.py",
            "models.py"
        ],
        "data": ["conversations.csv"],
        "vector_db": [],
        "": ["requirements.txt", "README.md", ".env"]
    }
}

# Starter file contents
files_content = {
    "requirements.txt": """fastapi
uvicorn
pandas
langchain
langchain-community
langchain-google-genai
faiss-cpu
sentence-transformers
python-dotenv
""",

    ".env": "GOOGLE_API_KEY=your_api_key_here",

    "README.md": "# KaStack RAG Project\n\nSetup instructions coming soon.",

    "app/main.py": """from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"status": "running"}
""",

    "app/models.py": """import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.3
)
""",

    "app/rag.py": "# RAG logic here\n",

    "app/persona.py": "# Persona extraction here\n",

    "app/topic.py": "# Topic detection here\n",

    "app/retriever.py": "# Retrieval logic here\n",

    "data/conversations.csv": "conversation\nSample message here"
}


def create_structure(base_path, struct):
    for folder, contents in struct.items():
        current_path = os.path.join(base_path, folder)
        os.makedirs(current_path, exist_ok=True)

        if isinstance(contents, dict):
            create_structure(current_path, contents)
        else:
            for file in contents:
                file_path = os.path.join(current_path, file)

                # create empty or with content
                with open(file_path, "w", encoding="utf-8") as f:
                    content = files_content.get(
                        os.path.relpath(file_path, base_path).replace("\\", "/"),
                        ""
                    )
                    f.write(content)


if __name__ == "__main__":
    create_structure(".", structure)
    print("✅ Project structure created successfully!")