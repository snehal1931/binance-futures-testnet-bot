class TradingBotError(Exception):
    """Base exception for the Trading Bot."""
    pass

class ConfigError(TradingBotError):
    """Raised when there is a configuration error (e.g., missing API keys)."""
    pass

class ValidationError(TradingBotError):
    """Raised when user input validation fails."""
    pass

class BinanceAPIError(TradingBotError):
    """Raised when Binance API returns an error response."""
    def __init__(self, message: str, status_code: int = None, error_code: int = None):
        super().__init__(message)
        self.status_code = status_code
        self.error_code = error_code

class BinanceRequestError(TradingBotError):
    """Raised when a request to Binance fails (e.g., network error)."""
    pass
