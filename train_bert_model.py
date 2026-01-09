"""
Script to fine-tune BERT model for intent classification
Run this script to train the model: python train_bert_model.py
"""
from services.bert_intent_classifier import BERTIntentClassifier
import os
import sys

# Fix Windows console encoding
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

def main():
    # Create models directory
    os.makedirs("models", exist_ok=True)
    
    # Initialize classifier
    classifier = BERTIntentClassifier(
        model_name="distilbert-base-uncased",
        use_fine_tuned=False  # Start with pre-trained
    )
    
    if not classifier.model:
        return
    
    # Fine-tune model
    try:
        results = classifier.fine_tune(
            output_dir="models/bert_intent_classifier",
            epochs=5  # Train for 5 epochs
        )
        
    except Exception as e:
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
