# load_data.py
# Extracts bit-perfect historical Parquet datasets from MetaTrader 5
# Created: 14/06/2026 by Fuyugi-LS
# as part of Project 'MT5 Copier'.
# License: Public Domain

import MetaTrader5 as mt5
import pandas as pd
import os
import dotenv
import numpy as np
from pathlib import Path
from datetime import datetime

# Global credentials
login, password, server, terminal = None, None, None, None


def init_env() -> bool:
    global login, password, server, terminal
    creds_path = dotenv.find_dotenv()
    if not creds_path:
        print("Failed to retrieve .env file.")
        return False
    dotenv.load_dotenv(creds_path, override=True)
    login = os.environ.get("login")
    password = os.environ.get("password")
    server = os.environ.get("server")
    terminal = os.environ.get("terminal")
    if not all([login, password, server, terminal]):
        print("Missing variables in .env.")
        return False
    if not login.isdigit():
        print("Login must be numeric.")
        return False
    login = int(login)
    if not Path(terminal).exists():
        print(f"Terminal path not found: {terminal}")
        return False
    return True


def fetch_data():
    if not init_env():
        return
    if not mt5.initialize(path=terminal, login=login, password=password, server=server):
        print(f"initialize() failed: {mt5.last_error()}")
        return
    if not mt5.login(login, password=password, server=server):
        print(f"login() failed: {mt5.last_error()}")
        mt5.shutdown()
        return
    start_date = datetime(2011, 1, 1)
    end_date = datetime(2026, 6, 1)
    timeframes = {
        "M15": mt5.TIMEFRAME_M15,
        "H1": mt5.TIMEFRAME_H1,
        "D1": mt5.TIMEFRAME_D1,
    }
    for tf_name, tf_code in timeframes.items():
        print(f"Processing {tf_name}...")
        all_rates = []
        curr = start_date
        while curr < end_date:
            next_year = datetime(curr.year + 1, 1, 1)
            stop = min(next_year, end_date)

            rates = mt5.copy_rates_range("GOLD", tf_code, curr, stop)
            if rates is not None and len(rates) > 0:
                all_rates.append(pd.DataFrame(rates))
            curr = next_year
        if all_rates:
            full_df = pd.concat(all_rates, ignore_index=True)
            full_df["time"] = pd.to_datetime(full_df["time"], unit="s")
            date_str = datetime.now().strftime("%Y_%m_%d")
            filename = f"XAUUSD_{tf_name}_15Y_{date_str}.parquet"
            full_df.to_parquet(filename, engine="pyarrow", index=False)
            check_df = pd.read_parquet(filename, engine="pyarrow")
            pd.testing.assert_frame_equal(full_df, check_df)
            print(f"Saved and Verified: {filename}")
    mt5.shutdown()


if __name__ == "__main__":
    fetch_data()
