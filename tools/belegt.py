"""Liest den geheimen iCal-Link (Umgebungsvariable CAL_ICS_URL) und schreibt nur die
belegten Tage nach belegt.json. Keine Namen, keine Uhrzeiten, keine Details."""
import json, os, re, sys, urllib.request
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Europe/Berlin")
if not os.environ.get("CAL_ICS_URL"):
    print("Kein CAL_ICS_URL-Secret gesetzt, nichts zu tun.")
    sys.exit(0)
raw = urllib.request.urlopen(os.environ["CAL_ICS_URL"], timeout=30).read().decode("utf-8", "replace")
raw = re.sub(r"\r?\n[ \t]", "", raw)  # gefaltete Zeilen zusammenfügen

def parse(line):
    val = line.split(":", 1)[1].strip()
    if "VALUE=DATE" in line.split(":", 1)[0] or len(val) == 8:
        return date(int(val[:4]), int(val[4:6]), int(val[6:8])), True
    dt = datetime.strptime(val[:15], "%Y%m%dT%H%M%S")
    if val.endswith("Z"):
        dt = dt.replace(tzinfo=timezone.utc)
    else:
        m = re.search(r"TZID=([^;:]+)", line)
        dt = dt.replace(tzinfo=ZoneInfo(m.group(1)) if m else TZ)
    return dt.astimezone(TZ).date(), False

today = datetime.now(TZ).date()
busy = set()
for ev in raw.split("BEGIN:VEVENT")[1:]:
    ev = ev.split("END:VEVENT")[0]
    if re.search(r"^STATUS:CANCELLED", ev, re.M) or re.search(r"^TRANSP:TRANSPARENT", ev, re.M):
        continue
    s = re.search(r"^DTSTART[^\n]*", ev, re.M)
    if not s:
        continue
    start, allday = parse(s.group(0))
    e = re.search(r"^DTEND[^\n]*", ev, re.M)
    end, _ = parse(e.group(0)) if e else (start + timedelta(days=1) if allday else start, None)
    if allday:
        end -= timedelta(days=1)  # Enddatum ist bei ganztägigen Terminen exklusiv
    d = start
    while d <= end:
        if today <= d <= today + timedelta(days=400):
            busy.add(d.isoformat())
        d += timedelta(days=1)

with open("belegt.json", "w") as f:
    json.dump(sorted(busy), f)
print(len(busy), "belegte Tage")
