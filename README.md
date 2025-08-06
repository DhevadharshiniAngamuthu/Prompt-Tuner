# 🎯 Prompt Tuner

> **Transform your rough prompts into powerful, effective AI instructions**

A RAG-powered application that analyzes your prompts and suggests improvements based on prompt engineering best practices from OpenAI documentation and expert resources.

![Prompt Tuner Demo](https://img.shields.io/badge/Status-Ready%20to%20Use-brightgreen)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.29.0-red)
![LangChain](https://img.shields.io/badge/LangChain-0.1.0-yellow)

## ✨ Features

- 🔍 **RAG-Powered Analysis** - Retrieves relevant best practices from prompt engineering resources
- 🎯 **Smart Improvements** - Suggests specific enhancements with explanations
- 📚 **Expert Knowledge** - Based on OpenAI guidelines and prompt engineering expertise
- 🎨 **Beautiful UI** - Clean, intuitive Streamlit interface
- 📋 **Copy-Ready Output** - Get optimized prompts ready to use
- 🔄 **Real-time Processing** - Instant feedback and suggestions

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- OpenAI API key

### Installation

1. **Clone or download the project**
   ```bash
   # If cloning from a repository
   git clone <repository-url>
   cd prompt-tuner
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key**
   Create a `.env` file in the project root:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

4. **Create the embeddings database** (one-time setup)
   ```bash
   python create_embeddings.py
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

6. **Open your browser** to `http://localhost:8501`

## 📖 How to Use

1. **Enter your prompt** - Type or paste your rough prompt in the text area
2. **Click "Tune My Prompt"** - The AI will analyze and improve your prompt
3. **Review suggestions** - See the improved version with detailed explanations
4. **Copy and use** - Take the optimized prompt and use it in your AI interactions

### Example Transformation

**Before:**
```
Tell me about AI
```

**After:**
```
You are a technology educator explaining complex concepts to business professionals. 
Provide a comprehensive overview of Artificial Intelligence that covers:

1. Definition and core concepts
2. Main types of AI (narrow, general, superintelligent)
3. Current real-world applications in business
4. Benefits and limitations
5. Future implications for industries

Format your response with clear headings and bullet points. 
Use business-friendly language and include specific examples.
Target length: 600-800 words.
```

## 🏗️ Project Structure

```
prompt-tuner/
│
├── app.py                    # Main Streamlit application
├── create_embeddings.py      # Script to build vector database
├── requirements.txt          # Python dependencies
├── env_template.txt         # Environment variable template
├── README.md               # This file
│
├── prompt_examples/        # Knowledge base documents
│   ├── openai_best_practices.md
│   ├── prompt_engineering_guide.md
│   └── effective_prompting_techniques.md
│
├── utils/
│   └── rag_chain.py        # RAG chain implementation
│
└── embeddings/             # Vector database (created after setup)
    ├── index.faiss
    └── index.pkl
```

## 🔧 Technical Details

### Stack
- **Frontend**: Streamlit
- **Backend**: LangChain + OpenAI
- **Vector Database**: FAISS
- **Embeddings**: OpenAI text-embedding-ada-002
- **LLM**: GPT-3.5-turbo

### How It Works
1. **Knowledge Base**: Curated prompt engineering resources are embedded into a FAISS vector database
2. **Retrieval**: When you submit a prompt, the system finds relevant best practices
3. **Generation**: GPT-3.5-turbo uses the retrieved context to suggest improvements
4. **Analysis**: The system explains what changes were made and why

### Key Components

- **`rag_chain.py`** - Core RAG implementation with LangChain
- **`create_embeddings.py`** - Builds the vector database from markdown documents
- **`app.py`** - Streamlit UI with clean, professional design
- **`prompt_examples/`** - Curated knowledge base of prompt engineering best practices

## 🎨 Customization

### Adding More Knowledge Sources
1. Add new `.md` files to the `prompt_examples/` directory
2. Run `python create_embeddings.py` to rebuild the vector database
3. Restart the app

### Modifying the Improvement Logic
Edit the prompt template in `utils/rag_chain.py` to change how suggestions are generated.

### UI Customization
Modify the CSS styles in `app.py` to change the appearance.

## 🔍 Troubleshooting

### Common Issues

**"OpenAI API Key Missing"**
- Ensure your `.env` file exists with `OPENAI_API_KEY=your_key`
- Check that the key is valid and has sufficient credits

**"Embeddings Missing"**
- Run `python create_embeddings.py`
- Ensure the `prompt_examples/` directory contains `.md` files

**"Module not found" errors**
- Run `pip install -r requirements.txt`
- Ensure you're using Python 3.8+

**Slow performance**
- Consider using a local embedding model instead of OpenAI
- Reduce chunk size in `create_embeddings.py`

## 🤝 Contributing

Want to improve Prompt Tuner? Here are some ideas:

- **Add more knowledge sources** - Include additional prompt engineering resources
- **Improve the UI** - Add features like prompt history, favorites, or templates
- **Enhance the RAG logic** - Better retrieval algorithms or prompt templates
- **Add export options** - Save improved prompts to files
- **Multi-language support** - Support for non-English prompts

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- OpenAI for their excellent prompt engineering documentation
- The LangChain team for making RAG implementation simple
- The Streamlit team for the beautiful UI framework
- The prompt engineering community for sharing best practices

## 🚀 What's Next?

Ideas for future enhancements:
- **Prompt templates** - Pre-built templates for common use cases
- **A/B testing** - Compare different prompt versions
- **Prompt analytics** - Track which improvements work best
- **Team collaboration** - Share and collaborate on prompts
- **Integration APIs** - Connect with other tools and platforms

---

**Made with ❤️ for the AI community**

*Happy prompting! 🎯* 