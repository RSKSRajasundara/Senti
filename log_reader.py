from pathlib import Path
path = Path(__file__).with_name("auth.log")
with path.open(encoding="utf-8") as file:
    for line in file:
        print(line.strip())