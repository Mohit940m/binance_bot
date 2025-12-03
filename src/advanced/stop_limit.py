import sys
from src.binance_client import client
from src.utils import validate_symbol, validate_positive_number, log_info, log_error

def place_stop_limit(symbol: str, side: str, quantity: float, stop_price: float, limit_price: float):
    if side.upper() not in ("BUY", "SELL"):
        log_error("Side must be BUY or SELL")
        return
    if not validate_symbol(symbol, client):
        log_error("Invalid symbol")
        return
    if limit_price <= 0 or stop_price <= 0:
        log_error("Prices must be > 0")
        return

    try:
        # STOP type creates a stop order that triggers a limit order when stopPrice is reached
        res = client.futures_create_order(
            symbol=symbol,
            side=side.upper(),
            type="STOP",
            stopPrice=str(stop_price),
            price=str(limit_price),
            quantity=quantity,
            timeInForce="GTC"
        )
        log_info(f"STOP-LIMIT order placed: {res.get('orderId')} {side} {quantity} stop:{stop_price} limit:{limit_price}")
    except Exception as e:
        log_error(f"Stop-limit order failed: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 6:
        print("Usage: python src/advanced/stop_limit.py SYMBOL BUY|SELL QUANTITY STOP_PRICE LIMIT_PRICE")
        sys.exit(1)
    symbol, side = sys.argv[1], sys.argv[2]
    qty, sp, lp = float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
    place_stop_limit(symbol, side, qty, sp, lp)
