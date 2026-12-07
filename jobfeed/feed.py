"""Load, clean, and search job listings."""

import json
import re
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"
CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path=DATA_PATH):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def normalize_city(city):
    city = city.strip()
    return CITY_ALIASES.get(city.casefold(), city.title())


def min_years(experience):
    """Return the lowest stated experience requirement in years."""
    experience = experience.casefold()
    if "fresher" in experience or "intern" in experience:
        return 0
    return min(map(int, re.findall(r"\d+", experience)), default=None)


def is_fresher(job):
    years = min_years(job["experience"])
    return years is not None and years <= 1


def dedupe(jobs):
    """Keep the first record for each company, title, and canonical city."""
    seen = set()
    unique = []
    for job in jobs:
        key = (
            job["company"].strip().casefold(),
            job["title"].strip().casefold(),
            normalize_city(job["city"]).casefold(),
        )
        if key not in seen:
            seen.add(key)
            unique.append(job)
    return unique


def fresher_feed(jobs):
    return [dict(job, city=normalize_city(job["city"])) for job in dedupe(jobs)
            if is_fresher(job)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Return matching jobs in descending posting-date order."""
    city = normalize_city(city).casefold() if city else ""
    role = role_contains.strip().casefold() if role_contains else ""
    candidates = fresher_feed(jobs) if fresher_only else (
        dict(job, city=normalize_city(job["city"])) for job in dedupe(jobs)
    )
    matches = [
        job for job in candidates
        if (not city or job["city"].casefold() == city)
        and role in job["title"].casefold()
    ]
    return sorted(matches, key=lambda job: job.get("posted_on") or "", reverse=True)

