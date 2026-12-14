# Reading link statistics

Request `GET /links/{code}/stats` with the link owner's bearer token.
The [API walkthrough](api.md) shows how to generate a test click.

| Field | What it counts |
| --- | --- |
| `total_clicks` | All recorded redirects for this link, including repeat visits |
| `last_7_days` | Clicks since the current UTC time minus seven days, grouped by database date |
| `browsers`, `devices`, `referrers` | Up to six most frequent groups in each category over the link's lifetime |

## Why the numbers can differ

The rolling window can cover parts of eight calendar dates. For example,
a query at noon UTC on December 14 starts at noon UTC on December 7.
Dates with no clicks have no row. Fill those gaps with zeros when plotting
a continuous series and label the partial days.

Each breakdown is capped independently. If seven different browsers each
record one click, the browser list shows six entries even though the total
is seven. Use `total_clicks` for the lifetime count.

## What counts as a click

A successful GET to the short code records a click before sending the 307
redirect. The destination does not need to load. Fetching the QR image alone
does not count. Missing codes (404) and expired links (410) return before
the service records a click.
