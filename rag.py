with open("data/knowledge_base.txt", "r", encoding="utf-8") as file:
    knowledge_base = file.read()
def create_chunks(text):
    chunks = text.split("\n\n")
    chunks = [chunk.strip() for chunk in chunks if chunk.strip()]
    
    return chunks


knowledge_chunks = create_chunks(knowledge_base)
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model="sentence-transformers/all-MiniLM-L6-v2"
)

from langchain_community.vectorstores import FAISS

vector_store = FAISS.from_texts(
    knowledge_chunks,
    embedding=embeddings
)
def retrieve_context(query):
    docs = vector_store.similarity_search(query, k=3)

    context = "\n".join([doc.page_content for doc in docs])

    return context

