# Final Submission Checklist

Before submitting this repository for your internship evaluation, please ensure you have completed the following steps:

- [ ] **Create Binance Futures Testnet Account**: Registered and logged into the testnet platform.
- [ ] **Generate API Credentials**: Created a new API key and secret specifically for the testnet.
- [ ] **Configure Environment**: Copied `.env.example` to `.env` and populated it with your testnet keys.
- [ ] **Install Dependencies**: Created a virtual environment and ran `pip install -r requirements.txt`.
- [ ] **Run Automated Tests**: Executed `pytest tests/` and verified all tests pass.
- [ ] **Dry-Run MARKET Order**: Successfully executed a market order with the `--dry-run` flag.
- [ ] **Dry-Run LIMIT Order**: Successfully executed a limit order with the `--dry-run` flag.
- [ ] **Execute Real MARKET Order**: Placed an actual market order on the testnet.
- [ ] **Execute Real LIMIT Order**: Placed an actual limit order on the testnet.
- [ ] **Verify Logs**: Checked that `logs/trading_bot.log` contains the runtime logs of your successful orders.
- [ ] **Sanitize Logs**: Copied relevant, successful order log lines into `submission_logs/market_order.log` and `submission_logs/limit_order.log`. **Ensured no real API keys, secrets, or signatures are in these files.**
- [ ] **Security Check**: Verified that `.env` is fully ignored and does **not** appear in `git status`.
- [ ] **Push to GitHub**: Committed all code and documentation (excluding `.env` and `logs/*.log`) and pushed to your remote repository.
- [ ] **Submit Application**: Submitted the GitHub repository link in the designated Google Form.
