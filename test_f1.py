import os
import os
import fastf1

os.makedirs("cache", exist_ok=True)
fastf1.Cache.enable_cache("cache")

session = fastf1.get_session(2025, "Abu Dhabi", "R")
session.load(telemetry=False, weather=False, messages=False)

print(session.event["EventName"])
print(session.results[["Position", "Abbreviation", "TeamName"]].head(5))

fastest = session.laps.pick_fastest()
print("Fastest lap:", fastest["Driver"], fastest["LapTime"])
