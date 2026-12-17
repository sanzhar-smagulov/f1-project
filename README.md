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

## Next steps

- Mark the pit stops on the plot
- Compare tyre stints and pit-stop strategy

## Data

Race data comes from [OpenF1](https://openf1.org). Historical data is free and needs no login.
