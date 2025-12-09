# Create a verification script to check if a software installation was successful.
import torch
import sklearn
from transformers import pipeline

print("--- Environment Check ---")
print(f"PyTorch Version: {torch.__version__}")
print(f"Scikit-learn Version: {sklearn.__version__}")
print(f"CUDA Available: {torch.cuda.is_available()}")

# Test HuggingFace pipeline
try:
    classifier = pipeline("sentiment-analysis")
    result = classifier("I love this movie!")
    print(f"HuggingFace pipeline test result: {result}")
except Exception as e:
    print(f"HuggingFace pipeline test failed: {e}")

print("All checks completed.")