#!/usr/bin/env python3
import json
from datetime import datetime
import matplotlib.pyplot as plt

RESULTS_FILE = "results.jsonl"

# 1. Read the file: every line is one record
records = []
with open(RESULTS_FILE) as file:
    for line in file:
        record = json.loads(line)
        record["time"] = datetime.fromisoformat(record["time"])    # text -> datetime
        records.append(record)

# 2. Compare every record with the one before it and calculate the speed
times = []
in_speeds = []      # bits per second
out_speeds = []     # bits per second

for index in range(1, len(records)):
    previous = records[index - 1]
    current = records[index]

    seconds = (current["time"] - previous["time"]).total_seconds()
    in_bytes = current["in_octets"] - previous["in_octets"]
    out_bytes = current["out_octets"] - previous["out_octets"]

    # Negative = the counters started again from 0 (for example after a reload)
    if in_bytes < 0 or out_bytes < 0:
        continue

    times.append(current["time"])
    in_speeds.append(in_bytes * 8 / seconds)
    out_speeds.append(out_bytes * 8 / seconds)

# 3. Draw the graph
fig, ax = plt.subplots()
ax.plot(times, in_speeds, label="In")
ax.plot(times, out_speeds, label="Out")
ax.set_title("r1 Gi0/0")
ax.set_xlabel("Time in UTC")
ax.set_ylabel("bits/sec")
ax.legend(loc="upper left")
ax.grid(True)
fig.autofmt_xdate()                # rotate the dates so they don't overlap

# 4. Save it as a picture
fig.savefig("r1_gi0-0.png")
