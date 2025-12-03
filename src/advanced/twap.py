import time
from src.binance_client import client
from src.utils import validate_symbol, validate_positive_number, log_info, log_error

def twap_market(symbol: str, side: str, total_quantity: float, chunks: int, delay: float):
    if not validate_symbol(symbol, client):
        log_error("Invalid symbol")
        return
    if chunks <= 0:
        log_error("Chunks must be > 0")
        return

    qty_per = total_quantity / chunks
    for i in range(chunks):
        try:
            res = client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type="MARKET",
                quantity=qty_per
            )
            log_info(f"TWAP chunk {i+1}/{chunks} executed: {res.get('orderId')}")
        except Exception as e:
            log_error(f"TWAP chunk {i+1} failed: {e}")
        if i < chunks - 1:
            time.sleep(delay)
