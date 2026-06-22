import requests
from backend.tests.login_wrapper import setup
import random
import time
from datetime import datetime, timedelta

LOW_STOCK_THRESHOLD = 500
BASE_URL = "http://localhost:6700"

THROTTLE_BATCH_SIZE = 10
THROTTLE_SECONDS = 0.2


# ============================================================
# HELPERS
# ============================================================

def ts(dt: datetime):
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def payload_base(qty, created_at):
    return {
        "inventory_id": "SKU001",
        "quantity": qty,
        "created_at": created_at,
    }


# ============================================================
# API CALLS
# ============================================================

def stock_in(headers, payload):
    payload["quantity_received"] = payload.pop("quantity")

    requests.post(
        f"{BASE_URL}/inventory/stockin/create",
        json=payload,
        headers=headers,
        timeout=30,
    )


def stock_pull(headers, payload):
    payload["quantity_pulled"] = payload.pop("quantity")

    requests.post(
        f"{BASE_URL}/inventory/stockpull/create",
        json=payload,
        headers=headers,
        timeout=30,
    )


def stock_out(headers, payload):
    payload["quantity_out"] = payload.pop("quantity")

    requests.post(
        f"{BASE_URL}/inventory/stockout/create",
        json=payload,
        headers=headers,
        timeout=30,
    )


# ============================================================
# DATE GENERATOR
# ============================================================

def generate_dates():
    now = datetime.now()

    dates = []

    # ----------------------------------
    # Last 7 days
    # ----------------------------------

    for i in range(7, 0, -1):
        dt = now - timedelta(days=i)

        dates.append(
            dt.replace(
                hour=12,
                minute=0,
                second=0,
                microsecond=0,
            )
        )

    # ----------------------------------
    # Previous 3 weeks
    # ----------------------------------

    for week in range(2, 5):
        dt = now - timedelta(weeks=week)

        dates.append(
            dt.replace(
                hour=12,
                minute=0,
                second=0,
                microsecond=0,
            )
        )

    # ----------------------------------
    # Previous month(s)
    # ----------------------------------

    current_month = now.month
    current_year = now.year

    month = current_month - 2
    year = current_year

    while month <= 0:
        month += 12
        year -= 1

    dates.append(
        datetime(
            year,
            month,
            1,
            12,
            0,
            0,
        )
    )

    return sorted(set(dates))


# ============================================================
# SIMULATOR
# ============================================================

def generate_inventory_data(headers):

    available_stock = 0
    pulled_stock = 0

    cycle_counter = 0

    for current_date in generate_dates():

        daily_in = 0
        daily_pull = 0
        daily_out = 0

        # ----------------------------------
        # STOCK IN
        # ----------------------------------

        if available_stock < LOW_STOCK_THRESHOLD:
            qty = random.randint(1000, 2000)

        else:
            qty = random.randint(50, 200)

        available_stock += qty
        daily_in += qty

        # ----------------------------------
        # STOCK PULL
        # ----------------------------------

        if available_stock > 0:

            pull_qty = int(
                available_stock *
                random.uniform(0.10, 0.25)
            )

            pull_qty = min(
                pull_qty,
                available_stock
            )

            available_stock -= pull_qty
            pulled_stock += pull_qty

            daily_pull += pull_qty

        # ----------------------------------
        # STOCK OUT
        # ----------------------------------

        if pulled_stock > 0:

            out_qty = int(
                pulled_stock *
                random.uniform(0.25, 0.85)
            )

            out_qty = min(
                out_qty,
                pulled_stock
            )

            pulled_stock -= out_qty

            daily_out += out_qty

        created_at = ts(current_date)

        if daily_in > 0:
            stock_in(
                headers,
                payload_base(
                    daily_in,
                    created_at
                )
            )

        if daily_pull > 0:
            stock_pull(
                headers,
                payload_base(
                    daily_pull,
                    created_at
                )
            )

        if daily_out > 0:
            stock_out(
                headers,
                payload_base(
                    daily_out,
                    created_at
                )
            )

        cycle_counter += 1

        if cycle_counter % THROTTLE_BATCH_SIZE == 0:
            time.sleep(THROTTLE_SECONDS)

        print(
            f"{current_date.date()} | "
            f"in={daily_in} "
            f"pull={daily_pull} "
            f"out={daily_out} | "
            f"avail={available_stock} "
            f"pulled={pulled_stock}"
        )


# ============================================================
# ENTRYPOINT
# ============================================================

if __name__ == "__main__":
    with setup() as headers:
        generate_inventory_data(headers)