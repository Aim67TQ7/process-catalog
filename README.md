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
| `scripts/check_briefs.py` | Checks each brief against the rules. Runs on every pull request. |

## Status

Draft. A brief describes a process before any charter or code. Nothing here is a commitment to build.

## How to check it is working

Each weekday a new draft pull request titled "Brief: <process>" appears, and the matching row in `QUEUE.md` reads "Brief drafted". If three briefs are waiting for review, the loop writes nothing that day and says so.

## The brief check

Every pull request runs `scripts/check_briefs.py` on all briefs. It fails when a brief:

- names another process outside section 2, or names one in section 2 that `CATALOG.md` does not list as its direct parent or child
- is missing a template section, or leaves one unfilled
- contains an em or en dash
- has a file name that does not start with its catalog number

Each failure gives the file, the line and the term. To run it yourself (Python 3.9 or later, nothing to install):

```
python3 scripts/check_briefs.py
python3 -m unittest discover -s tests
```

Record types such as "purchase order" or "AP invoice" are allowed anywhere. Some process names are also records or everyday words, such as "receiving" or "warranty claims". Outside section 2 those count only when written as a process, for example "the receiving process" or "Receiving (#23)". A reviewer still has to catch a process that is described without being named.

If a catalog row is renamed, update the lists at the top of the script. A test fails when they fall out of step.
