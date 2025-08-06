"""
Script to create embeddings from prompt engineering documents
Run this once to build the vector database for RAG retrieval
"""

import os
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings
from langchain.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from dotenv import load_dotenv
import glob

def create_embeddings():
    """Create FAISS embeddings from prompt engineering documents"""
    
    # Load environment variables
    load_dotenv()
    
    # Check if OpenAI API key is set
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Error: OPENAI_API_KEY not found in environment variables")
        print("Please set your OpenAI API key in a .env file or environment variable")
        print("Create a .env file with: OPENAI_API_KEY=your_api_key_here")
        return False
    
    print("🔄 Loading documents from prompt_examples/...")
    
    # Load all documents from prompt_examples directory
    docs_path = "prompt_examples/"
    all_docs = []
    
    if not os.path.exists(docs_path):
        print(f"❌ Error: Directory {docs_path} not found")
        return False
    
    # Get all markdown files in the directory
    file_pattern = os.path.join(docs_path, "*.md")
    files = glob.glob(file_pattern)
    
    if not files:
        print(f"❌ Error: No .md files found in {docs_path}")
        return False
    
    print(f"📄 Found {len(files)} document(s) to process:")
    
    for file_path in files:
        try:
            print(f"   - {os.path.basename(file_path)}")
            loader = TextLoader(file_path, encoding='utf-8')
            docs = loader.load()
            all_docs.extend(docs)
        except Exception as e:
            print(f"⚠️  Warning: Could not load {file_path}: {e}")
    
    if not all_docs:
        print("❌ Error: No documents were successfully loaded")
        return False
    
    print(f"✅ Loaded {len(all_docs)} document(s)")
    
    # Split documents into chunks
    print("🔄 Splitting documents into chunks...")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=100,
        separators=["\n\n", "\n", " ", ""]
    )
    chunks = splitter.split_documents(all_docs)
    print(f"✅ Created {len(chunks)} text chunks")
    
    # Create embeddings
    print("🔄 Creating embeddings with OpenAI...")
    try:
        embedding = OpenAIEmbeddings()
        
        # Create vector store
        vectordb = FAISS.from_documents(chunks, embedding)
        
        # Save to local directory
        embeddings_dir = "embeddings"
        if not os.path.exists(embeddings_dir):
            os.makedirs(embeddings_dir)
            
        vectordb.save_local(embeddings_dir)
        print(f"✅ Embeddings saved to {embeddings_dir}/")
        
    except Exception as e:
        print(f"❌ Error creating embeddings: {e}")
        return False
    
    print("🎉 Successfully created embeddings! You can now run the Streamlit app.")
    return True

if __name__ == "__main__":
    print("🚀 Prompt Tuner - Creating Embeddings")
    print("=" * 50)
    
    success = create_embeddings()
    
    if success:
        print("\n🎯 Next steps:")
        print("1. Make sure your .env file has your OpenAI API key")
        print("2. Run: streamlit run app.py")
    else:
        print("\n❌ Failed to create embeddings. Please check the errors above.") 