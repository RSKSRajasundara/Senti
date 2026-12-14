from collections import defaultdict, deque
from datetime import timedelta
from pathlib import Path
import json
from log_parser import parse_line
from response import respond

BASE=Path(__file__).parent
WINDOW= timedelta(minutes=5)
THRESHOLD=5

def detect(events):
    recent = defaultdict(deque)
    alerts=[]
    for stamp, status ,ip, user in sorted (events):
        if status!= "FAILED":
            continue
        queue= recent[ip]
        while queue and stamp -queue[0]> WINDOW:
            queue.popleft()
        queue.append(stamp)
        if len(queue)==THRESHOLD:
            alerts.append({
                "timestamp":stamp.isoformat(sep=' '),
                "ip":ip,
                "failed_attempts":len(queue),
                'threat':"Possible brute force'",
                'severity':'high (demo rule)',
                'response':respond(ip)
            })
    return alerts

def save_alerts(alerts):
    temp = BASE / "alerts.tmp"
    temp.write_text(json.dumps(alerts, indent=4),
                    encoding="utf-8")
    temp.replace(BASE / "alerts.json")

if __name__ == "__main__":
    lines = (BASE / "auth.log").read_text(
        encoding="utf-8").splitlines()
    events = [parse_line(line) for line in lines]
    alerts = detect([e for e in events if e is not None])
    save_alerts(alerts)
    print(f"Analysis complete: {len(alerts)} alert(s)")
