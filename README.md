# Process catalog

One list of the business processes in a manufacturer where a person keys, re-keys, checks or chases information by hand, each named with its standard industry term, and a one-page brief for each.

Everything here is generic. It holds no company data: no names, suppliers, customers, prices or business rules.

| File | What it is |
|---|---|
| `CATALOG.md` | The 57 business processes, grouped by end-to-end process. |
| `QUEUE.md` | The order briefs are written in, and the status of each. |
| `templates/BRIEF.md` | The blank process brief. |
| `briefs/` | One brief per process. `07-sales-order-entry.md` is the worked example. |
| `LOOP.md` | How the weekday brief loop runs and how briefs are reviewed. |

## Status

Draft. A brief describes a process before any charter or code. Nothing here is a commitment to build.

## How to check it is working

Each weekday a new draft pull request titled "Brief: <process>" appears, and the matching row in `QUEUE.md` reads "Brief drafted". If three briefs are waiting for review, the loop writes nothing that day and says so.
