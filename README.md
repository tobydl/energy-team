# Energy team report

The weekly energy report of the eight meters of the energy monitor, built by the whole class.

## Installation

```
python -m venv .venv
.venv\Scripts\activate              (macOS/Linux: source .venv/bin/activate)
python -m pip install -r requirements.txt
```

## Use

```
python report.py
```

## How we work

1. Pick an open issue and assign it to yourself.
2. `git switch main`, `git pull`, then `git switch -c <issue-number>-<short-name>`.
3. Commit small steps with a clear message; push your branch.
4. Open a pull request with `Closes #<issue-number>` in the description, and ask a colleague for a review.
5. Nobody pushes to `main` directly: `main` is protected.

The team is in [TEAM.md](TEAM.md).
