# CT200 Technical Manual Backend

## Overview

This project is a backend system developed for the **Tri9T AI Engineering Technical Assignment**.

The system parses technical PDF manuals, reconstructs their hierarchical structure, stores multiple document versions, detects changes across versions, allows users to create named selections of document sections, generates AI-assisted QA test cases using an LLM, and detects stale test cases whenever the documentation changes.

The implementation focuses on correctness, traceability, modularity, and maintainability.

---

# Features

## Document Parsing

- Parse technical PDF manuals
- Extract document title
- Detect headings and paragraphs
- Reconstruct hierarchical document tree
- Preserve parent-child relationships
- Compute SHA-256 content hashes for every section

---

## Versioning

- Store multiple document versions
- Preserve historical versions
- Compare document versions
- Detect:
  - Added sections
  - Modified sections
  - Removed sections
  - Unchanged sections

---

## Search & Browse

- Browse document hierarchy
- Retrieve complete node information
- Search headings
- Search document text
- View section differences across versions

---

## Selection Management

- Create named selections
- Version-pinned selections
- Retrieve stored selections

---

## AI Test Case Generation

- Generate QA test cases using OpenRouter LLM
- Structured JSON output
- Store generated test cases
- Retrieve previous generations

---

## Traceability

- Every generated test case remains linked to:
  - document version
  - selected sections
  - generated timestamp

---

## Staleness Detection

Automatically marks generated test cases as stale whenever the source documentation changes.

---

# Tech Stack

Backend

- Python 3.12
- FastAPI

Database

- SQLite
- SQLAlchemy ORM

PDF Processing

- PyMuPDF

LLM

- OpenRouter
- Poolside Laguna XS 2.1

Testing

- Pytest

Version Control

- Git
- GitHub

---

# Project Structure

```
tri9t-assignment
│
├── app
│   ├── api
│   ├── database
│   ├── llm
│   ├── models
│   ├── parser
│   ├── services
│   ├── versioning
│   └── main.py
│
├── data
│   ├── ct200_manual.pdf
│   └── ct200_manual_v2.pdf
│
├── tests
│
├── README.md
├── approach.md
├── requirements.txt
└── .gitignore
```

---

# Installation

Clone repository

```bash
git clone <repository-url>
```

Move into project

```bash
cd tri9t-assignment
```

Create virtual environment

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

# Environment Variables

Create a `.env` file.

```
OPENROUTER_API_KEY=your_api_key_here
```

---

# Initialize Database

```bash
python -m app.database.init_db
```

---

# Ingest Version 1

```bash
python -m app.parser.parser data/ct200_manual.pdf 1
```

---

# Ingest Version 2

```bash
python -m app.parser.parser data/ct200_manual_v2.pdf 2
```

---

# Run Server

```bash
uvicorn app.main:app --reload
```

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

# API Endpoints

## Documents

List available document versions

```
GET /documents
```

---

## Browse Sections

```
GET /documents/{version}/sections
```

---

## Retrieve Node

```
GET /node/{node_id}
```

---

## Search

```
GET /search?q=keyword
```

---

## Section Difference

```
GET /section/{section_number}/diff
```

---

## Named Selection

Create

```
POST /selection
```

Retrieve

```
GET /selection/{selection_name}
```

---

## Generate Test Cases

```
POST /generate/{selection_name}
```

---

## Retrieve Generated Test Cases

By Version

```
GET /testcases/version/{version}
```

By Section

```
GET /testcases/node/{section_number}
```

---

## Staleness

```
POST /staleness/update
```

---

# End-to-End Workflow

```
CT200 PDF
      │
      ▼
PyMuPDF Extraction
      │
      ▼
Heading Classification
      │
      ▼
Hierarchy Reconstruction
      │
      ▼
SQLite Storage
      │
      ▼
Version Comparison
      │
      ▼
Named Selection
      │
      ▼
OpenRouter LLM
      │
      ▼
Generated Test Cases
      │
      ▼
SQLite Storage
      │
      ▼
Staleness Detection
```

---

# Running Unit Tests

```
python -m pytest
```

---

# Design Highlights

- Modular architecture
- Version-aware storage
- Hash-based change detection
- Named selections
- AI-assisted QA generation
- Traceability preservation
- Automatic stale test detection

---

# Limitations

- Designed for digitally generated PDFs.
- OCR is not implemented because the supplied manual contains embedded text.
- Tables are extracted as plain text.
- Figures and captions are not reconstructed separately.
- Version matching relies on section numbering.

---

# Future Improvements

- OCR support for scanned PDFs
- Table reconstruction
- Figure detection
- Semantic version matching
- MongoDB integration
- Authentication
- Docker deployment
- CI/CD pipeline

---

# Author

**Shashank R Patil**

PES University

Computer Science & Engineering