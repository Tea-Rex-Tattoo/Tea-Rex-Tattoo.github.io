"""Liest den geheimen iCal-Link (Umgebungsvariable CAL_ICS_URL) und schreibt nur die
belegten Zeiten (nur Datum + Uhrzeit von/bis) nach belegt.json. Keine Namen, keine Uhrzeiten, keine Details."""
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
    """Gibt (datetime in Berlin-Zeit oder date, ganztägig?) zurück."""
    val = line.split(":", 1)[1].strip()
    if "VALUE=DATE" in line.split(":", 1)[0] or len(val) == 8:
        return date(int(val[:4]), int(val[4:6]), int(val[6:8])), True
    dt = datetime.strptime(val[:15], "%Y%m%dT%H%M%S")
    if val.endswith("Z"):
        dt = dt.replace(tzinfo=timezone.utc)
    else:
        m = re.search(r"TZID=([^;:]+)", line)
        dt = dt.replace(tzinfo=ZoneInfo(m.group(1)) if m else TZ)
    return dt.astimezone(TZ), False

today = datetime.now(TZ).date()
horizon = today + timedelta(days=400)
busy = {}  # "YYYY-MM-DD" -> "ganz" oder Liste von ["HH:MM", "HH:MM"]

def mark(d, span):
    if not (today <= d <= horizon):
        return
    k = d.isoformat()
    if busy.get(k) == "ganz":
        return
    if span == "ganz":
        busy[k] = "ganz"
    else:
        busy.setdefault(k, []).append(span)

for ev in raw.split("BEGIN:VEVENT")[1:]:
    ev = ev.split("END:VEVENT")[0]
    if re.search(r"^STATUS:CANCELLED", ev, re.M) or re.search(r"^TRANSP:TRANSPARENT", ev, re.M):
        continue
    s = re.search(r"^DTSTART[^\n]*", ev, re.M)
    if not s:
        continue
    start, allday = parse(s.group(0))
    e = re.search(r"^DTEND[^\n]*", ev, re.M)
    if allday:
        end = parse(e.group(0))[0] - timedelta(days=1) if e else start  # Ende ist exklusiv
        d = start
        while d <= end:
            mark(d, "ganz")
            d += timedelta(days=1)
        continue
    end = parse(e.group(0))[0] if e else start + timedelta(hours=1)
    d = start.date()
    while d <= end.date():
        a = start.strftime("%H:%M") if d == start.date() else "00:00"
        b = end.strftime("%H:%M") if d == end.date() else "24:00"
        if a < b:
            mark(d, [a, b])
        d += timedelta(days=1)

for k, v in busy.items():
    if v != "ganz":
        v.sort()

with open("belegt.json", "w") as f:
    json.dump(dict(sorted(busy.items())), f, separators=(",", ":"))
print(len(busy), "Tage mit Terminen")
