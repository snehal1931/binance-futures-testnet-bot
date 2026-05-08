# Simplified Trading Bot for Binance Futures Testnet USDT-M

A professional, robust Python 3 CLI application for placing MARKET and LIMIT orders on the Binance Futures Testnet. Built as an internship submission, this project demonstrates direct REST API integration, HMAC SHA256 request signing, comprehensive error handling, and clean, modular code design.

**⚠️ SAFETY NOTE**: This project is configured strictly for **Binance Futures Testnet**. Do **NOT** use real Binance mainnet credentials. No real funds are involved.

## Features

- **Direct REST API Integration**: Uses standard `requests` instead of heavy wrapper libraries to explicitly demonstrate request signing and API interaction.
- **HMAC SHA256 Signing**: Securely authenticates requests to Binance's signed endpoints.
- **Support for Key Order Types**: Place BUY and SELL orders as either MARKET or LIMIT.
- **Robust Validation**: Ensures valid symbols, sides, order types, quantities, and prices before hitting the API.
- **Beautiful CLI Experience**: Uses `Typer` and `Rich` for a colorful, tabular, and intuitive terminal interface.
- **Comprehensive Logging**: Logs all requests, responses, and errors to `logs/trading_bot.log` while partially redacting sensitive API keys.
- **Dry Run Mode**: Validate inputs and preview payloads without executing the trade using the `--dry-run` flag.

## Architecture

The project is structured into modular components:

- **`cli.py`**: The thin entry point handling user input and terminal output formatting.
- **`bot/config.py`**: Environment variable management.
- **`bot/validators.py`**: Pure functions for input validation and normalization.
- **`bot/client.py`**: The core API client handling HTTP requests, timestamp synchronization, and HMAC signing.
- **`bot/orders.py`**: Business logic for constructing order payloads based on order types.
- **`bot/exceptions.py`**: Custom domain exceptions for clean error handling.
- **`bot/logging_config.py`**: Configuration for rotating file logs and console output.

## Project Structure

```
trading_bot/
│
├── bot/                     # Core business logic and API interaction
│   ├── __init__.py
│   ├── client.py            # API requests and HMAC signing
│   ├── config.py            # Environment configuration
│   ├── exceptions.py        # Custom exceptions
│   ├── logging_config.py    # Log setup
│   ├── orders.py            # Order payload construction
│   └── validators.py        # Input validation logic
│
├── tests/                   # Pytest test suite
│   ├── test_order_payloads.py
│   └── test_validators.py
│
├── logs/                    # Directory for runtime logs
│   └── trading_bot.log      # Created automatically on run
│
├── cli.py                   # Typer CLI application entry point
├── README.md                # Project documentation
├── requirements.txt         # Python dependencies
├── .env.example             # Template for environment variables
├── .gitignore               # Git ignore rules
└── sample_output.md         # Example console outputs
```

## Setup Instructions

### 1. Create Binance Futures Testnet API Credentials
1. Go to [Binance Futures Testnet](https://testnet.binancefuture.com/).
2. Log in or register with a Testnet account.
3. Scroll down to the "API Key" section at the bottom of the trading interface.
4. Generate a new API Key and Secret. Save these temporarily (they will only be shown once).

### 2. Install Dependencies
Ensure you have Python 3.8+ installed. It is recommended to use a virtual environment.

```bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### 3. Create `.env` File
Create a `.env` file in the root directory by copying the example file:

```bash
# On Windows:
copy .env.example .env
# On macOS/Linux:
cp .env.example .env
```

Open `.env` in a text editor and add your testnet keys:

```ini
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_api_secret_here
BINANCE_BASE_URL=https://testnet.binancefuture.com
```

## Usage

You can use the `--help` command to see all available options:
```bash
python cli.py place-order --help
```

### How to Run a MARKET Order
For a MARKET order, a price is not required. It executes immediately at the current market price.

```bash
python cli.py place-order --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

### How to Run a LIMIT Order
For a LIMIT order, you must provide the `--price` argument.

```bash
python cli.py place-order --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 95000
```

### Example Commands

**1. Dry Run a Limit Order**
Validates inputs and shows exactly what would be sent, without making the API call:
```bash
python cli.py place-order -s ETHUSDT --side BUY -t LIMIT -q 0.5 -p 2000 --dry-run
```

**2. Verbose Output**
Shows underlying API debug logs directly in the terminal:
```bash
python cli.py place-order -s BTCUSDT --side BUY -t MARKET -q 0.001 --verbose
```

## Expected Output
See the `sample_output.md` file for visual examples of successful command executions.

## Logging

All significant actions, API requests, and errors are logged to `logs/trading_bot.log`. 
- **Debug details** (URL endpoints, payload structure) are stored in the log file but hidden from the console unless `--verbose` is used.
- **Sensitive data** (Full API keys, HMAC signatures) are heavily redacted before logging to prevent credential leakage.
- The log file uses a rotating file handler to prevent it from growing indefinitely.

## Submission Logs

For the internship submission, sample logs must be provided to demonstrate successful trades.
- `logs/trading_bot.log` is the runtime log and is strictly ignored from git to prevent accidental credential leaks.
- `submission_logs/market_order.log` and `submission_logs/limit_order.log` are provided as sanitized log files intended for the internship evaluation.
- After running real testnet orders, copy only the safe, relevant log lines from `logs/trading_bot.log` into the `submission_logs/` files. Do not copy lines containing your full API key or signature.

## Testing

This project includes a test suite covering validators and payload construction. Run the tests using `pytest`:

```bash
pytest tests/
```

## Troubleshooting

1. **`ConfigError: BINANCE_API_KEY is not set...`**
   - Ensure your `.env` file is named exactly `.env` (not `.env.txt`) and is located in the same directory as `cli.py`.
   - Ensure you are running the script from the project root directory.

2. **`Binance API Error (Code: -2015): Invalid API-key, IP, or permissions for action.`**
   - Verify you are using Testnet keys, not Mainnet keys.
   - Verify `BINANCE_BASE_URL` in `.env` is `https://testnet.binancefuture.com`.

3. **`Binance API Error (Code: -1021): Timestamp for this request is outside of the recvWindow.`**
   - Your local system clock may be out of sync. The bot attempts to fetch the Binance server time to avoid this, but if your clock is drastically off, it may still fail. Resync your OS clock.

4. **`Binance API Error (Code: -1111): Precision is over the maximum defined for this asset.`**
   - The quantity or price you entered has too many decimal places for the given symbol. Try a simpler number (e.g., `0.001` instead of `0.00153`).

## Assumptions

- User has Python 3.8 or higher installed.
- User will provide a valid quantity format that Binance accepts (lot size rules are enforced by Binance's API, the bot simply forwards the valid decimal).
- TimeInForce for all LIMIT orders is defaulted to `GTC` (Good Till Canceled).
