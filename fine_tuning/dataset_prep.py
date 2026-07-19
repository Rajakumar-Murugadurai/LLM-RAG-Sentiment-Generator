"""
Prepare Yelp restaurant review dataset for fine-tuning.
Downloads yelp_review_full from HuggingFace datasets, samples 5000 reviews,
tokenizes and saves to disk.
"""
from datasets import load_dataset
from transformers import AutoTokenizer

MODEL_NAME = "distilbert-base-uncased"
OUTPUT_DIR = "./fine_tuning/data"
NUM_SAMPLES = 5000


def prepare_dataset():
    print("Loading Yelp Review dataset...")
    dataset = load_dataset("yelp_review_full")

    # Sample training and test sets
    train_ds = dataset["train"].shuffle(seed=42).select(range(NUM_SAMPLES))
    test_ds = dataset["test"].shuffle(seed=42).select(range(NUM_SAMPLES // 5))

    print(f"Train: {len(train_ds)}, Test: {len(test_ds)}")

    # Tokenize
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    def tokenize(batch):
        return tokenizer(batch["text"], padding="max_length", truncation=True, max_length=256)

    print("Tokenizing...")
    train_ds = train_ds.map(tokenize, batched=True, batch_size=64)
    test_ds = test_ds.map(tokenize, batched=True, batch_size=64)

    # Save
    train_ds.save_to_disk(f"{OUTPUT_DIR}/train")
    test_ds.save_to_disk(f"{OUTPUT_DIR}/test")
    print(f"Saved to {OUTPUT_DIR}")


if __name__ == "__main__":
    prepare_dataset()

