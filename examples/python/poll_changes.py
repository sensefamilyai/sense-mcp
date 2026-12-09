"""Keep a wall display fresh without spending the daily limit.

get_changes is free: it returns a version token per area (calendar,
reminders, chores, lists). Refetch an area only when its token moves, and
do a full reload every 15 minutes as a safety net.
"""
import datetime
import time

from sense import sense

POLL_SECONDS = 30
FULL_RELOAD_SECONDS = 15 * 60


def load_today():
    today = datetime.date.today().isoformat()
    events = sense("get_events", start_date=today, end_date=today)
    print(f"{len(events.get('events', []))} events today")


def main():
    last = None
    last_full = 0.0
    while True:
        changes = sense("get_changes")
        stale = time.time() - last_full > FULL_RELOAD_SECONDS
        if changes != last or stale:
            load_today()
            last, last_full = changes, time.time()
        time.sleep(POLL_SECONDS)


if __name__ == "__main__":
    main()
