# Notes
- Experience ranges used the last number and dropped eligible fresher listings.
- City aliases and duplicate keys depended on capitalization.
- Parse the lowest experience value and compare canonical city, company, and title keys.
- Deduplication keeps the first record and drops subsequent copies of the same listing.
- Added case-insensitive search and a newest-first JSON endpoint.
- Added a mobile-first static feed with city and role filters.
- Run locally with `python -m jobfeed.server` from the project folder.

