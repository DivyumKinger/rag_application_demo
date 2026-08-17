import logging
import os
import warnings

from dotenv import load_dotenv

# Load environment variables from .env file at startup
load_dotenv()

# 1. Suppress Python warnings (DeprecationWarning, UserWarning, etc.)
warnings.filterwarnings("ignore")

# 2. Suppress Hugging Face progress bars, warnings, and verbosity
os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"
os.environ["TRANSFORMERS_VERBOSITY"] = "error"
os.environ["PYTHONWARNINGS"] = "ignore"

# 3. Suppress internal SDK loggers
logging.getLogger("google").setLevel(logging.ERROR)
logging.getLogger("langchain").setLevel(logging.ERROR)

from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

CHROMA_PATH = "./chroma_db"

# 1. Initialize local embedding model (loads from local disk cache)
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# 2. Reuse existing ChromaDB if available; otherwise, parse PDF and build database
if os.path.exists(CHROMA_PATH) and os.listdir(CHROMA_PATH):
    vectorstore = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)
else:
    pdf_path = "your-document.pdf"
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(
            f"PDF document '{pdf_path}' not found. Please place it in the current directory."
        )

    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    chunks = splitter.split_documents(documents)

    vectorstore = Chroma.from_documents(
        documents=chunks, embedding=embeddings, persist_directory=CHROMA_PATH
    )

# 3. Retriever and Gemini Setup
retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

prompt = ChatPromptTemplate.from_template("""
Answer the question using only the provided context.
If the context does not answer the question, say "I don't have enough information."

Context:
{context}

Question: {question}

Answer:
""")


def ask_pdf(question: str) -> str:
    retrieved_docs = retriever.invoke(question)
    context = "\n\n---\n\n".join([doc.page_content for doc in retrieved_docs])
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"context": context, "question": question})


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
        print(f"Question: {query}")
        print(f"Answer: {ask_pdf(query)}")
    else:
        # Check if stdin is interactive
        if sys.stdin.isatty():
            print(
                "Native RAG Application initialized. Ask your questions below (type 'exit' to quit)."
            )
            while True:
                try:
                    query = input("\nQuestion: ").strip()
                    if not query:
                        continue
                    if query.lower() in ("exit", "quit"):
                        break
                    print("Answering...")
                    print(f"Answer: {ask_pdf(query)}")
                except KeyboardInterrupt:
                    print("\nExiting...")
                    break
        else:
            # Non-interactive fallback
            query = "What is this document about?"
            print(f"Question: {query}")
            print(f"Answer: {ask_pdf(query)}")
