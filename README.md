# OCR + LLM MVP

A minimal Flask-based MVP that combines **OCR (Optical Character Recognition)** with a **Large Language Model (LLM)** to extract structured information from uploaded images.

The application:

1. Accepts an image upload via a web interface
2. Extracts text from the image using Tesseract OCR
3. Sends the extracted text to an LLM (via Groq)
4. Returns a clean, structured summary of key information

---

## Features

* Image upload through a simple HTML form
* OCR text extraction using `pytesseract`
* LLM-powered information extraction (names, dates, contacts, addresses)
* Lightweight Flask backend
* Minimal setup for rapid prototyping

---

## Tech Stack

* **Backend:** Flask (Python)
* **OCR:** Tesseract OCR (`pytesseract`, `Pillow`)
* **LLM:** Groq API (Llama 3)
* **Frontend:** HTML (Jinja2 templates)

---

## Project Structure

```
ocr_llm_mvp/
│
├── app.py                 # Flask application
├── templates/
│   └── index.html         # Upload form and results display
├── requirements.txt       # Python dependencies (recommended)
└── README.md
```

---

## Prerequisites

* Python 3.9+
* Tesseract OCR installed on your system
* Groq API key

### Install Tesseract

**Ubuntu/Debian**

```bash
sudo apt update
sudo apt install tesseract-ocr
```

**macOS (Homebrew)**

```bash
brew install tesseract
```

**Windows**

* Download and install from the official Tesseract repository
* Ensure `tesseract` is added to your system PATH

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/bijay-odyssey/ocr_llm_mvp.git
cd ocr_llm_mvp
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
```

3. Install dependencies:

```bash
pip install flask pytesseract pillow groq
```

4. Set your Groq API key
   Replace the placeholder in `app.py`:

```python
client = Groq(api_key="YOUR_API_KEY")
```

(Recommended: load it from environment variables instead of hardcoding.)

---


## Running the Application

```bash
python app.py
```

The app will start on:

```
http://127.0.0.1:5000
```

---

## Usage

1. Open the application in your browser
2. Upload an image containing text
3. Submit the form
4. View:

   * Raw OCR-extracted text
   * LLM-generated structured summary

---

## Example Output

The LLM attempts to identify:

* Names
* Dates
* Phone numbers
* Email addresses
* Physical addresses

Results depend on OCR quality and image clarity.

---

## Notes and Limitations

* OCR accuracy depends heavily on image resolution and text clarity
* This is an MVP and not production-hardened
* API keys should not be committed to source control
* Error handling and validation are minimal

---

## Future Improvements

* Environment-based configuration
* Better OCR preprocessing (grayscale, thresholding)
* Support for PDFs and multi-page documents
* Structured JSON output from the LLM
* Authentication and file size limits

---

## License

This project is provided as-is for learning and experimentation purposes.

---
 
