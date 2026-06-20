from flask import Flask, render_template, request
import google.generativeai as genai
import PyPDF2

app = Flask(__name__)

# Put your Gemini API Key here
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    file = request.files["resume"]

    pdf_reader = PyPDF2.PdfReader(file)

    text = ""

    for page in pdf_reader.pages:
        extracted = page.extract_text()

        if extracted:
            text += extracted

    prompt = f"""
    You are an ATS Resume Analyzer.
    Analyze the resume and provide:
    ATS Score: XX/100
    Top 5 Strengths:
    - Point 1
    - Point 2
    - Point 3
    - Point 4
    - Point 5
    Top 5 Missing Skills:
    - Point 1
    - Point 2
    - Point 3
    - Point 4
    - Point 5
    3 Interview Preparation Tips:
    - Tip 1
    - Tip 2
    - Tip 3
    Final Verdict:
    (Only 2 lines)

    Resume:
    {text}
    """

    response = model.generate_content(prompt)

    return render_template(
        "index.html",
        result=response.text
    )


if __name__ == "__main__":
    app.run(debug=True)

