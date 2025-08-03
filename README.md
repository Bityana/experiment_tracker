# Experiment Tracker

Minimal Flask REST API to log simple experiment runs (params & metrics) into a local SQLite DB.

* Shows how to mount a persistent volume in Kubernetes (if desired).
* Simple GET `/experiments` endpoint to retrieve all runs.

## Quick local test

```bash
pip install -r requirements.txt
python -m tracker.main
```

Log a run:

```bash
curl -X POST http://localhost:5000/log -H "Content-Type: application/json" \
  -d '{"name":"run1","params":{"lr":0.001},"metrics":{"acc":0.9}}'
```
