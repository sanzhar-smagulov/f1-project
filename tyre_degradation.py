'''Step 3: add the tyre compound to every lap.'''
import numpy as np
from pathlib import Path 
import pandas as pd 
import matplotlib.pyplot as plt
DATA_DIR = Path(__file__).parent / "data"
FUEL_GAIN = 0.07 # seconds per lap the car gets faster from burning fuel 
laps = pd.read_csv(DATA_DIR / "laps.csv")
stints = pd.read_csv(DATA_DIR/"stints.csv")
#keep only the columns we need ^^
laps = laps[["driver_number", "lap_number", "lap_duration", "is_pit_out_lap"]]
stints=stints[["driver_number","stint_number", "lap_start","lap_end","compound","tyre_age_at_start"]]
#Step A:pair every lap with every stint of the same driver
merged = laps.merge(stints, on="driver_number")
print("after merge:", len(merged))
#Step b: keep only the pair where the lap lies inside the stint
inside = (merged["lap_number"] >= merged["lap_start"]) & (merged["lap_number"] <= merged["lap_end"])
merged = merged[inside]
print("after filter:", len(merged))
# Step C: tyre age = laps since the tyres were fitted
merged["tyre_age"] = merged["tyre_age_at_start"] + (merged["lap_number"] - merged["lap_start"])
driver_1 = merged[merged["driver_number"] == 1].sort_values("lap_number")
print(driver_1[["lap_number", "compound", "tyre_age"]].head(30))
# Step D: remove laps that would distort the tyre trend
clean = merged.dropna(subset=["lap_duration"])
clean = clean[clean["is_pit_out_lap"] == False] 
clean = clean[clean["lap_number"] !=1]
clean = clean[clean["lap_number"] != clean["lap_end"]]
limit = clean["lap_duration"].median() *1.07
clean = clean[clean["lap_duration"] <= limit]
print("after cleaning:", len(clean))
#Step E: plot lap time against tyre age, one colour per compound
colours = {"SOFT": "red", "MEDIUM": "gold", "HARD": "grey"}
plt.figure(figsize=(10, 6))
for compound, group in clean.groupby("compound"):
    plt.scatter(group["tyre_age"], group["lap_duration"],
s=12, color=colours[compound], label=compound)
plt.title("Abu Dhabi GP 2025: lap time vs tyre age")
plt.xlabel("Tyre age (laps)")
plt.ylabel("Lap time (seconds)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(Path(__file__).parent / "tyre_age.png", dpi=150)
plt.show()
# Step G: remove the fuel effect
clean = clean.copy()
clean["fuel_corrected"] = clean["lap_duration"] + FUEL_GAIN * clean["lap_number"]
#Step F: one driver only, one line per stint
driver_1 = clean[clean["driver_number"] == 1]
plt.figure(figsize=(10,6))
for stint, group in driver_1.groupby("stint_number"):
    plt.plot(group["tyre_age"], group["fuel_corrected"], marker="o",
             label=f"stint {stint} ({group['compound'].iloc[0]})")
plt.title("VER: fuel-corrected lap time vs tyre age")
plt.xlabel("Tyre age (laps)")
plt.ylabel("Fuel-corrected lap time (seconds)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
#Step H: tyre wear of one stint = slope of the best straight line
stint_1 = clean[(clean["driver_number"] == 1 ) & (clean["stint_number"] == 1)]
slope, intercept = np.polyfit(stint_1["tyre_age"], stint_1["fuel_corrected"], 1)
print("VER stint 1 wear:", round(slope,3), "seconds per lap")
#Step I: wear of every stint
rows = []
for (driver, stint), group in clean.groupby(["driver_number", "stint_number"]):
    if len (group) < 8 : 
        continue
    slope, intercept = np.polyfit(group["tyre_age"], group["fuel_corrected"], 1)
    rows.append({"driver_number": driver, "stint_number":stint, "compound":group["compound"].iloc[0], "laps":len(group), "wear": slope})
wear = pd.DataFrame(rows)
print(wear.groupby("compound")["wear"].agg(["mean", "count"]))
#Step J: bar chart of the average wear per compound
average=wear.groupby("compound")["wear"].mean()
plt.figure(figsize=(6, 5))
plt.bar(average.index, average, average.values, color=[colours[c] for c in average.index])
plt.title("Abu Dhabi GP 2025: tyre wear per lap")
plt.ylabel("Time lost per lap (seconds)")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig(Path(__file__).parent/"tyre_wear.png", dpi=150)
plt.show()