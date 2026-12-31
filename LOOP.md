# The brief loop

Status: version 0.1, 2026-12-31.

## What it does
Once each weekday a fresh session takes the next queued process from `QUEUE.md`, writes one brief from `templates/BRIEF.md`, and opens it for the owner's review. It writes one brief per run and stops.

## Rules
- One brief per run. Never more.
- Each brief stands alone. It describes its process in its own stages and terms. It names another business process only in section 2, and only a direct parent or child listed in `CATALOG.md`. It never describes a process as a version of another one.
- Take the first process in `QUEUE.md` that has no file in `briefs/` and no open "Brief:" pull request. Do not reorder the queue.
- A brief pull request adds one file in `briefs/` and changes nothing else, so briefs never conflict with each other.
- Use glossary terms as defined. Propose new ones in section 10. Do not use them elsewhere first.
- Generic briefs carry no company data: no names, addresses, suppliers, customers, prices or rules from any company.
- A brief is a draft. Nothing is approved by the loop. Charters are made later by interview, only for processes the owner picks.
- If three or more "Brief:" pull requests are open, write nothing and say so. The loop must not outrun the reviewer.
- When the queue is empty, report that and stop.

## The prompt each run receives
Read `CATALOG.md`, `QUEUE.md`, `templates/BRIEF.md` and `briefs/07-sales-order-entry.md` as the worked example. Count open pull requests whose title starts with "Brief:". If three or more, stop and report. Otherwise take the first process in `QUEUE.md` with no file in `briefs/` and no open "Brief:" pull request, write `briefs/<catalog number>-<name>.md` from the template, commit that one file on a new branch and open a draft pull request titled "Brief: <process>". Follow every rule in `LOOP.md`. Do not write code. Do not touch any other repository.

## How the owner reviews
Read the pull request. Merge it to accept the brief as a reviewed draft, or comment with corrections. Merged means reviewed, not chartered.
