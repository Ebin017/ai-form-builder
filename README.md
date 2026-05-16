# AI-Powered Form Builder & Document Autofill System

# Demo Video

[Watch Demo Video]((https://drive.google.com/file/d/1cof52_4NaRmo2ulrCmlbArymT5vHVkZn/view?usp=drive_link))

## Overview

An AI-powered schema-aware document extraction system that dynamically builds forms and intelligently autofills them from uploaded documents using OCR and LLM-based reasoning.

The platform supports dynamic form creation, AI-assisted document understanding, validation workflows, reusable form schemas, and persistent submissions.

---

# Features

## Admin Features
- Dynamic form builder
- Add/delete form fields
- Schema-driven architecture
- Import/export form schemas
- Live form preview

## User Features
- Upload PDF/image documents
- AI-powered autofill
- OCR-based text extraction
- Editable review workflow
- Required-field validation
- Persistent form submissions

---

# Supported Field Types

- Single-line text
- Multi-line text
- Number
- Date
- Dropdown
- Checkbox

---

# AI Architecture

The system uses a schema-aware extraction pipeline:

Document → OCR → Dynamic Prompt Builder → LLM Extraction → Validation → Review

Instead of relying on predefined templates, the AI dynamically adapts extraction logic based on runtime-generated form schemas.

---

# Technologies Used

## Frontend/UI
- Streamlit

## OCR & Document Processing
- pdfplumber
- pytesseract
- Pillow

## AI/LLM
- Groq API
- Llama 3.3 70B

## Backend Utilities
- Python
- JSON
- dotenv

---

# Project Structure

```bash
ai_form_builder/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── submitted_forms.json
│
├── services/
│   ├── __init__.py
│   ├── extractor.py
│   ├── ocr_service.py
│   ├── prompt_builder.py
│   └── validation.py
```

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <repo-url>
cd ai_form_builder
```

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key
```

---

## 5. Run Application

```bash
streamlit run app.py
```

---

# Assumptions

- Documents are primarily English
- OCR quality depends on image clarity
- Users manually review extracted values before submission
- Low-confidence extractions remain blank instead of guessing

---

# Tradeoffs

- Streamlit used for rapid AI prototyping
- Prompt-based extraction used instead of fine-tuned models
- Local JSON persistence used instead of database storage
- Focus prioritized on schema-aware extraction pipeline

---

# Future Improvements

- Confidence scoring
- Multi-user authentication
- Database integration
- Real-time extraction streaming
- Drag-and-drop field ordering
- Fine-tuned extraction models

---

# Key Architectural Decision

The extraction pipeline was designed to be schema-driven so the AI agent can generalize across arbitrary form structures instead of relying on predefined templates.
