# Currency Converter App (Python 3)

A simple, beginner-friendly command-line app that converts amounts between currencies using live exchange rates from `https://api.exchangerate-api.com/`.

## Features
- Live rates fetched from a free API
- Validate currency codes (3-letter ISO, e.g., USD, EUR, INR)
- Clear success and error messages
- Single-file implementation with well-commented code
- Reusable `convert_currency(amount, source_currency, target_currency)` function

## Requirements
- Python 3.7+
- Internet connection

## Project Structure
```
.
├─ currency_converter.py   # Main script with convert_currency() and CLI usage
└─ README.md               # This guide
```

## Installation
1. Download or clone this repository to your machine.
2. Ensure Python 3 is installed:
   - Windows (PowerShell): `python --version` or `py --version`
   - macOS/Linux: `python3 --version`

## Usage
From the project directory, run:

- Windows (PowerShell or CMD):
  ```bash
  python currency_converter.py
  ```

- macOS/Linux:
  ```bash
  python3 currency_converter.py
  ```

Follow the prompts:
- Enter amount (e.g., `100`)
- Enter source currency (e.g., `USD`)
- Enter target currency (e.g., `INR`)

Example output:
```
100.00 USD = 8350.23 INR
```

## Programmatic Use
You can import the function in your own scripts:

```python
from currency_converter import convert_currency

success, message = convert_currency(100, "USD", "INR")
print(message)
```

## Error Handling
- Invalid source currency → user-friendly message
- Invalid target currency → user-friendly message
- Network/API errors → helpful guidance to retry/check connection

## Notes
- API endpoint used: `https://api.exchangerate-api.com/v4/latest/{BASE}`
- Results are formatted to 2 decimal places for readability.

## License
MIT


