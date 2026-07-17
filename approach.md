# Tri9T AI Engineering Technical Assignment

**Author:** Shashank Patil

---

# 1. Problem Overview

The objective of this assignment was to build a backend system capable of parsing a technical PDF manual, reconstructing its hierarchy, supporting document versioning, generating AI-assisted QA test cases, and maintaining traceability as the document evolves.

Rather than treating the manual as plain text, the goal was to preserve the logical structure of the document so that every generated test case could always be traced back to the exact section from which it originated.

The implementation was designed around four major components:

- Document Parsing
- Version Management
- AI-based Test Generation
- Traceability & Staleness Detection

---

# 2. Overall Architecture

```
                    CT200 PDF
                        │
                        ▼
               PyMuPDF Extraction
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
        ┌───────────────┴───────────────┐
        ▼                               ▼
 Version Comparison              Search/Browse
        │                               │
        ▼                               ▼
 Named Selections                Retrieval APIs
        │
        ▼
 OpenRouter (Poolside Laguna)
        │
        ▼
 Generated Test Cases
        │
        ▼
 Staleness Detection
```

---

# 3. PDF Parsing Approach

The supplied CT-200 manuals are digitally generated PDFs containing embedded text.

Instead of applying OCR, I used **PyMuPDF** because it preserves important formatting information such as:

- Font size
- Font family
- Text position
- Page number

This metadata was used to reconstruct the document hierarchy more accurately than OCR would allow.

Each extracted block contains:

- text
- page number
- font
- font size
- bounding box

---

# 4. Block Classification Strategy

Each extracted text block is classified into one of four categories.

- Document Title
- Heading
- Paragraph
- Table (stored as text)

Classification uses:

- font size
- heading numbering pattern
- document position

Examples:

```
CardioTrack CT-200 ...
```

↓

Title

```
2.1 General Specifications
```

↓

Heading

```
The device stores...
```

↓

Paragraph

---

# 5. Hierarchy Reconstruction

After classification, the document tree is reconstructed.

A stack-based algorithm is used.

Example

```
1
 ├──1.1
 ├──1.2
2
 ├──2.1
 │   └──2.1.1.1
 └──2.2
```

Each node stores

- section number
- title
- body
- page
- parent
- children
- content hash

---

# 6. Content Hashing

Every node stores a SHA-256 hash generated from

```
title + body
```

The hash is later used to determine whether a section has changed across document versions.

---

# 7. Database Design

SQLite was selected because the assignment is a lightweight backend prototype.

The database stores

## Documents

- id
- name
- version
- filename

## Nodes

- UUID
- section number
- title
- body
- hierarchy
- page
- parent
- content hash

## Selections

- selection name
- version
- node reference

## Test Cases

- generated JSON
- source version
- source section
- stale flag

---

# 8. Version Matching Strategy

Version comparison is based on **section numbers**.

Example

Version 1

```
2.1
```

↓

Version 2

```
2.1
```

The corresponding content hashes are compared.

Possible outcomes

- ADDED
- MODIFIED
- REMOVED
- UNCHANGED

Section numbers were selected because they remain stable across document revisions.

Although each node receives a UUID during ingestion, UUIDs are regenerated whenever a document is re-parsed and therefore cannot reliably represent the same logical section across versions.

---

# 9. Browse APIs

The backend exposes APIs for

- document versions
- hierarchy browsing
- node retrieval
- searching
- version comparison

Searching is implemented using SQL LIKE queries across

- headings
- body text

---

# 10. Named Selections

Users can create named selections containing multiple document sections.

Example

```
Safety Tests

4.1
4.2
4.3
```

Selections are version-pinned, ensuring they always reference the original document version used during creation.

---

# 11. LLM Test Generation

OpenRouter was used as the LLM provider.

Model

```
poolside/laguna-xs-2.1:free
```

The selected document sections are combined into a single prompt.

The prompt instructs the model to generate

- title
- execution steps
- expected result

The response is required to be valid JSON.

---

# 12. Structured Output Validation

LLMs occasionally return malformed responses.

The implementation attempts to parse the response using

```
json.loads()
```

If parsing fails, the API returns an error instead of storing invalid data.

This prevents corrupted test cases from entering the database.

---

# 13. Retrieval

Generated test cases can be retrieved

- by version
- by section
- by selection

Previously generated outputs remain available even after newer document versions are ingested.

---

# 14. Staleness Detection

Every generated test case remains associated with

- document version
- source section

Whenever Version 2 is ingested, the corresponding section hashes are compared.

If the content hash changes

```
stale = 1
```

Otherwise

```
stale = 0
```

This allows users to immediately identify outdated test cases.

---

# 15. Unit Testing

Pytest was used.

Tests cover

- hierarchy reconstruction
- parser behaviour
- duplicate headings
- parent-child relationships
- body attachment
- version comparison

---

# 16. OCR Decision

Although the assignment mentions OCR, the supplied CT-200 manuals are digitally generated PDFs with embedded text.

Applying OCR would introduce recognition errors while discarding useful formatting metadata.

Therefore, PyMuPDF was selected for direct text extraction.

If future documents are scanned PDFs, an OCR stage (e.g., Tesseract or PaddleOCR) can be inserted before parsing.

---

# 17. Why SQLite Instead of MongoDB?

The assignment suggests using MongoDB or a justified JSON store for generated outputs.

For this implementation, generated test cases are stored as JSON strings inside SQLite.

Advantages

- Simple deployment
- Single database
- ACID transactions
- No additional infrastructure

For larger deployments, MongoDB would provide better scalability for storing large volumes of generated JSON.

---

# 18. Limitations

Current limitations include

- OCR is not implemented.
- Tables are extracted as plain text.
- Figures and captions are not reconstructed separately.
- Version matching assumes section numbers remain stable.
- Semantic document matching is not implemented.

---

# 19. Future Improvements

Future work would include

- OCR support
- Table reconstruction
- Figure extraction
- Semantic version matching
- Embedding-based section comparison
- MongoDB integration
- Docker deployment
- CI/CD pipeline

---

# 20. Decision Log

## Q1. What is the most likely source of silent errors?

The version matching strategy is the most likely source of silent errors.

The implementation assumes that section numbers remain stable across document versions.

If sections are renumbered or reorganized without preserving numbering, the system may incorrectly classify them as removed and added instead of modified.

---

## Q2. Where did you choose simplicity over correctness?

I chose direct PDF extraction using PyMuPDF instead of implementing OCR because the supplied manuals contain embedded text.

I also used section numbers as stable identifiers instead of semantic matching.

These choices significantly simplified implementation while remaining appropriate for the supplied documents.

---

## Q3. Name one input that is not handled.

The parser does not reconstruct complex tables, multi-column layouts, or figure-caption relationships.

Such content is currently extracted as plain text.

A production-ready parser would require dedicated layout analysis and table extraction algorithms.

---

# Conclusion

The implemented system successfully supports end-to-end document ingestion, hierarchy reconstruction, version management, AI-assisted QA test generation, retrieval, and staleness detection.

The architecture emphasizes traceability and maintainability while remaining lightweight and modular. Although some simplifications were intentionally made for the scope of the assignment, the overall design can be extended to production-scale document processing systems.