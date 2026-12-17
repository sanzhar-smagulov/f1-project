"""Step 2: plot the lap times of the top finishers."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

TOP_N = 3  # how many finishers to show
PROJECT_DIR = Path(__file__).parent
DATA_DIR = PROJECT_DIR / "data"

laps = pd.read_csv(DATA_DIR / "laps.csv")
drivers = pd.read_csv(DATA_DIR / "drivers.csv")
results = pd.read_csv(DATA_DIR / "session_result.csv")

# The first TOP_N drivers in the finishing order
top = results.dropna(subset=["position"]).sort_values("position").head(TOP_N)

# Remove laps without a time and laps that start in the pits
clean = laps.dropna(subset=["lap_duration"])
clean = clean[clean["is_pit_out_lap"] == False]

# Remove very slow laps (pit entry, safety car): more than 7 % above the typical lap
limit = clean["lap_duration"].median() * 1.07
clean = clean[clean["lap_duration"] <= limit]

plt.figure(figsize=(12, 6))
used_colours = set()

for number in top["driver_number"]:
    driver = drivers[drivers["driver_number"] == number].iloc[0]
    driver_laps = clean[clean["driver_number"] == number].sort_values("lap_number")
    # Leave a gap in the line where a lap was removed
    times = driver_laps.set_index("lap_number")["lap_duration"]
    times = times.reindex(range(1, int(laps["lap_number"].max()) + 1))

    colour = f"#{driver['team_colour']}"
    # Team mates share a colour, so the second one gets a dashed line
    style = "--" if colour in used_colours else "-"
    used_colours.add(colour)

    plt.plot(times.index, times.values, style, marker=".", color=colour,
             label=driver["name_acronym"])

plt.title(f"Abu Dhabi GP 2025: lap times of the top {TOP_N}")
plt.xlabel("Lap number")
plt.ylabel("Lap time (seconds)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

image_path = PROJECT_DIR / "lap_times.png"
plt.savefig(image_path, dpi=150)
print(f"Saved plot to {image_path}")
plt.show()
