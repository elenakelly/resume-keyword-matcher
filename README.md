# Resume Keyword Matcher

Paste a job description and instantly see which of your CV keywords hit or miss.

## Why this exists
Hiring screens are often keyword-driven. This tiny tool helps you tailor quickly.

## What it shows
- 🔍 NLP tokenization and simple scoring
- 🧰 Clean CLI & packaging
- 🖥️ Rich terminal output

## Quick start
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python src/matcher.py --cv examples/cv_keywords.txt --jd examples/job_description.txt
