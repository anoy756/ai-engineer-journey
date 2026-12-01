# CLI Unit Converter

A Python command-line tool that converts units across Pressure, Flow Rate, Energy, and Temperature with built-in input validation.

## Supported Units
- **Pressure:** `pa`, `kpa`, `bar`, `psi`, `atm`
- **Flow Rate:** `l/s`, `m3/s`, `l/min`, `gpm`
- **Energy:** `j`, `kj`, `cal`, `kcal`, `kwh`, `btu`
- **Temperature:** `c`, `f`, `k`

## How to Run
```bash
python converter.py
python converter.py --list
```

## Example Usage
```text
Enter value (or 'quit'): 5
From unit: bar
To unit: psi
5.0 bar = 72.52 psi

Enter value (or 'quit'): 100
From unit: c
To unit: f
100.0 c = 212.00 f

Enter value (or 'quit'): quit
```