import requests

r = requests.get(
    "https://api.openf1.org/v1/sessions",
    params={"year": 2025, "session_name": "Race"},
)
sessions = r.json()
print(len(sessions))
print(sessions[-1])

