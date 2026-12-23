# F1 Project

A beginner Python project for analysing Formula 1 data with the free [OpenF1](https://openf1.org) API.

## First result: Abu Dhabi GP 2025 lap times

![Lap times of the top 3 finishers](lap_times.png)

The plot shows the lap times of the top 3 finishers (VER, PIA, NOR). Lower means faster.

- Sharp spikes are pit-stop in-laps. The gap after each spike is the removed out-lap.
- Lap times fall during the race because the cars burn fuel and get lighter.

## How it works

| Script | What it does |
| --- | --- |
| `download_laps.py` | Downloads the race laps, the drivers and the final result for session `9839` from OpenF1 and saves them as CSV files in a `data` folder. |
| `plot_laps.py` | Reads the CSV files, removes pit-out laps and very slow laps, and plots the lap times of the top finishers. Saves `lap_times.png`. |

## Run it

Requires Python with `pandas`, `matplotlib` and `requests`.

```
python download_laps.py
python plot_laps.py
```

Change `TOP_N` at the top of `plot_laps.py` to show more drivers.



## Second result: tyre wear at the Abu Dhabi GP 2025

![Tyre wear per lap](tyre_wear.png)

On average, a MEDIUM tyre lost about 0.10 s per lap and a HARD tyre about 0.07 s per lap (based on 23 MEDIUM and 21 HARD stints).

How it was measured (`tyre_degradation.py`):

1. Merge the laps with the tyre stints, so every lap has a compound and a tyre age.
2. Remove lap 1, in-laps, out-laps, laps without a time and very slow laps.
3. Remove the fuel effect. The car gets lighter every lap, so a small time (`FUEL_GAIN`, 0.07 s per lap) is added back to every lap.
4. For every stint with at least 8 laps, fit a straight line through lap time against tyre age. The slope is the wear in seconds per lap.

Limits:

- The fuel effect is an assumption. It shifts all wear values by the same amount, so the difference between compounds is more reliable than the absolute values.
- SOFT stints were too short (fewer than 8 laps) to measure.
- HARD stints are longer and happen later in the race, so the conditions are not identical.

### Conclusion

After removing the fuel effect, a MEDIUM tyre lost about 0.10 s per lap and a HARD tyre about 0.07 s per lap in this race. This is a simple estimate, because it only uses tyre age and fuel load. Real tyre wear also depends on the weather and track temperature, on the exact Pirelli compounds chosen for this Grand Prix, and on how each driver and car used them. A more complete model would need these factors as well.

The stint data also shows the strategy. With 47 stints for 20 drivers, it was mostly a one-stop race, so the main choices were when to stop and which compounds to use. Three drivers started on SOFT tyres, probably to gain an advantage in the opening laps. Whether teams also hoped for a safety car is a hypothesis that this data cannot show, but a safety car would change the best strategy, so it belongs in a full strategy analysis.

The fuel effect (0.07 s per lap) is an assumption, so the exact numbers are uncertain. The comparison between the compounds is more reliable than the absolute values, and the main goal of this project was to understand how the method works.



## Next steps

- Mark the pit stops on the plot
- Compare tyre stints and pit-stop strategy

## Data

Race data comes from [OpenF1](https://openf1.org). Historical data is free and needs no login.
