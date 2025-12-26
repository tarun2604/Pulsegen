
# Pulse – Page Module Extraction Agent

## Purpose
Extracts modules and submodules from a SINGLE documentation page
based strictly on page structure.

## Input
- One documentation page URL

## Output
Structured JSON:
- Each top-level section = module
- Child sections = submodules
- Short descriptions extracted from page text

## Run
pip install -r requirements.txt
streamlit run app.py

## Example
If a page has 4 major sections and each has 3 sub-sections,
the output will contain exactly that structure.
