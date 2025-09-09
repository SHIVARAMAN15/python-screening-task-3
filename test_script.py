from transformers import AutoTokenizer, AutoModelForMaskedLM
import torch

# Load the CodeBERT model and tokenizer
model_name = "microsoft/codebert-base"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForMaskedLM.from_pretrained(model_name)

# Sample Python code snippet
code_snippet = """
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)
"""

# Tokenize the input code
inputs = tokenizer(code_snippet, return_tensors="pt")

# Get model predictions
with torch.no_grad():
    outputs = model(**inputs)

# Display the logits for masked language modeling (for demonstration)
print("Model outputs (logits):")
print(outputs.logits)

print("\nTokenized input:")
print(inputs.input_ids)

print("\nDecoded tokens:")
for token_id in inputs.input_ids[0]:
    print(tokenizer.decode(token_id.item()))
