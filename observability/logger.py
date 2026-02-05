import json
import time
from datetime import datetime

LOG_FILE = "logs/runs.jsonl"

def log_event(event_type: str, data: dict):
    record = {
        "timestamp": datetime.utcnow().isoformat(),
        "event": event_type,
        "data": data
    }
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(record) + "\n")