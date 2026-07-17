# CT200 Technical Manual Backend

A backend system for parsing technical PDF manuals, reconstructing document hierarchy, tracking multiple document versions, detecting document changes, and generating AI-powered QA test cases.

---

# Features

- PDF Parsing using PyMuPDF
- Automatic Heading Classification
- Hierarchical Tree Reconstruction
- SQLite Database Storage
- Multi-Version Document Support
- Diff Engine
- FastAPI REST APIs
- Section Selection
- AI Test Case Generation (OpenRouter LLM)
- Test Case Persistence
- Staleness Detection
- Unit Tests using Pytest

---

# Tech Stack

- Python 3.12
- FastAPI
- SQLAlchemy
- SQLite
- PyMuPDF
- OpenRouter API
- Pytest

---

# Project Structure

```
tri9t-assignment/
│
├── app/
│   ├── api/
│   ├── database/
│   ├── llm/
│   ├── models/
│   ├── parser/
│   ├── services/
│   ├── versioning/
│   └── main.py
│
├── data/
│   ├── ct200_manual.pdf
│   └── ct200_manual_v2.pdf
│
├── tests/
│
├── README.md
├── approach.md
├── requirements.txt
└── .gitignore
```

---

# Installation

Create a virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Initialize Database

```bash
python -m app.database.init_db
```

---

# Ingest Documents

Version 1

```bash
python -m app.parser.parser data/ct200_manual.pdf 1
```

Version 2

```bash
python -m app.parser.parser data/ct200_manual_v2.pdf 2
```

---

# Run FastAPI

```bash
uvicorn app.main:app --reload
```

Swagger

```
http://127.0.0.1:8000/docs
```

---

# API Endpoints

## Documents

GET

```
/documents
```

---

## Sections

GET

```
/documents/{version}/sections
```

---

## Section

GET

```
/section/{section_number}
```

---

## Diff

GET

```
/diff
```

---

## Selection

POST

```
/selection/{version}/{section}
```

GET

```
/selection
```

---

## Generate Test Cases

POST

```
/generate/{version}/{section}
```

---

## Update Staleness

POST

```
/staleness/update
```

---

# Testing

```bash
python -m pytest
```

---

# Example Workflow

```
PDF
        ↓
Parser
        ↓
Hierarchy Tree
        ↓
SQLite
        ↓
Version Comparison
        ↓
Section Selection
        ↓
LLM
        ↓
Generated Test Cases
        ↓
Staleness Detection
```

---

# Future Improvements

- OCR support for scanned PDFs
- Semantic section matching
- Vector database integration
- Authentication
- Docker deployment
- CI/CD Pipeline

---

# Author

Shashank R Patil