import os
import hmac
import hashlib
import time
import requests
from dotenv import load_dotenv
from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger()

class BinanceClient:
    def __init__(self):
        self.api_key = os.getenv("API_KEY")
        self.api_secret = os.getenv("API_SECRET")
        self.base_url = os.getenv("BASE_URL", "https://testnet.binancefuture.com")
        
        if not self.api_key or not self.api_secret:
            raise ValueError("API_KEY and API_SECRET must be set in .env file")
        
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/json"
        })
        logger.info("Binance client initialized successfully")

    def _generate_signature(self, params: dict) -> str:
        query_string = "&".join([f"{k}={v}" for k, v in params.items()])
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()
        return signature

    def _get_timestamp(self) -> int:
        return int(time.time() * 1000)

    def place_order(self, params: dict) -> dict:
        endpoint = f"{self.base_url}/fapi/v1/order"
        
        params["timestamp"] = self._get_timestamp()
        params["signature"] = self._generate_signature(params)
        
        logger.info(f"Sending order request: {params}")
        
        try:
            response = self.session.post(endpoint, params=params)
            data = response.json()
            
            if response.status_code == 200:
                logger.info(f"Order response: {data}")
                return {"success": True, "data": data}
            else:
                logger.error(f"API error: {data}")
                return {"success": False, "error": data}
                
        except requests.exceptions.ConnectionError:
            logger.error("Network error: Could not connect to Binance API")
            return {"success": False, "error": "Network connection failed"}
        except requests.exceptions.Timeout:
            logger.error("Request timed out")
            return {"success": False, "error": "Request timed out"}
        except Exception as e:
            logger.error(f"Unexpected error: {str(e)}")
            return {"success": False, "error": str(e)}