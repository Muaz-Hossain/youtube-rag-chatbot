# 🎥 YouTube RAG Chatbot (LangChain + Groq)

A Retrieval-Augmented Generation (RAG) pipeline that extracts transcripts from YouTube videos and allows users to ask questions based on the video content. 

## 🛠️ Tech Stack
- **Framework:** LangChain (LCEL)
- **LLM:** Groq (openai/gpt-oss-20b)
- **Vector Database:** FAISS
- **Embeddings:** HuggingFace (`paraphrase-multilingual-MiniLM-L12-v2` - supports Bengali & English)
- **UI:** Streamlit

## ✨ Features
- Extracts and processes YouTube transcripts.
- Splits text into chunks and generates vector embeddings.
- Uses FAISS for high-speed similarity search.
- Implements a strict prompt template to prevent LLM hallucinations.
- Built with LangChain Expression Language (LCEL).

## 🚀 How to Run Locally
1. Clone the repo: `git clone https://github.com/your-username/youtube-rag-chatbot.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file and add your Groq API key: `GROQ_API_KEY=your_key_here`
4. Run the app: `streamlit run app.py`

## ⚠️ Note on Live Deployment
The Streamlit live demo is currently unavailable because YouTube actively blocks transcript API requests from cloud server IPs. However, this pipeline runs perfectly on local machines.
