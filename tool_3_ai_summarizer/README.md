# AI Report Summarizer

A Python command-line tool (`summarizer.py`) that reads a text report, article, or meeting notes, sends it to OpenAI (`gpt-4o-mini`) with Pydantic Structured Outputs, prints clean JSON with token usage, and saves the result to `summary_output.json`.

## Features
- **Structured JSON Output (Pydantic):** Enforces a strict schema (`summary`, `key_points`, `numbers_mentioned`, `recommended_actions`) using `client.chat.completions.parse()`.
- **Secure Key Handling:** Loads `OPENAI_API_KEY` from a local `.env` file (ignored by Git via `.gitignore`).
- **Cost Control:** Caps input length at `8,000` characters (`MAX_CHARS`), blocks empty files before calling the API, and prints total tokens used on every run.
- **Error Handling:** Handles missing files (`FileNotFoundError`) and API/network errors cleanly without raw tracebacks.
- **CLI Support:** Run on the default `sample_report.txt` or pass any `.txt` file via command line.

## Project Files
- `summarizer.py` — Main summarizer script
- `sample_report.txt` — Sample Q4 operations & sales meeting notes
- `summary_output.json` — Generated structured JSON summary
- `.env.example` — Template showing the required `OPENAI_API_KEY` variable

## Setup
1. Install dependencies:
   ```bash
   pip install openai python-dotenv pydantic