import os
from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_SECRET")
USE_TESTNET = os.getenv("USE_TESTNET", "true").lower() in ("1", "true", "yes")

if not API_KEY or not API_SECRET:
    raise EnvironmentError("Set BINANCE_API_KEY and BINANCE_SECRET in .env")

client = Client(API_KEY, API_SECRET)

if USE_TESTNET:
    # python-binance uses a different base URL for testnet; set FUTURES testnet URL
    # Note: depending on python-binance version you may need to set this attribute
    client.API_URL = "https://testnet.binance.vision"  # futures endpoints work under this for many setups
    # For some python-binance versions you'd have to use: client.FUTURES_URL = "https://testnet.binance.vision"
