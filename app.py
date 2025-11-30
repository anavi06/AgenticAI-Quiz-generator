from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
import google.generativeai as genai
# Load .env
load_dotenv()

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in environment variables!")
genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.0-flash")
app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/process", methods=["POST"])
def process():
    content = request.form.get("content", "")
    if not content:
        return jsonify({"error": "No input provided"}), 400

    # Generate response from Gemini
    response = model.generate_content(
        f"From the following text, generate notes, a short summary, and 5 quiz questions:\n\n{content}"
    )

    return jsonify({
        "result": response.text
    })

if __name__ == "__main__":
    app.run(debug=True)
    from waitress import serve
    serve(app, host="0.0.0.0", port=8080)
