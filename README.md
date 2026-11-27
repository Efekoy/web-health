# Website Health Monitor

A Python script that checks five websites and records the timestamp, HTTP status,
response time and any errors in `results_with_errors.csv`.

## Run locally on macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python monitor.py
```

The script waits five minutes after each round while it is running.
Press Ctrl+C to stop it.

## Run the tests

```bash
python test_monitor.py
```

## Run a single check

```bash
python monitor.py --once
```

This checks all five websites, saves the results to CSV, and exits.