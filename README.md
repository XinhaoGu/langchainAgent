# Restaurant Review Q&A System

A question-answering system that uses LangChain and Ollama to answer questions about restaurant reviews. The system leverages vector embeddings and semantic search to find relevant information from a dataset of restaurant reviews.

## Features

- **Semantic Search**: Find relevant restaurant reviews using natural language queries
- **Vector Database**: Uses ChromaDB for efficient similarity search
- **Local LLM Integration**: Powered by Ollama's local language models
- **Custom Embeddings**: Utilizes mxbai-embed-large for generating embeddings

## Prerequisites

- Python 3.8+
- Ollama installed and running locally
- Required Python packages (install via `pip install -r requirements.txt`)

## Installation

1. Clone the repository:
   ```bash
   git clone [your-repository-url]
   cd langchainAgent
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # On Windows
   source venv/bin/activate  # On macOS/Linux
   ```

3. Install the required packages:
   ```bash
   pip install -r venv/requirement.txt
   ```

4. Download the required Ollama models:
   ```bash
   ollama pull llama3
   ollama pull mxbai-embed-large
   ```

## Project Structure

- `main.py`: Main application script for the Q&A interface
- `vector.py`: Handles document loading, embedding, and vector store operations
- `venv/`: Virtual environment directory
- `chrome_langchain_db/`: Directory for the Chroma vector database
- `realistic_restaurant_reviews.csv`: Sample restaurant reviews dataset

## Usage

1. Start the application:
   ```bash
   python venv/main.py
   ```

2. Enter your question about the restaurant reviews when prompted.

3. Type 'q' and press Enter to quit the application.

## How It Works

1. The system loads restaurant reviews from the CSV file.
2. It generates vector embeddings for each review using Ollama's embedding model.
3. When you ask a question:
   - The system converts your question into an embedding
   - It performs a similarity search to find the most relevant reviews
   - It uses the LLM to generate a response based on the context

## Customization

- To use a different model, modify the `model` parameter in `main.py` and `vector.py`
- Adjust the number of retrieved documents by changing the `k` parameter in `vector.py`
- Add more data by updating the `realistic_restaurant_reviews.csv` file

## Dependencies

- langchain
- langchain-ollama
- langchain-chroma
- pandas
- ollama (local installation required)


