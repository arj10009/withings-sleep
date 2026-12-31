"""Find when someone started trying to sleep, from a bed sensor's minute-by-minute data.

    python3 sleep_start.py example_night.csv

The CSV has one row per minute: minute, movement (0 to 255, blank if out of bed), asleep (0 or 1).
"""
import csv
import sys

STILL = 2          # a movement score this low or lower counts as still
WINDOW = 10        # minutes in the sliding window
ENOUGH = 6         # still minutes a window needs
SOLID_SLEEP = 10   # minutes of unbroken sleep, so a two-minute doze doesn't count


def first_solid_sleep(asleep):
    """Index of the first minute of the first unbroken block of sleep, or None."""
    run = 0
    for i, a in enumerate(asleep):
        run = run + 1 if a else 0
        if run == SOLID_SLEEP:
            return i - SOLID_SLEEP + 1
    return None


def sleep_start(movement, asleep):
    """Index of the minute the person started trying to sleep, or None.

    Slide a 10-minute window back from the first solid sleep. Keep going while most of
    the window is still. The last window that passes is where the trying started.
    """
    start = first_solid_sleep(asleep)
    if start is None:
        return None
    i = start
    while i >= 0 and movement[i] is not None:   # stop if out of bed
        window = movement[i:i + WINDOW]
        if sum(m is not None and m <= STILL for m in window) < ENOUGH:
            break
        start = i
        i -= 1
    return start


def load(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    movement = [int(r["movement"]) if r["movement"] else None for r in rows]
    return [r["minute"] for r in rows], movement, [r["asleep"] == "1" for r in rows]


if __name__ == "__main__":
    minutes, movement, asleep = load(sys.argv[1])
    s, z = sleep_start(movement, asleep), first_solid_sleep(asleep)
    if s is None:
        sys.exit("No solid sleep found.")
    print("Started trying to sleep:", minutes[s])
    print("Tracker says asleep:    ", minutes[z])
