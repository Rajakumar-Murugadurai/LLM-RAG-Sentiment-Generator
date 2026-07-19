# AI-Powered Restaurant Management System

## 🍽️ Project Overview
An end-to-end NLP-based AI application for the **Restaurant Management** domain, built with **Streamlit**, **HuggingFace Transformers**, and **FAISS**.

## 🧠 NLP Sub-Tasks
1. **Sentiment Analysis** — Analyze customer reviews (1-5 stars) using `nlptown/bert-base-multilingual-uncased-sentiment`
2. **Text Generation** — Generate menu descriptions using `GPT-2`
3. **Question Answering** — Extractive QA using `deepset/minilm-uncased-squad2`
4. **RAG Chatbot** — Retrieval-Augmented Generation using Sentence-Transformers + FAISS + QA pipeline

## 📁 Project Structure
```
API2/
├── app.py                              # Main Streamlit app (home page)
├── requirements.txt                    # Python dependencies
├── pages/
│   ├── 1_Sentiment_Analysis.py         # Customer review sentiment analysis
│   ├── 2_Text_Generation.py            # Menu description generator
│   ├── 3_Question_Answering.py         # Extractive QA
│   └── 4_RAG_Chatbot.py               # RAG-powered chatbot
├── fine_tuning/
│   ├── dataset_prep.py                 # Download & prepare Yelp dataset
│   └── fine_tune_sentiment.py          # Fine-tune DistilBERT
├── rag/
│   ├── document_loader.py              # Load & chunk documents
│   ├── vector_store.py                 # FAISS vector store
│   └── rag_chain.py                    # RAG pipeline
├── knowledge_base/
│   └── restaurant_manual.txt           # Restaurant operations manual
└── utils/
    ├── __init__.py
    └── models.py                       # Centralized model loading
```

## 🚀 Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Streamlit app
```bash
streamlit run app.py
```

### 3. (Optional) Fine-tune the sentiment model
```bash[app.py](app.py)
python fine_tuning/dataset_prep.py
python fine_tuning/fine_tune_sentiment.py
```
After fine-tuning, the Sentiment Analysis page will show a toggle to switch between base and fine-tuned models.

## 🔧 Components

### I. AI Application (3 NLP Sub-Tasks)
- All sub-tasks contribute to a unified restaurant management objective
- Models run locally via HuggingFace Transformers (no API keys needed)

### II. Fine-Tuning
- Dataset: `yelp_review_full` from HuggingFace Datasets (5000 samples)
- Model: `distilbert-base-uncased` fine-tuned for 5-class sentiment classification
- Metrics: Accuracy + Weighted F1

### III. RAG Model
- Knowledge base: Restaurant operations manual (menu, hours, policies, etc.)
- Embedding: `sentence-transformers/all-MiniLM-L6-v2`
- Vector store: FAISS (IndexFlatL2)
- QA: `deepset/minilm-uncased-squad2` over retrieved context
- Interactive chat interface with source attribution

