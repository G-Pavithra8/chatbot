from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv
import os
from groq import Groq

load_dotenv()

app = Flask(__name__)

# Create Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/explain", methods=["POST"])
def explain_code():
    print("➡️ /explain route hit")

    data = request.get_json()
    print("Received JSON:", data)

    if not data:
        return jsonify({"error": "No JSON received"}), 400

    code = data.get("code")
    print("Received code:", code)

    if not code:
        return jsonify({"error": "No code provided"}), 400

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",   # ✅ UPDATED MODEL
            messages=[
                {"role": "system", "content": "You are a helpful code explainer."},
                {"role": "user", "content": f"Explain the following Python code step by step:\n\n{code}"}
            ],
            temperature=0.3
        )

        explanation = response.choices[0].message.content
        print("Groq response received")

        return jsonify({"explanation": explanation})

    except Exception as e:
        print("🔥 FULL ERROR:", repr(e))
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)