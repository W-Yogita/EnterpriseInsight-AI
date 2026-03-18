import os
from dotenv import load_dotenv
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

def create_vector_db():
    # 1. Load the Mumbai, Pune, Nashik files
    print("--- 📂 Loading Documents ---")
    loader = DirectoryLoader('./data', glob="./*.txt", loader_cls=TextLoader)
    docs = loader.load()
   
    # 2. Split them into chunks (important for AI to find details)
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    splits = text_splitter.split_documents(docs)
    print(f"--- ✅ Split into {len(splits)} chunks ---")

    # 3. Create the database and FORCE it to save to './db'
    print("--- 🧠 Generating Embeddings & Saving to Disk ---")
    embeddings = OpenAIEmbeddings()
    
    # This line creates the 'db' folder
    vector_db = Chroma.from_documents(
        documents=splits, 
        embedding=embeddings, 
        persist_directory="./db"
    )
    
    print("--- 🎉 Success! The 'db' folder is now created. ---")

if __name__ == "__main__":
    create_vector_db()