import json
import re
import subprocess
from datetime import datetime, timezone
from log_parser import parse_line
from detector import detect, save_alerts
def journal_event(raw):
    try:
        item = json.loads(raw)
        message = item.get("MESSAGE", "")
        if not isinstance(message, str):
            return None
        match = re.search(
            r"Failed password for (?:invalid user )?"
            r"(\S+) from (\S+) port \d+", message)
        if not match:
            return None
        stamp = datetime.fromtimestamp(
            int(item["__REALTIME_TIMESTAMP"]) / 1_000_000,
            tz=timezone.utc).replace(tzinfo=None)
        user, ip = match.groups()
        line = f"{stamp:%Y-%m-%d %H:%M:%S} FAILED {ip} {user}"
        return parse_line(line)
    except (ValueError, KeyError, TypeError, OverflowError):
        return None
if __name__ == "__main__": 
    events = []
    command = ["journalctl", "-u", "ssh.service", "-f",
               "-n", "0", "-o", "json", "--no-pager"]
    save_alerts([])
    with subprocess.Popen(command, stdout=subprocess.PIPE,
                          text=True) as process:
        try:
            print("Monitoring new SSH events. Ctrl+C stops.")
            for raw in process.stdout:
                event = journal_event(raw)
                if event is not None:
                    events.append(event)
                    alerts = detect(events)
                    save_alerts(alerts)
                    print(f"Failures: {len(events)}; alerts: {len(alerts)}")
        except KeyboardInterrupt:
            print("Monitoring stopped.")
        finally:
            process.terminate()