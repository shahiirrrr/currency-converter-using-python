"""
Currency Converter App (Single-File, Beginner-Friendly)

- Language: Python 3
- Uses free ExchangeRate-API endpoint: https://api.exchangerate-api.com/
- Core conversion logic is encapsulated in convert_currency()
- Includes example input/output flow
- README-style usage instructions at the end of this file
"""

import json
from typing import Tuple
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError


def convert_currency(amount: float, source_currency: str, target_currency: str) -> Tuple[bool, str]:
    """
    Convert an amount from a source currency to a target currency using live rates.

    Parameters:
        amount (float): The numeric amount to convert. Should be a non-negative number.
        source_currency (str): The 3-letter currency code to convert FROM (e.g., "USD").
        target_currency (str): The 3-letter currency code to convert TO (e.g., "INR").

    Returns:
        Tuple[bool, str]:
            - success (bool): True if conversion succeeded, False if there was an error.
            - message (str): On success, a message like "100 USD = 8350.23 INR".
                             On error, a human-friendly error message explaining what went wrong.

    Notes:
        - This function fetches live rates from https://api.exchangerate-api.com/v4/latest/{source_currency}.
        - If an invalid currency code is used, the API will not return the expected "rates" and we report a clear error.
        - Network issues and unexpected API responses are handled with friendly error messages.
    """
    # --------- Input validation and normalization ----------
    # Ensure the currency codes are strings and trim whitespace
    if not isinstance(source_currency, str) or not isinstance(target_currency, str):
        return False, "Currency codes must be text (e.g., 'USD', 'INR')."

    source_currency = source_currency.strip().upper()
    target_currency = target_currency.strip().upper()

    # Basic sanity checks for currency code shape
    if len(source_currency) != 3 or not source_currency.isalpha():
        return False, f"Invalid source currency code: '{source_currency}'. Use a 3-letter code like 'USD'."
    if len(target_currency) != 3 or not target_currency.isalpha():
        return False, f"Invalid target currency code: '{target_currency}'. Use a 3-letter code like 'INR'."

    # Validate the amount is a number and non-negative
    try:
        amount_value = float(amount)
    except (TypeError, ValueError):
        return False, f"Amount must be a number. Received: '{amount}'."

    if amount_value < 0:
        return False, "Amount must be non-negative."

    # --------- Build the request to the free API ----------
    # Endpoint pattern provided by ExchangeRate-API (no API key required for this endpoint)
    # Example: https://api.exchangerate-api.com/v4/latest/USD
    api_url = f"https://api.exchangerate-api.com/v4/latest/{source_currency}"

    # Create a simple GET request with a User-Agent to avoid potential 403s
    request = Request(api_url, headers={"User-Agent": "currency-converter-app/1.0"})

    # --------- Make the request and handle network/API errors ----------
    try:
        with urlopen(request, timeout=10) as response:
            # Expect HTTP 200 OK
            if response.status != 200:
                return False, f"Failed to fetch rates (HTTP {response.status}). Please try again later."

            # Read and parse JSON body
            data = json.loads(response.read().decode("utf-8"))

    except HTTPError as e:
        # HTTP-level errors (e.g., 404 for invalid base currency)
        if e.code == 404:
            return False, f"Invalid source currency code: '{source_currency}'."
        return False, f"Failed to fetch rates (HTTP {e.code}). Please try again later."
    except URLError:
        # Network connectivity or DNS issues
        return False, "Network error while fetching rates. Check your internet connection and try again."
    except TimeoutError:
        # Explicit timeout handling (rarely raised separately, but added for clarity)
        return False, "Request timed out while fetching rates. Please try again."

    # --------- Validate API response structure ----------
    # We expect a dict with a "rates" mapping of currency codes to rates
    if not isinstance(data, dict) or "rates" not in data or not isinstance(data["rates"], dict):
        return False, "Unexpected API response format. Please try again later."

    rates = data["rates"]

    # Check if target currency is supported/valid
    if target_currency not in rates:
        return False, f"Invalid target currency code: '{target_currency}'."

    # --------- Perform the conversion ----------
    rate = rates[target_currency]
    try:
        converted_amount = amount_value * float(rate)
    except (TypeError, ValueError):
        return False, "Failed to calculate conversion due to unexpected rate format."

    # --------- Build the user-friendly success message ----------
    # Format to 2 decimal places for readability
    result_message = f"{amount_value:.2f} {source_currency} = {converted_amount:.2f} {target_currency}"
    return True, result_message


# ---------------------- Example input/output usage ----------------------
if __name__ == "__main__":
    print("=== Currency Converter (Live Rates) ===")
    try:
        # Ask the user to input the amount and currencies
        raw_amount = input("Enter amount (e.g., 100): ").strip()
        source = input("Enter source currency code (e.g., USD): ").strip()
        target = input("Enter target currency code (e.g., INR): ").strip()

        # Convert raw_amount to float with a simple validation
        try:
            amount_num = float(raw_amount)
        except ValueError:
            print(f"Amount must be a number. Received: '{raw_amount}'.")
            raise SystemExit(1)

        # Call the conversion function
        ok, message = convert_currency(amount_num, source, target)

        # Print either the result or the error message
        print(message)

    except KeyboardInterrupt:
        # Graceful exit on Ctrl+C
        print("\nOperation cancelled by user.")


# ------------------------------- README --------------------------------
"""
README — Currency Converter App (Single-File)

Requirements:
- Python 3.x
- Internet connection (to fetch live rates from https://api.exchangerate-api.com/)

What this file does:
- Prompts you for an amount, a source currency (e.g., USD), and a target currency (e.g., INR)
- Fetches live exchange rates and performs the conversion
- Prints the result in the format: "100 USD = 8350.23 INR"
- Handles invalid currency codes and common network errors with friendly messages

How to run:
1) Save this file as: currency_converter.py
2) Open a terminal (Command Prompt/PowerShell on Windows, Terminal on macOS/Linux)
3) Navigate to the folder containing the file
4) Run:
   python currency_converter.py

Example:
- Input:
    Enter amount (e.g., 100): 100
    Enter source currency code (e.g., USD): USD
    Enter target currency code (e.g., INR): INR
- Output (example):
    100.00 USD = 8350.23 INR

Use as a function in other code:
- Import the function and use it programmatically:
    from currency_converter import convert_currency
    success, msg = convert_currency(100, "USD", "INR")
    print(msg)

Notes:
- The free endpoint used is: https://api.exchangerate-api.com/v4/latest/{BASE}
- If the source currency is invalid, the API may return HTTP 404 or a response without "rates".
- This app formats values to two decimal places for readability.
"""


