"""Shoot Planner: find the best days this week to film at a location."""
import argparse
import csv
import sys

import requests

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def find_place(name):
    """Turn a place name into coordinates."""
    response = requests.get(GEO_URL, params={"name": name, "count": 1}, timeout=10)
    response.raise_for_status()
    results = response.json().get("results")
    if not results:
        raise ValueError(f"Place not found: {name}")
    return results[0]


def get_forecast(latitude, longitude):
    """Fetch a 7-day forecast."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": "precipitation_probability_max,cloud_cover_mean,sunrise,sunset",
        "timezone": "auto",
    }
    response = requests.get(WEATHER_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()["daily"]


def score_day(rain, clouds):
    """Score from 0 to 100. Rain hurts a lot; some clouds look cinematic."""
    score = 100 - rain * 0.7 - abs(clouds - 35) * 0.4
    return max(0, round(score))


def rank_days(daily):
    """Build a list of days, best first."""
    days = []
    for i, date in enumerate(daily["time"]):
        rain = daily["precipitation_probability_max"][i]
        clouds = daily["cloud_cover_mean"][i]
        if rain is None or clouds is None:
            continue
        days.append({
            "date": date,
            "score": score_day(rain, clouds),
            "rain_%": rain,
            "cloud_%": clouds,
            "sunrise": daily["sunrise"][i][-5:],
            "sunset": daily["sunset"][i][-5:],
        })
    return sorted(days, key=lambda day: day["score"], reverse=True)


def save_csv(days, filename):
    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=days[0].keys())
        writer.writeheader()
        writer.writerows(days)


def main():
    parser = argparse.ArgumentParser(description="Find the best days to film.")
    parser.add_argument("place", help='for example "Pokhara"')
    parser.add_argument("--save", metavar="FILE", help="save results to a CSV file")
    args = parser.parse_args()

    try:
        place = find_place(args.place)
        days = rank_days(get_forecast(place["latitude"], place["longitude"]))
    except ValueError as error:
        sys.exit(str(error))
    except requests.RequestException:
        sys.exit("Could not reach the weather service. Check your internet.")

    if not days:
        sys.exit("No forecast available.")

    print(f"\nBest days to shoot in {place['name']}, {place.get('country', '')}\n")
    print(f"{'Date':<12}{'Score':<7}{'Rain':<6}{'Cloud':<7}{'Sunrise':<9}Sunset")
    for d in days:
        print(f"{d['date']:<12}{d['score']:<7}{str(d['rain_%']) + '%':<6}"
              f"{str(d['cloud_%']) + '%':<7}{d['sunrise']:<9}{d['sunset']}")

    if args.save:
        save_csv(days, args.save)
        print(f"\nSaved to {args.save}")


if __name__ == "__main__":
    main()
