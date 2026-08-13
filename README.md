# PII Redaction Tool

## Overview

This project detects Personally Identifiable Information (PII) from a DOCX document and creates a redacted version by replacing detected PII with realistic fake alternatives.

## Supported PII

- Full names
- Email addresses
- Phone numbers
- Company names
- Physical addresses
- Social Security Numbers
- Credit card numbers
- Dates of birth
- IP addresses

## Approach

A hybrid approach was used.

Regex-based detection is used for structured PII such as email addresses, phone numbers, SSNs, credit card numbers, dates of birth and IP addresses.

Named Entity Recognition using spaCy is used for less structured entities such as person names and company names.

Faker is used to generate fake replacement values. A mapping dictionary ensures that the same original PII is always replaced with the same fake value throughout the document.

## Tradeoffs

Regex provides high precision for structured PII but can miss values with unexpected formats.

NER helps detect names and organizations but can produce false positives and false negatives, especially for domain-specific financial documents.

Address detection is heuristic-based because addresses do not follow one universal format.

## Running the Project

Install dependencies:

pip install -r requirements.txt

Download the spaCy model:

python -m spacy download en_core_web_sm

Run:

python main.py