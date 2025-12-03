import logging
from datetime import datetime
from rich import print

LOGFILE = "bot.log"

logging.basicConfig(
    filename=LOGFILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_info(msg: str):
    logging.info(msg)
    print(f"[green]{msg}[/green]")

def log_error(msg: str):
    logging.error(msg)
    print(f"[red]{msg}[/red]")

def validate_symbol(symbol: str, client) -> bool:
    try:
        info = client.futures_exchange_info()
        symbols = {s["symbol"] for s in info["symbols"]}
        return symbol in symbols
    except Exception as e:
        log_error(f"Symbol validation failed: {e}")
        return False

def validate_positive_number(value_str):
    try:
        val = float(value_str)
        return val > 0
    except Exception:
        return False
