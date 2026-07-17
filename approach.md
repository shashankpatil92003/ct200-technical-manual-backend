# Approach Document

## Overview

This project implements a backend system that parses technical PDF manuals, reconstructs their hierarchical structure, stores multiple document versions, detects changes across versions, and generates AI-assisted software test cases from selected sections.

The implementation follows a modular architecture where each component is responsible for a single task, making the system easy to maintain and extend.

---

# Architecture

```
                 PDF Manual
                      │
                      ▼
             PDF Text Extraction
                      │
                      ▼
            Block Classification
                      │
                      ▼
          Hierarchy Reconstruction
                      │
                      ▼
              SQLite Database
                      │
        ┌─────────────┴─────────────┐
        ▼                           ▼
   Diff Engine                Browse APIs
        │                           │
        └─────────────┬─────────────┘
                      ▼
              Section Selection
                      │
                      ▼
             OpenRouter LLM
                      │
                      ▼
          Generated Test Cases
                      │
                      ▼
           Staleness Detection
```

---

# Design Decisions

## 1. PDF Parsing

PyMuPDF was chosen because it provides reliable access to:

- Text
- Font size
- Font name
- Position (bounding boxes)

These attributes allow the parser to distinguish between document titles, headings, and body paragraphs.

---

## 2. Block Classification

Every extracted text block is classified into one of the following categories:

- TITLE
- HEADING
- PARAGRAPH

Classification uses:

- Font size
- Page number
- Heading numbering pattern (e.g. `2.1`, `3.2.1`)

---

## 3. Hierarchy Reconstruction

A stack-based algorithm reconstructs the document hierarchy.

Example:

```
2
 ├──2.1
 │     ├──2.1.1
 │     └──2.1.2
 └──2.2
```

The stack ensures that child sections are always attached to the correct parent based on heading level.

Time Complexity:

```
O(n)
```

where **n** is the number of parsed blocks.

---

# Database Design

The project uses SQLite with SQLAlchemy ORM.

### Documents

Stores metadata for every document version.

Fields include:

- id
- version
- filename
- name

---

### Nodes

Stores every document section.

Fields include:

- section number
- title
- body
- parent
- page
- content hash

---

### Selections

Stores user-selected sections for test generation.

---

### TestCases

Stores generated AI test cases together with:

- version
- section
- creation timestamp
- stale flag

---

# Versioning Strategy

Every manual is stored independently.

Each section is identified using:

```
Section Number
```

Examples:

```
2
2.1
2.1.1.1
5.3
```

This makes it possible to compare corresponding sections across different document versions.

---

# Diff Algorithm

The diff engine compares two document versions.

Comparison is performed using:

```
section_number
```

For matching sections, SHA-256 hashes of the combined title and body are compared.

Possible outcomes:

- ADDED
- REMOVED
- MODIFIED
- UNCHANGED

Time Complexity:

```
O(n)
```

using dictionary lookups.

---

# AI Test Case Generation

Users first select relevant sections.

The selected content is passed to an LLM through the OpenRouter API.

The model generates structured JSON containing:

- Test title
- Test steps
- Expected result

Generated test cases are stored in SQLite.

---

# Staleness Detection

Whenever a newer document version is available:

1. Run the Diff Engine.
2. Identify modified or added sections.
3. Compare them against stored test cases.
4. Mark affected test cases as **stale**.

This allows QA engineers to identify outdated tests quickly.

---

# API Design

The project exposes REST APIs using FastAPI.

Main endpoints include:

- Browse documents
- Browse sections
- Retrieve section content
- Compare document versions
- Select sections
- Generate AI test cases
- Update staleness status

Swagger documentation is automatically available through FastAPI.

---

# Error Handling

The system validates:

- Missing document versions
- Invalid section numbers
- Missing selections
- LLM failures
- Database lookup failures

Appropriate HTTP responses are returned instead of server crashes.

---

# Assumptions

- Manuals follow numbered heading conventions.
- Section numbers are unique within a document.
- PDFs are digitally generated (not scanned).
- Users ingest documents before requesting comparisons.

---

# Limitations

- OCR is not implemented for scanned PDFs.
- Tables are treated as plain text.
- Diff matching is based on section numbers rather than semantic similarity.
- AI-generated test cases depend on the quality and availability of the selected LLM.

---

# Future Enhancements

- OCR support using Tesseract
- Semantic section matching using embeddings
- Vector database integration
- Authentication and user management
- Docker deployment
- CI/CD pipeline
- Automatic document ingestion
- Export generated test cases to Excel or CSV

---

# Conclusion

The system successfully parses technical manuals, reconstructs their hierarchy, stores multiple document versions, detects structural changes, generates AI-assisted QA test cases, and identifies stale tests when documentation changes. The modular architecture makes the solution extensible for future enhancements.