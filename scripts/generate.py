#!/usr/bin/env python3
"""Genere piscine-blain.ics a partir des donnees YAML de data/.

Sortie : un fichier iCalendar (RFC 5545) contenant un VEVENT par creneau
d'ouverture du bassin sportif, sur l'horizon defini dans data/periodes.yml,
en excluant les jours feries et fermetures de data/exceptions.yml.

Usage :
    python scripts/generate.py            # ecrit piscine-blain.ics
    python scripts/generate.py --check    # verifie que le fichier est a jour (CI)
"""
from __future__ import annotations

import sys
from datetime import date, timedelta
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUTPUT = ROOT / "piscine-blain.ics"

# Horodatage de build. Volontairement fixe (et non "maintenant") pour que
# regenerer sans changer les donnees ne modifie pas le fichier -> diffs propres.
BUILD_STAMP = "20260715T000000Z"

CAL_NAME = "Piscine de Blain (bassin sportif)"
LOCATION = "Centre Aquatique Canal Foret, 10 bd de Bretagne, 44130 Blain"
PRODID = "-//calendrier-piscine-blain//Bassin sportif//FR"

WEEKDAYS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]

# VTIMEZONE Europe/Paris (regles CET/CEST, valables depuis 1996).
VTIMEZONE = [
    "BEGIN:VTIMEZONE",
    "TZID:Europe/Paris",
    "BEGIN:DAYLIGHT",
    "TZOFFSETFROM:+0100",
    "TZOFFSETTO:+0200",
    "TZNAME:CEST",
    "DTSTART:19700329T020000",
    "RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU",
    "END:DAYLIGHT",
    "BEGIN:STANDARD",
    "TZOFFSETFROM:+0200",
    "TZOFFSETTO:+0100",
    "TZNAME:CET",
    "DTSTART:19701025T030000",
    "RRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU",
    "END:STANDARD",
    "END:VTIMEZONE",
]


def load_yaml(name: str):
    with open(DATA / name, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def parse_date(s: str) -> date:
    y, m, d = (int(p) for p in s.split("-"))
    return date(y, m, d)


def daterange(start: date, end: date):
    cur = start
    while cur <= end:
        yield cur
        cur += timedelta(days=1)


def build_closed_days(exceptions: dict) -> set[date]:
    closed: set[date] = set()
    for s in exceptions.get("jours_feries", []) or []:
        closed.add(parse_date(s))
    for f in exceptions.get("fermetures", []) or []:
        for d in daterange(parse_date(f["du"]), parse_date(f["au"])):
            closed.add(d)
    return closed


def grille_for(day: date, periodes: list[dict]) -> str:
    for p in periodes:
        if parse_date(p["du"]) <= day <= parse_date(p["au"]):
            return p["grille"]
    return "scolaire"  # defaut hors plage


def esc(text: str) -> str:
    """Echappe un TEXT iCalendar (RFC 5545 3.3.11)."""
    return (
        text.replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\n", "\\n")
    )


def fold(line: str) -> str:
    """Plie une ligne a 75 octets (RFC 5545 3.1), en octets UTF-8."""
    raw = line.encode("utf-8")
    if len(raw) <= 75:
        return line
    out = bytearray()
    idx = 0
    limit = 75
    while len(raw) - idx > limit:
        # Ne pas couper au milieu d'un caractere multi-octets.
        cut = limit
        while cut > 0 and (raw[idx + cut] & 0xC0) == 0x80:
            cut -= 1
        out += raw[idx : idx + cut]
        out += b"\r\n "
        idx += cut
        limit = 74  # les lignes de continuation commencent par 1 espace
    out += raw[idx:]
    return out.decode("utf-8")


def make_event(day: date, start: str, end: str, grille: str) -> list[str]:
    ymd = day.strftime("%Y%m%d")
    sh, sm = start.split(":")
    eh, em = end.split(":")
    uid = f"{ymd}-{sh}{sm}-{grille}@piscine-blain-bassin-sportif"
    desc = (
        "Bassin sportif uniquement.\n"
        "L'heure de fin est l'evacuation des bassins (derniere minute nageable).\n"
        "Caisse fermee 30 min avant la fin.\n"
        f"Grille : {grille.replace('_', ' ')}.\n"
        "Source : pays-de-blain.com — pensez a verifier les fermetures exceptionnelles."
    )
    return [
        "BEGIN:VEVENT",
        f"UID:{uid}",
        f"DTSTAMP:{BUILD_STAMP}",
        f"DTSTART;TZID=Europe/Paris:{ymd}T{sh}{sm}00",
        f"DTEND;TZID=Europe/Paris:{ymd}T{eh}{em}00",
        f"SUMMARY:{esc('Piscine de Blain (bassin sportif)')}",
        f"DESCRIPTION:{esc(desc)}",
        f"LOCATION:{esc(LOCATION)}",
        "TRANSP:TRANSPARENT",
        "END:VEVENT",
    ]


def build_calendar() -> str:
    horaires = load_yaml("horaires.yml")["grilles"]
    conf = load_yaml("periodes.yml")
    exceptions = load_yaml("exceptions.yml")

    debut = parse_date(conf["horizon"]["debut"])
    fin = parse_date(conf["horizon"]["fin"])
    periodes = conf["periodes"]
    closed = build_closed_days(exceptions)

    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        f"PRODID:{PRODID}",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{CAL_NAME}",
        "X-WR-TIMEZONE:Europe/Paris",
        "REFRESH-INTERVAL;VALUE=DURATION:PT16H",
        "X-PUBLISHED-TTL:PT16H",
        *VTIMEZONE,
    ]

    count = 0
    for day in daterange(debut, fin):
        if day in closed:
            continue
        grille = grille_for(day, periodes)
        slots = horaires[grille][WEEKDAYS[day.weekday()]] or []
        for start, end in slots:
            lines += make_event(day, start, end, grille)
            count += 1

    lines.append("END:VCALENDAR")
    ics = "\r\n".join(fold(ln) for ln in lines) + "\r\n"
    return ics, count


def main() -> int:
    ics, count = build_calendar()
    # On manipule des octets pour preserver les fins de ligne CRLF (RFC 5545)
    # et eviter toute traduction newline qui fausserait --check.
    data = ics.encode("utf-8")
    check = "--check" in sys.argv
    if check:
        current = OUTPUT.read_bytes() if OUTPUT.exists() else b""
        if current != data:
            print("piscine-blain.ics n'est pas a jour. Lance : python scripts/generate.py")
            return 1
        print(f"OK — piscine-blain.ics a jour ({count} creneaux).")
        return 0
    OUTPUT.write_bytes(data)
    print(f"Ecrit {OUTPUT.name} — {count} creneaux.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
