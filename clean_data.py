"""Clean devices_raw.csv -> devices_clean.csv and build devices.db (SQLite).

Cleaning decisions are printed so they can be copied into report.md.
"""
import csv
import sqlite3

rows = []
with open("devices_raw.csv", newline="") as f:
    for r in csv.DictReader(f):
        # Decision 1: trim spaces from every field.
        r = {k: v.strip() for k, v in r.items()}
        # Decision 2: one capitalisation style (Title Case) for type and status.
        r["device_type"] = r["device_type"].title()
        r["status"] = r["status"].title()
        rows.append(r)

# Decision 3: a repeated ID is one physical device, so keep one row.
# Where one copy has a missing value, take it from the other copy.
merged = {}
for r in rows:
    did = r["device_id"]
    if did not in merged:
        merged[did] = r
    else:
        print(f"Duplicate ID {did}: merging rows")
        for k, v in r.items():
            if not merged[did][k] and v:
                merged[did][k] = v

# Decision 4: a missing status with no other source becomes "Unknown".
for r in merged.values():
    if not r["status"]:
        r["status"] = "Unknown"

clean = list(merged.values())
with open("devices_clean.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["device_id", "device_type", "status", "assigned_to"])
    w.writeheader()
    w.writerows(clean)

# Import into a new SQLite database.
import os
if os.path.exists("devices.db"):
    os.remove("devices.db")
con = sqlite3.connect("devices.db")
con.execute("""CREATE TABLE devices (
    device_id   TEXT PRIMARY KEY,
    device_type TEXT NOT NULL,
    status      TEXT NOT NULL,
    assigned_to TEXT NOT NULL)""")
con.executemany("INSERT INTO devices VALUES (:device_id,:device_type,:status,:assigned_to)", clean)
con.commit()
print(f"Wrote devices_clean.csv and devices.db with {len(clean)} rows")
con.close()
