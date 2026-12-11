# AI Engineering Learning Log

## 2026-12-01 — Shipped Tool 1 (CLI Unit Converter)
- **Built:** Finished and pushed `tool_1_unit_converter` (`converter.py` + `README.md`) with Pressure, Flow Rate, Energy, and Temperature conversions, input validation, a `quit` loop, and the `--list` flag.
- **What tripped me up:** Putting `return` above `print()`, calling `conversion()` outside `try:`, using `==` instead of `in` for dictionary checks, and checking `"quit"` before `float()`.
- **Next:** APIs & JSON (`requests` quickstart + calling 1 free public API), then CS50P Lecture 6 (File I/O) for Tool 2.

## 2026-12-09 — Shipped Tool 2 (CSV Data Cleaner & Flagger)
- **Built:** Finished and pushed `tool_2_data_cleaner` (`cleaner.py`, `config.json`, `sample_messy.csv`, `cleaned.csv`, `report.txt`, and `README.md`) with blank/duplicate row removal, text normalization, `try/except` price validation, `config.json` range flagging, CLI filename argument (`sys.argv`), and `FileNotFoundError` handling.
- **What tripped me up:** Comparing a `float` to a tuple from `SAFE_RANGES.values()`, using `break` instead of `continue` in `except ValueError:`, indexing a string inside the `report.txt` loop (`IteIteIte`), placing `try:` inside `with open(...)`, and an empty `config.json` causing `JSONDecodeError`.
- **Next:** FastAPI basics (wrapping a tool into a local endpoint) and starting Tool 3 (AI Report Summarizer).

## 2026-12-11 — Shipped Tool 3 (AI Report Summarizer)
- **Built:** Finished and pushed `tool_3_ai_summarizer` (`summarizer.py`, `sample_report.txt`, `summary_output.json`, `.env.example`, and `README.md`) using the OpenAI Python SDK (`gpt-4o-mini`), `python-dotenv`, Pydantic Structured Outputs (`ReportSummary`), input length capping (`MAX_CHARS = 8000`), empty/missing-file guards, API error handling, and token usage tracking.
- **What tripped me up:** Understanding `.parsed` vs `.content`, avoiding quote clashes inside f-strings (`f'...'` with `"""`), passing `{text}` instead of `{filename}` into the prompt, and making sure `.env` stayed ignored by Git.
- **Next:** FastAPI basics (wrapping a tool into a local endpoint) and starting Project 1 (Document Q&A with RAG from scratch).