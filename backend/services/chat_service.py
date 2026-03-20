from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain_chroma import Chroma

embeddings = OllamaEmbeddings(model="nomic-embed-text")

vector_store = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)

llm = OllamaLLM(model="llama3")

def retrieve_context(question):
    results = vector_store.similarity_search(question, k=4)
    return results

def generate_answer(question):

    docs = retrieve_context(question)

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
    You are an AI assistant that answers questions ONLY using the provided context.

    If the answer is NOT present in the context, respond with:
    "I don't know based on the provided documents."

    Do NOT use any external knowledge.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """
    response = llm.invoke(prompt)

    sources = [doc.page_content for doc in docs]

    return response, sources

if __name__ == "__main__":
    question = "What is RAG?"
    answer = generate_answer(question)
    print("\nAnswer:\n")
    print(answer)
