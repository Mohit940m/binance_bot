import time
from src.binance_client import client
from src.utils import validate_symbol, validate_positive_number, log_info, log_error

def place_oco(symbol: str, side: str, quantity: float, take_profit: float, stop_loss: float):
    side = side.upper()
    if side not in ("BUY", "SELL"):
        log_error("Side must be BUY or SELL")
        return
    if not validate_symbol(symbol, client):
        log_error("Invalid symbol")
        return

    try:
        # Place TAKE_PROFIT_MARKET (closePosition True) and STOP_MARKET (closePosition True)
        # For simplicity we assume we're placing closing orders (i.e., you already have a position)
        tp_side = "SELL" if side == "BUY" else "BUY"  # close side
        sl_side = tp_side

        tp = client.futures_create_order(
            symbol=symbol,
            side=tp_side,
            type="TAKE_PROFIT_MARKET",
            stopPrice=str(take_profit),
            closePosition=True
        )

        sl = client.futures_create_order(
            symbol=symbol,
            side=sl_side,
            type="STOP_MARKET",
            stopPrice=str(stop_loss),
            closePosition=True
        )

        log_info(f"OCO placed: TP id {tp.get('orderId')} SL id {sl.get('orderId')}")
        # Note: true OCO behavior (automatic cancellation by exchange) is limited; you may need to poll and cancel.
    except Exception as e:
        log_error(f"OCO failed: {e}")
