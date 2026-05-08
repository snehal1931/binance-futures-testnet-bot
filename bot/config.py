import os
from dotenv import load_dotenv
from .exceptions import ConfigError

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class to hold environment variables."""
    
    API_KEY = os.getenv("BINANCE_API_KEY")
    API_SECRET = os.getenv("BINANCE_API_SECRET")
    BASE_URL = os.getenv("BINANCE_BASE_URL", "https://testnet.binancefuture.com")

    @classmethod
    def validate(cls):
        """Validate that all required configuration variables are set."""
        if not cls.API_KEY:
            raise ConfigError("BINANCE_API_KEY is not set in environment variables or .env file.")
        if not cls.API_SECRET:
            raise ConfigError("BINANCE_API_SECRET is not set in environment variables or .env file.")
        
        # Ensure base URL is set
        if not cls.BASE_URL:
            cls.BASE_URL = "https://testnet.binancefuture.com"
