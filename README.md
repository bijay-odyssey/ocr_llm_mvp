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
