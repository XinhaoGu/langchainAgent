from langchain_chroma import Chroma  # Updated import
from langchain_ollama import OllamaEmbeddings
from langchain_core.documents import Document 
import os
import pandas as pd 

# Read the CSV file (fixed typo: read.csv -> read_csv)
df = pd.read_csv("realistic_restaurant_reviews.csv")
embeddings = OllamaEmbeddings(model="mxbai-embed-large")

db_location = "./chrome_langchain_db"
add_documents = not os.path.exists(db_location)

if add_documents: 
    documents = []
    ids = []

    for i, row in df.iterrows(): 
        document = Document(
            page_content=row["Title"] + " " + row["Review"],
            metadata={"rating": row["Rating"], "date": row["Date"]}
        )
        ids.append(str(i))
        documents.append(document)

# Initialize Chroma with the correct parameters
vector_store = Chroma.from_documents(
    documents=documents if add_documents else [],
    embedding=embeddings,
    persist_directory=db_location,
    collection_name="restaurant_reviews"
)

retriever = vector_store.as_retriever(
    search_kwargs={"k": 5}
)