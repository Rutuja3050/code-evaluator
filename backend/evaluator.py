import ast
import json
import numpy as np

from keras.models import load_model
from keras.preprocessing.text import tokenizer_from_json
from keras.preprocessing.sequence import pad_sequences

# ✅ LOAD MODEL
model = load_model("model.h5")

# ✅ LOAD TOKENIZER
with open("tokenizer.json") as f:
    tokenizer = tokenizer_from_json(f.read())


# ✅ FEATURE EXTRACTION (TEXT → SEQUENCE)
def extract_features(code):
    seq = tokenizer.texts_to_sequences([code])
    padded = pad_sequences(seq, maxlen=500)
    return padded


def evaluate_code(code):
    issues = []
    feedback = []

    # ✅ Syntax check
    try:
        ast.parse(code)
    except Exception as e:
        return {
            "score": 0,
            "issues": ["Syntax Error"],
            "feedback": [str(e)]
        }

    # ✅ ML Prediction
    X = extract_features(code)
    score = float(model.predict(X)[0][0])

    # Normalize score (optional)
    score = round(score, 2)

    # ✅ Rule-based checks
    if "global" in code:
        issues.append("Avoid global variables")
        feedback.append("Global variables reduce maintainability")

    if "print" not in code:
        issues.append("No output statement")
        feedback.append("Add print statements to show output")

    if "def " not in code:
        issues.append("No functions used")
        feedback.append("Use functions for modular code")

    if len(code) < 20:
        issues.append("Code too short")
        feedback.append("Write more meaningful logic")

    # ✅ If clean code
    if not issues:
        issues.append("No major issues")
        feedback.append("Good job! Clean code")

    return {
        "score": score,
        "issues": issues,
        "feedback": feedback
    }