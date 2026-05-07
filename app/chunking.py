from langchain_text_splitters import RecursiveCharacterTextSplitter

def build_chunks(messages):
    text = " ".join(messages[:100000])  # limit for performance

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1500,
        chunk_overlap=100
    )

    docs = splitter.create_documents([text])

    print(f"✅ Created {len(docs)} chunks")
    return docs