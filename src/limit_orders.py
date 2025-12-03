import sys
from src.binance_client import client
from src.utils import validate_symbol, validate_positive_number, log_info, log_error

def place_limit_order(symbol: str, side: str, quantity: float, price: float):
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
            type="LIMIT",
            timeInForce="GTC",
            quantity=quantity,
            price=str(price)
        )
        log_info(f"LIMIT ORDER placed: {res.get('orderId')} {side} {quantity}@{price} {symbol}")
    except Exception as e:
        log_error(f"Limit order failed: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 5:
        print("Usage: python src/limit_orders.py SYMBOL BUY|SELL QUANTITY PRICE")
        sys.exit(1)

    symbol = sys.argv[1]
    side = sys.argv[2]
    qty_str = sys.argv[3]
    price_str = sys.argv[4]

    if not validate_positive_number(qty_str) or not validate_positive_number(price_str):
        log_error("Quantity and price must be positive numbers")
        sys.exit(1)

    place_limit_order(symbol, side, float(qty_str), float(price_str))
