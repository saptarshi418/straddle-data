import requests
import pandas as pd
import os
from datetime import datetime, timedelta, time as dt_time
import time
from requests.exceptions import ReadTimeout, ConnectionError
from requests.exceptions import ReadTimeout, ConnectionError, SSLError
session = requests.Session()
EXCEL_FILE = r"C:\Users\Saptarshi.Ghosh\Desktop\straddle\straddle_nifty.xlsx"

MAX_RETRIES = 5
RETRY_DELAY = 5  # seconds

# ==============================
# TEMP BUFFER (GLOBAL)
# ==============================
pending_rows = pd.DataFrame()

# ==============================
# GENERATE 5-MIN TIMES
# ==============================
market_times = []
current_time = dt_time(9, 15)
while current_time <= dt_time(15, 30):
    market_times.append(current_time)
    minutes = (current_time.minute + 5) % 60
    hours = current_time.hour + (current_time.minute + 5) // 60
    current_time = dt_time(hours, minutes)

# ==============================
# API FETCH WITH RETRY
# ==============================
def get_data_with_retry():
    URL = "https://straddle-chart.financedeft.com/NIFTY_2025-12-30.json"

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            resp = requests.get(URL, timeout=10)
            resp.raise_for_status()

            data = resp.json()
            df = pd.DataFrame(data["price_list"])

            df["time"] = (
                pd.to_datetime(df["time"], utc=True)
                .dt.tz_convert("Asia/Kolkata")
                .dt.tz_localize(None)
            )

            df = df.rename(columns={
                "key": "Index",
                "spot": "Spot",
                "price": "ATM_Straddle",
                "ce_price": "CE",
                "pe_price": "PE",
                "straddle_strike": "ATM_Strike",
                "time": "Time",
                "expiry": "Expiry",
                "date": "Trade_Date",
                "volume": "Volume"
            })

            df["Time"] = df["Time"].dt.strftime("%d-%m-%Y %H:%M:%S")
            df = df.sort_values("Time").reset_index(drop=True)

            latest = df.iloc[-1:][
                ["Index", "Time", "Expiry", "Spot", "ATM_Strike", "CE", "PE", "ATM_Straddle"]
            ]

            return latest

        except (ReadTimeout, ConnectionError, requests.exceptions.RequestException) as e:
            print(f"[Retry {attempt}/{MAX_RETRIES}] API error: {e}")
            time.sleep(RETRY_DELAY)

    print("❌ API failed after max retries, skipping this interval safely")
    return None

# ==============================
# APPEND WITH BUFFER HANDLING
# ==============================
def fetch_and_append():
    global pending_rows

    latest = get_data_with_retry()
    if latest is None:
        return

    # Add new data to pending buffer
    pending_rows = pd.concat([pending_rows, latest], ignore_index=True)

    try:
        if os.path.exists(EXCEL_FILE):
            old_df = pd.read_excel(EXCEL_FILE)
            pending_rows = pending_rows[old_df.columns]
            final_df = pd.concat([old_df, pending_rows], ignore_index=True)
        else:
            final_df = pending_rows.copy()

        final_df.to_excel(EXCEL_FILE, index=False)

        print(f"✅ Data written ({len(pending_rows)} rows) at {datetime.now().strftime('%H:%M:%S')}")

        # Clear buffer after successful write
        pending_rows = pd.DataFrame()

    except PermissionError:
        print("⚠️ Excel file is open — buffering data, will retry next cycle")

# ==============================
# SCHEDULER LOOP
# ==============================
for scheduled_time in market_times:
    now = datetime.now()
    target_datetime = datetime.combine(now.date(), scheduled_time)

    if target_datetime < now:
        continue

    sleep_seconds = (target_datetime - now).total_seconds()
    print(f"⏳ Waiting {int(sleep_seconds)} sec until {scheduled_time.strftime('%H:%M')}")
    time.sleep(sleep_seconds)

    fetch_and_append()
