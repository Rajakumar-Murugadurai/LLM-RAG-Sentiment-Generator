"""
Fine-tune DistilBERT on Yelp restaurant review sentiment classification.

Usage:
  1. First run: python fine_tuning/dataset_prep.py
  2. Then run:  python fine_tuning/fine_tune_sentiment.py

The fine-tuned model is saved to ./fine_tuned_model/
"""
import os
import numpy as np
from datasets import load_from_disk
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification,
    TrainingArguments,
    Trainer,
)
from sklearn.metrics import accuracy_score, f1_score

MODEL_NAME = "distilbert-base-uncased"
NUM_LABELS = 5  # Yelp: 0-4 stars
OUTPUT_DIR = "./fine_tuned_model"
DATA_DIR = "./fine_tuning/data"


def compute_metrics(eval_pred):
    logits, labels = eval_pred
    preds = np.argmax(logits, axis=-1)
    return {
        "accuracy": accuracy_score(labels, preds),
        "f1_weighted": f1_score(labels, preds, average="weighted"),
    }


def main():
    # Load prepared dataset
    if not os.path.exists(f"{DATA_DIR}/train"):
        print("Dataset not found. Run dataset_prep.py first!")
        print("Running dataset_prep.py...")
        from dataset_prep import prepare_dataset
        prepare_dataset()

    print("Loading tokenized dataset...")
    train_ds = load_from_disk(f"{DATA_DIR}/train")
    test_ds = load_from_disk(f"{DATA_DIR}/test")

    # Set format
    train_ds.set_format("torch", columns=["input_ids", "attention_mask", "label"])
    test_ds.set_format("torch", columns=["input_ids", "attention_mask", "label"])

    # Load model
    print(f"Loading {MODEL_NAME}...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME, num_labels=NUM_LABELS)

    # Training args
    training_args = TrainingArguments(
        output_dir="./fine_tuning/checkpoints",
        num_train_epochs=3,
        per_device_train_batch_size=16,
        per_device_eval_batch_size=32,
        eval_strategy="epoch",
        save_strategy="epoch",
        logging_steps=50,
        load_best_model_at_end=True,
        metric_for_best_model="f1_weighted",
        report_to="none",
        fp16=False,  # Set True if GPU available
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_ds,
        eval_dataset=test_ds,
        compute_metrics=compute_metrics,
    )

    print("Starting fine-tuning...")
    trainer.train()

    # Evaluate
    results = trainer.evaluate()
    print(f"\nEvaluation Results: {results}")

    # Save
    trainer.save_model(OUTPUT_DIR)
    tokenizer.save_pretrained(OUTPUT_DIR)
    print(f"\nModel saved to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()

