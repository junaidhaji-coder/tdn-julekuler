#!/usr/bin/env python3
"""Skriver deltakernes tickere (a, b, c, d) fra Apps Script-API-et, mellomromsseparert."""
import json, sys, urllib.request

try:
    api = json.load(open("config.json", encoding="utf-8")).get("api", "")
    if not api.startswith("https://script.google"):
        raise ValueError("config.json mangler Apps Script-URL")
    with urllib.request.urlopen(api, timeout=60) as r:
        data = json.load(r)
    ticks = sorted({str(p.get(k) or "").strip().upper() for p in data.get("participants", []) for k in "abcd"} - {""})
    print(" ".join(ticks))
except Exception as e:  # markedsdata for universet oppdateres uansett
    print("picks:", e, file=sys.stderr)
    print("")
