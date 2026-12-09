# CSV Data Cleaner & Flagger

A Python command-line tool (`cleaner.py`) that reads a messy CSV file, cleans formatting, removes blank and duplicate rows, validates numeric values against safe ranges, and exports both a cleaned CSV and a summary report.

## Features
- **Blank Row Removal:** Detects and removes empty or comma-only rows (`,,,`).
- **Text Normalization:** Trims extra whitespace, collapses double spaces between words, and standardizes casing (`Title Case`) on product names and categories.
- **Duplicate Removal:** Catches both exact duplicates and formatting-disguised duplicates (extra spaces / different casing).
- **Price Validation & Range Flagging:** Skips non-numeric prices (`N/A`, `error`) without crashing and flags out-of-range prices outside the safe range (`$1.00 – $1000.00`).
- **Missing File Protection:** Prints a clean error message and exits if the target CSV file does not exist.
- **Automatic Exports:** Saves cleaned rows to `cleaned.csv` and a summary breakdown to `report.txt`.
- **External Config (`config.json`):** Loads safe price ranges from `config.json` instead of hardcoding them in the script.

## Project Files
- `cleaner.py` — Main cleaning and validation script
- `sample_messy.csv` — Sample dataset (17 rows) with intentional blank rows, duplicates, bad casing/spacing, invalid prices, and out-of-range values
- `cleaned.csv` — Generated clean dataset (11 valid rows)
- `report.txt` — Generated summary report with counts and flagged rows
- `config.json` — Configuration file defining the allowed `Price_USD` range (`1.0` to `1000.0`)

## How to Run

Run on the default `sample_messy.csv`:
```bash
python cleaner.py
```

Or pass any custom CSV file:
```bash
python cleaner.py your_file.csv
```

## Example Output (`report.txt`)

```text
The number of Total Rows :17
The number of Blank Rows :2
The number of Duplicate Rows :2
The number of Invalid Price :2
The number of Valid Rows :11
Item 105: Price -15.0 is out of range
Item 109: Price 99999.99 is out of range
Item 112: Price 0.0 is out of range
```