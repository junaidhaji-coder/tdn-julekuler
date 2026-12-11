#!/usr/bin/env python3
"""Henter deltakerne fra Apps Script-API-et, lagrer en kopi i data/participants.json
(reserve for nettsiden) og skriver tickerne (a, b, c, d) mellomromsseparert til stdout."""
import json, sys, urllib.request

try:
    api = json.load(open("config.json", encoding="utf-8")).get("api", "")
    if not api.startswith("https://script.google"):
        raise ValueError("config.json mangler Apps Script-URL")
    with urllib.request.urlopen(api, timeout=60) as r:
        data = json.load(r)
    parts = data.get("participants", [])
    if parts:
        with open("data/participants.json", "w", encoding="utf-8") as f:
            json.dump({"participants": parts}, f, ensure_ascii=False, separators=(",", ":"))
    ticks = sorted({str(p.get(k) or "").strip().upper() for p in parts for k in "abcd"} - {""})
    print(" ".join(ticks))
except Exception as e:  # markedsdata for universet oppdateres uansett
    print("picks:", e, file=sys.stderr)
    print("")
