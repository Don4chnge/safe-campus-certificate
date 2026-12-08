"""Give each student protest event an approximate map location (town level).

Coordinates are the centre of the town or campus area named in the event's
`campus` field, rounded to two decimals. They place each event on the
national map in notebook 02. They are not exact street addresses.

Run from the repo root:
    python scripts/build_event_locations.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
EVENTS = ROOT / "data" / "processed" / "student_protest_events_all.csv"
OUT = ROOT / "data" / "reference" / "event_locations.csv"

# Town or campus area -> (latitude, longitude)
TOWNS = {
    "Cape Town": (-33.93, 18.43), "Rondebosch (UCT)": (-33.96, 18.46), "Bellville": (-33.93, 18.63),
    "George": (-33.96, 22.46), "Seshego": (-23.85, 29.38), "Durban": (-29.86, 31.02),
    "Pietermaritzburg": (-29.60, 30.38), "Acornhoek": (-24.59, 31.09), "Mbombela": (-25.47, 30.97),
    "Germiston": (-26.22, 28.17), "Ermelo": (-26.53, 29.98), "Bethlehem": (-28.23, 28.31),
    "Pretoria": (-25.75, 28.19), "Gqeberha": (-34.00, 25.67), "Mahikeng": (-25.85, 25.64),
    "Kimberley": (-28.74, 24.77), "Makhanda": (-33.31, 26.52), "Alice": (-32.79, 26.83),
    "Johannesburg": (-26.19, 28.02), "Bloemfontein": (-29.11, 26.19), "Qwaqwa": (-28.53, 28.82),
    "Mthatha": (-31.59, 28.78), "Esikhaleni": (-28.87, 31.90), "Eshowe": (-28.89, 31.47),
}


def town_for(row):
    """Pick the town for one event from its institution and campus text."""
    inst, campus = row["institution"], str(row["campus"])
    if inst == "University of Cape Town":
        return "Rondebosch (UCT)"
    if inst == "University of the Western Cape":
        return "Bellville"
    if inst == "Cape Peninsula University of Technology":
        return "Cape Town"
    if inst == "University of KwaZulu-Natal":
        return "Durban"       # Howard College listed first, or campus not reported
    if inst == "Tshwane University of Technology":
        return "Pretoria"     # campus not reported: main campus town
    rules = [("George", "George"), ("Seshego", "Seshego"), ("Acornhoek", "Acornhoek"), ("Mbombela", "Mbombela"),
             ("Germiston", "Germiston"), ("Ermelo", "Ermelo"), ("Bethlehem", "Bethlehem"), ("Pretoria", "Pretoria"),
             ("Pietermaritzburg", "Pietermaritzburg"), ("Mafikeng", "Mahikeng"), ("Kimberley", "Kimberley"),
             ("Makhanda", "Makhanda"), ("Alice", "Alice"), ("Auckland Park", "Johannesburg"),
             ("Braamfontein", "Johannesburg"), ("Qwaqwa (all", "Qwaqwa"), ("Bloemfontein", "Bloemfontein"),
             ("Mthatha", "Mthatha"), ("Esikhaleni", "Esikhaleni"), ("eShowe", "Eshowe"), ("North Campus", "Gqeberha")]
    for key, town in rules:
        if key in campus:
            return town
    if row["province"] == "KwaZulu-Natal":
        return "Durban"   # DUT, Thekwini, Durban CBD colleges, UKZN Howard College
    raise ValueError(f"No town for {inst} / {campus}")


ev = pd.read_csv(EVENTS)
ev["town"] = ev.apply(town_for, axis=1)
ev["lat"] = ev["town"].map(lambda t: TOWNS[t][0])
ev["lon"] = ev["town"].map(lambda t: TOWNS[t][1])
ev["precision"] = "town"
OUT.parent.mkdir(exist_ok=True)
ev[["event_id", "institution", "campus", "town", "lat", "lon", "precision"]].to_csv(OUT, index=False)
print(f"Saved {len(ev)} locations to {OUT}")
print(ev["town"].value_counts().to_string())
