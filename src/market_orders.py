import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.binance_client import client
from src.utils import validate_symbol, validate_positive_number, log_info, log_error

def place_market_order(symbol: str, side: str, quantity: float):
    side = side.upper()
    if side not in ("BUY", "SELL"):
        log_error("Side must be BUY or SELL")
        return

    if not validate_symbol(symbol, client):
        log_error(f"Invalid symbol: {symbol}")
        return

    try:
        res = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        log_info(f"MARKET ORDER placed: {res.get('orderId')} {side} {quantity} {symbol}")
    except Exception as e:
        log_error(f"Market order failed: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python src/market_orders.py SYMBOL BUY|SELL QUANTITY")
        sys.exit(1)

    symbol = sys.argv[1]
    side = sys.argv[2]
    qty_str = sys.argv[3]

    if not validate_positive_number(qty_str):
        log_error("Quantity must be a positive number")
        sys.exit(1)

    place_market_order(symbol, side, float(qty_str))
