from flask import Flask, request, jsonify
from flask_cors import CORS

from evaluator import evaluate_code

# ---------------- INIT APP ----------------
app = Flask(__name__)
CORS(app)   # ✅ Important for frontend connection


# ---------------- HOME ROUTE ----------------
@app.route("/")
def home():
    return "✅ Code Evaluator Backend is Running!"


# ---------------- EVALUATE API ----------------
@app.route("/evaluate", methods=["POST"])
def evaluate():
    try:
        data = request.get_json()

        # ✅ Get code from frontend
        code = data.get("code", "")

        if not code.strip():
            return jsonify({
                "score": 0,
                "issues": "Empty code",
                "feedback": "Please enter some code"
            })

        # ✅ Call evaluator
        result = evaluate_code(code)

        # ✅ Send response to frontend
        return jsonify({
            "score": result["score"],
            "issues": ", ".join(result["issues"]),
            "feedback": ", ".join(result["feedback"])
        })

    except Exception as e:
        return jsonify({
            "score": 0,
            "issues": "Server Error",
            "feedback": str(e)
        })


# ---------------- RUN SERVER ----------------
if __name__ == "__main__":
    app.run(debug=True)