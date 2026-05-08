import logging
import os
from logging.handlers import RotatingFileHandler

def setup_logging(verbose: bool = False):
    """
    Configures logging for the trading bot.
    Logs are written to both a file and the console.
    """
    # Create logs directory if it doesn't exist
    log_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'logs')
    os.makedirs(log_dir, exist_ok=True)
    
    log_file = os.path.join(log_dir, 'trading_bot.log')

    # Basic logger setup
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.DEBUG if verbose else logging.INFO)
    
    # Avoid adding handlers multiple times if setup_logging is called again
    if not logger.handlers:
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )

        # File Handler (rotating log file)
        file_handler = RotatingFileHandler(log_file, maxBytes=5*1024*1024, backupCount=3)
        file_handler.setLevel(logging.DEBUG) # Always log DEBUG to file
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

        # Console Handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.DEBUG if verbose else logging.WARNING)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

    return logger

def redact_api_key(api_key: str) -> str:
    """Partially redact an API key for logging purposes."""
    if not api_key:
        return "None"
    if len(api_key) <= 8:
        return "***"
    return f"{api_key[:4]}...{api_key[-4:]}"
