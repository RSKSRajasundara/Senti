from datetime import datetime
from ipaddress import ip_address
from pathlib import Path

def parse_line(line):
    parts= line.split()
    if len(parts)!=5:
        return None
    date, time, status , ip, user = parts
    if status not in ("SUCCESS","FAILED"):
        return None
    try: 
        stamp=datetime.fromisoformat(date+" "+time)
        if stamp.tzinfo is not None:
            return None
        ip=str(ip_address(ip))
    except ValueError:
        return None
    return stamp,status,ip, user

if __name__=="__main__":
    path= Path(__file__) .with_name("auth.log")
    for line in path.read_text(encoding="utf-8").splitlines():
        print(parse_line(line))