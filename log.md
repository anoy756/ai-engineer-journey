# AI Engineering Learning Log

## 2026-12-01 — Shipped Tool 1 (CLI Unit Converter)
- **Built:** Finished and pushed `tool_1_unit_converter` (`converter.py` + `README.md`) with Pressure, Flow Rate, Energy, and Temperature conversions, input validation, a `quit` loop, and the `--list` flag.
- **What tripped me up:** Putting `return` above `print()`, calling `conversion()` outside `try:`, using `==` instead of `in` for dictionary checks, and checking `"quit"` before `float()`.
- **Next:** APIs & JSON (`requests` quickstart + calling 1 free public API), then CS50P Lecture 6 (File I/O) for Tool 2.