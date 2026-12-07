# Job Feed Starter

A Python job-feed exercise based on 325 fictional posts in data/jobs.json.

## Run locally

From this folder, run:

    python -m jobfeed.server

Open http://127.0.0.1:8000 for the frontend or
http://127.0.0.1:8000/jobs?city=Pune&q=analyst for the newest-first JSON feed.
The server uses only the Python standard library.

## Run the tests

    python -m pip install pytest
    python -m pytest -q

See ISSUE.md for the original exercise and NOTES.md for the changes.
