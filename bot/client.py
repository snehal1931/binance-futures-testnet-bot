import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from typing import Dict, Any

from .config import Config
from .exceptions import BinanceAPIError, BinanceRequestError
from .logging_config import setup_logging, redact_api_key

class BinanceFuturesClient:
    """Client for interacting with the Binance Futures Testnet REST API."""

    def __init__(self, verbose: bool = False):
        self.api_key = Config.API_KEY
        self.api_secret = Config.API_SECRET
        self.base_url = Config.BASE_URL
        self.logger = setup_logging(verbose=verbose)
        self.timeout = 10  # Seconds

    def _get_signature(self, query_string: str) -> str:
        """Generate HMAC SHA256 signature for signed endpoints."""
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def get_server_time(self) -> int:
        """Fetch the current server time from Binance."""
        endpoint = "/fapi/v1/time"
        url = f"{self.base_url}{endpoint}"
        
        self.logger.debug(f"GET {url}")
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            return data['serverTime']
        except requests.exceptions.RequestException as e:
            self.logger.error(f"Failed to fetch server time: {e}")
            raise BinanceRequestError(f"Network error while fetching server time: {e}")
        except ValueError as e:
            self.logger.error(f"Failed to parse server time response: {e}")
            raise BinanceRequestError(f"Unexpected JSON response from server time endpoint: {e}")

    def signed_request(self, method: str, endpoint: str, params: Dict[str, Any] = None) -> Dict[str, Any]:
        """Make a signed request to the Binance API."""
        if params is None:
            params = {}

        # Add timestamp and recvWindow
        try:
            server_time = self.get_server_time()
        except BinanceRequestError:
            # Fallback to local time if server time fails
            self.logger.warning("Could not get server time. Falling back to local time.")
            server_time = int(time.time() * 1000)
            
        params['timestamp'] = server_time
        params['recvWindow'] = 5000

        # Create query string and signature
        query_string = urlencode(params)
        signature = self._get_signature(query_string)
        
        # Add signature to params for the request URL/body
        params['signature'] = signature

        url = f"{self.base_url}{endpoint}"
        headers = {
            'X-MBX-APIKEY': self.api_key
        }

        # Safe logging (without full API key or signature)
        safe_params = params.copy()
        safe_params['signature'] = '***'
        
        self.logger.debug(f"{method} {url} with params: {safe_params}")
        self.logger.debug(f"Using API Key: {redact_api_key(self.api_key)}")

        try:
            if method.upper() == 'GET':
                response = requests.get(url, headers=headers, params=params, timeout=self.timeout)
            elif method.upper() == 'POST':
                # Binance accepts params in URL for POST requests too, but standard requests puts them in body if passing 'data'
                # Actually, Binance documentation typically expects parameters in query string even for POST, 
                # but 'params' kwarg in requests puts it in URL query string.
                response = requests.post(url, headers=headers, params=params, timeout=self.timeout)
            elif method.upper() == 'DELETE':
                response = requests.delete(url, headers=headers, params=params, timeout=self.timeout)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")

            # Try to parse JSON response
            try:
                data = response.json()
            except ValueError:
                self.logger.error(f"Non-JSON response received: {response.text}")
                raise BinanceRequestError("Unexpected non-JSON response from API.")

            # Check for API-level errors
            if response.status_code != 200:
                self.logger.error(f"Binance API Error {response.status_code}: {data}")
                raise BinanceAPIError(
                    message=data.get('msg', 'Unknown API error'),
                    status_code=response.status_code,
                    error_code=data.get('code')
                )

            return data

        except requests.exceptions.Timeout:
            self.logger.error("Request to Binance API timed out.")
            raise BinanceRequestError("Request timed out.")
        except requests.exceptions.ConnectionError:
            self.logger.error("Connection error to Binance API.")
            raise BinanceRequestError("Failed to connect to the server.")
        except requests.exceptions.RequestException as e:
            self.logger.error(f"Request error: {e}")
            raise BinanceRequestError(f"Network error: {e}")

    def place_order(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Place an order via the POST /fapi/v1/order endpoint."""
        return self.signed_request('POST', '/fapi/v1/order', params)
