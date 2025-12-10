from flask import Flask, render_template, request
import pytesseract
from PIL import Image
from groq import Groq

app = Flask(__name__)

client = Groq(api_key="my-ocr-mvp-key") 

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/process", methods=["POST"])
def process():
    file = request.files["image"]
    img = Image.open(file)

    # OCR extraction
    extracted_text = pytesseract.image_to_string(img)

    # LLM prompt
    prompt = f"""
    Extract important structured information from the following text:

    {extracted_text}

    Output a clean summary with any detected:
    - Names
    - Dates
    - Phone numbers
    - Emails
    - Addresses
    """

    # Call Groq Llama3
    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[{"role": "user", "content": prompt}]
    )

    llm_output = response.choices[0].message.content

    return render_template(
        "index.html",
        result=llm_output,
        extracted_text=extracted_text
    )

if __name__ == "__main__":
    app.run(debug=True)
