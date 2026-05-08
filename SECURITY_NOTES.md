# Security Notes

This document outlines the security practices and assumptions for this trading bot project.

### 1. Testnet Environment Only
This application is strictly designed and configured to operate on the **Binance Futures Testnet**. It is strongly advised **not** to use real Binance mainnet credentials with this codebase, as it involves real financial risk.

### 2. No Hardcoded Credentials
API secrets and keys are **never** hardcoded into the source code. The project strictly relies on environment variables loaded via the `python-dotenv` package. 

### 3. Git Ignore Rules
The `.gitignore` file is configured to aggressively prevent credential leaks:
- The `.env` file is completely ignored. Only `.env.example` is tracked.
- The `logs/` directory ignores all `.log` files generated during runtime.

### 4. Log Sanitization
The built-in logger (`bot/logging_config.py`) is designed to partially redact the API key before writing to the log file or console. Additionally, HMAC signatures are replaced with `***` in the logged parameters. 

### 5. Submission Requirements
For the internship submission, sanitized logs must be provided in the `submission_logs/` folder. When copying runtime logs to these submission files, you must manually ensure that no sensitive data (such as accidentally leaked headers or unredacted keys) is included.
