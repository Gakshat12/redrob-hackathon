# Intelligent Candidate Discovery

AI-powered talent intelligence platform built for the Redrob AI Candidate Discovery Challenge.

## Problem

Traditional ATS systems rely heavily on keyword matching, which often misses strong candidates and promotes skill-stuffed profiles.

This project ranks candidates using:

* JD Intent Understanding
* Evidence Alignment
* Behavioral Signals
* Hireability Scoring
* Explainable Ranking

instead of simple keyword overlap.

---

## Architecture

Job Description

↓

JD Parser

↓

Intent Extraction

↓

Candidate Feature Engine

* Credibility Score
* Experience Fit
* Behavioral Signals
* Evidence Alignment

↓

Intent Matching

↓

Final Ranking

↓

Top 100 Candidates

---

## Key Features

### JD Understanding

Extracts recruiter intent from the job description.

Example:

* Retrieval
* Ranking
* Recommendation Systems
* Evaluation Frameworks
* Production ML

### Evidence Alignment

Validates experience through career history rather than skill keywords alone.

### Behavioral Intelligence

Uses Redrob signals such as:

* Recruiter Response Rate
* Interview Completion Rate
* Offer Acceptance Rate
* Open To Work Status

### Explainability

Every recommendation includes a human-readable explanation.

---

## Tech Stack

* Python
* Pandas
* Streamlit
* python-docx

---

## Running the Application

Install dependencies:

```bash
pip install -r requirements.txt
```

Run:

```bash
streamlit run streamlit_app.py
```

---

## Output

The system generates:

```text
rank
candidate_id
title
experience
country
score
reason
```

for the top ranked candidates.

