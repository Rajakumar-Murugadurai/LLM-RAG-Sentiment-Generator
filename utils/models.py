import streamlit as st
import torch
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification, AutoModelForQuestionAnswering
from sentence_transformers import SentenceTransformer

@st.cache_resource(show_spinner=False)
def load_sentiment_pipeline(use_finetuned=False):
    if use_finetuned:
        import os
        model_path = os.path.join(os.path.dirname(__file__), "..", "fine_tuned_model")
        if os.path.exists(model_path):
            tokenizer = AutoTokenizer.from_pretrained(model_path)
            model = AutoModelForSequenceClassification.from_pretrained(model_path)
            return pipeline("sentiment-analysis", model=model, tokenizer=tokenizer,
                          device=0 if torch.cuda.is_available() else -1)
    return pipeline("sentiment-analysis",
                    model="nlptown/bert-base-multilingual-uncased-sentiment",
                    device=0 if torch.cuda.is_available() else -1)

@st.cache_resource(show_spinner=False)
def load_generation_pipeline():
    return pipeline("text-generation", model="gpt2",
                    device=0 if torch.cuda.is_available() else -1)

@st.cache_resource(show_spinner=False)
def load_qa_model():
    model_name = "deepset/minilm-uncased-squad2"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForQuestionAnswering.from_pretrained(model_name)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)
    return tokenizer, model, device


def answer_question(question, context):
    """Run extractive QA manually since pipeline('question-answering') was removed in transformers v5."""
    tokenizer, model, device = load_qa_model()
    inputs = tokenizer(question, context, return_tensors="pt", truncation=True, max_length=512).to(device)
    with torch.no_grad():
        outputs = model(**inputs)

    input_ids = inputs["input_ids"][0]
    # Get start/end logits
    start_logits = outputs.start_logits[0]
    end_logits = outputs.end_logits[0]

    # Find the [CLS] token score (index 0) — this represents "no answer"
    null_score = start_logits[0].item() + end_logits[0].item()

    # Find best non-null answer
    # Mask out [CLS] and question tokens (everything before first [SEP])
    sep_positions = (input_ids == tokenizer.sep_token_id).nonzero(as_tuple=True)[0]
    context_start = sep_positions[0].item() + 1 if len(sep_positions) > 0 else 1

    # Only consider context tokens
    start_logits_ctx = start_logits.clone()
    end_logits_ctx = end_logits.clone()
    start_logits_ctx[:context_start] = -float("inf")
    end_logits_ctx[:context_start] = -float("inf")

    start_idx = torch.argmax(start_logits_ctx).item()
    end_idx = torch.argmax(end_logits_ctx).item()

    # Ensure valid span
    if end_idx < start_idx:
        end_idx = start_idx
    # Limit answer length to 50 tokens
    if end_idx - start_idx > 50:
        end_idx = start_idx + 50

    best_score = start_logits[start_idx].item() + end_logits[end_idx].item()

    # Confidence: compare best answer score vs null score
    score = torch.sigmoid(torch.tensor(best_score - null_score)).item()

    answer_tokens = input_ids[start_idx:end_idx + 1]
    answer = tokenizer.decode(answer_tokens, skip_special_tokens=True).strip()

    # If score is too low or answer is empty/garbage, return not found
    if score < 0.3 or not answer or len(answer) < 2:
        return {"answer": "", "score": score, "found": False}

    return {"answer": answer, "score": score, "found": True}

@st.cache_resource(show_spinner=False)
def load_embedding_model():
    return SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

