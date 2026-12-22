#!/usr/bin/env python3
"""TDN Julekule 2026/27 - markedsdata-oppdatering (yfinance).
Bruk: python3 update.py OUT.json [TICKER ...]   (tickere uten .OL)
Skriver kurser (ujustert for utbytte), utbytter og navn for hele Oslo Børs-universet
+ deltakernes aksjer + OSEBX. Siden regner konkurranseavkastning selv.
Exit 3 = konkurransen er frosset (ikke publiser)."""
import sys, json, re, datetime as dt, warnings
from zoneinfo import ZoneInfo
warnings.filterwarnings("ignore")
import yfinance as yf

OSLO = ZoneInfo("Europe/Oslo")
WIN_START = "2026-10-01"          # første dato som lagres i JSON
FETCH_START = "2025-12-15"        # trengs for YTD-basis
END = dt.date(2027, 1, 8)
FREEZE_AFTER = dt.datetime(2027, 1, 12, 23, 59, tzinfo=OSLO)  # siden bruker uansett kun kurser t.o.m. 08.01
UNIVERSE = {"EQNR":"Equinor","DNB":"DNB Bank","KOG":"Kongsberg Gruppen","AKRBP":"Aker BP","TEL":"Telenor","NHY":"Norsk Hydro","VAR":"Vår Energi","MOWI":"Mowi","SUBC":"Subsea 7","FRO":"Frontline","ORK":"Orkla","YAR":"Yara International","STB":"Storebrand","SB1NO":"SpareBank 1 Sør-Norge","AKER":"Aker","SALM":"SalMar","WAWI":"Wallenius Wilhelmsen","AUTO":"AutoStore Holdings","CMBTO":"Cmb.Tech NV","2020":"2020 Bulkers","HAFNI":"Hafnia","VEND":"Vend Marketplaces","PROT":"Protector Forsikring","WWI":"Wilh. Wilhelmsen Holding","WWIB":"Wilh. Wilhelmsen Holding","DOFG":"DOF Group","NOD":"Nordic Semiconductor","SBNOR":"Sparebanken Norge","BWLPG":"BW LPG","HAUTO":"Höegh Autoliners","VEI":"Veidekke","OET":"Okeanis Eco Tankers Corp.","MING":"SpareBank 1 SMN","SPOL":"SpareBank 1 Østlandet","TGS":"TGS","LSG":"Lerøy Seafood Group","ODL":"Odfjell Drilling","CAPT":"Capital Tankers Corp.","BAKKA":"P/F Bakkafrost","TOM":"Tomra Systems","AFG":"AF Gruppen","SNI":"Stolt-Nielsen","SWON":"SoftwareOne Holding AG","CDLR":"Cadeler","KIT":"Kitron","DNO":"DNO","ATEA":"Atea","ENTRA":"Entra","PUBLI":"PPI Public Property Invest","AUSS":"Austevoll Seafood","NONG":"SpareBank 1 Nord-Norge","AKSO":"Aker Solutions","BRG":"Borregaard","SCATC":"Scatec","EPR":"Europris","NAS":"Norwegian Air Shuttle","BORR":"Borr Drilling","SOMA":"Solstad Maritime","BWE":"BW Energy","BNOR":"BlueNord","BONHR":"Bonheur","ELK":"Elkem","NORBT":"Norbit","NORCO":"Norconsult","VLCC":"Volare Shipping","MPCC":"MPC Container Ships","AFK":"Arendals Fossekompani","SNTIA":"Sentia","COSH":"Constellation Oil Services Holding","ELO":"Elopak","ODF":"Odfjell","ODFB":"Odfjell","B2I":"B2 Impact","SATS":"Sats","PLSV":"Paratus Energy Services","PEXIP":"Pexip Holding","BWO":"BW Offshore","HSHP":"Himalaya Shipping","ENDUR":"Endúr","RING":"SpareBank 1 Ringerike Hadeland","LINK":"LINK Mobility Group Holding","KCC":"Klaveness Combination Carriers","MEDI":"Medistim","KID":"Kid","SOFF":"Solstad Offshore","CLOUD":"Cloudberry Clean Energy","AKVA":"AKVA group","SMOP":"Smartoptics Group","SOAG":"SpareBank 1 Østfold Akershus","ZAP":"Zaptec","GKP":"Gulf Keystone Petroleum","MORG":"Sparebanken Møre","BOUV":"Bouvet","MORLD":"Moreld","OKEA":"OKEA","ENH":"SED Energy Holdings Plc","OUTLT":"OUTLET GROUP HOLDING","MAS":"Måsøval","HELG":"SpareBank 1 Helgeland","SNM":"ShaMaran Petroleum","BEWI":"BEWI","CTUS":"Cetus Maritime Holdings","BOHUS":"Bohus","SEA1":"Sea1 Offshore","PEN":"Panoro Energy","NAPA":"Napatech","CAMBI":"Cambi","HEX":"Hexagon Composites","PARB":"Pareto Bank","MULTI":"Multiconsult","ACR":"Axactor","NEL":"Nel","ABG":"ABG Sundal Collier Holding","ROGS":"Rogaland Sparebank","ANDF":"Andfjord Salmon Group","VTURA":"Ventura Offshore Holding","NSKOG":"Norske Skog","HUNT":"Hunter Group","POL":"Polaris Media","PLT":"poLight","SBO":"Selvaag Bolig","NOL":"Northern Ocean","AKAST":"Akastor","CRNA":"Circio Holding","GENO":"General Oceans","OTL":"Odfjell Technology","IWS":"Integrated Wind Solutions","GSF":"Grieg Seafood","ENVIP":"Envipco Holding","NKR":"Nekkar","INSTA":"Instabank","BINT":"Bevest","SKUE":"Skue Sparebank","NOAP":"Nordic Aqua Partners","JAREN":"Jæren Sparebank","OMC":"OMC Tankers","NORAM":"NorAm Drilling","NORDH":"Nordhealth","KOA":"Kongsberg Automotive","ARCH":"Archer","SNOR":"SpareBank 1 Nordmøre","NOHAL":"Nordic Halibut","BMA":"Byggma","AGLX":"Agilyx","TEKNA":"Tekna Holding","REACH":"Reach Subsea","PNOR":"PetroNor E&P","JACK":"Jacktel","NTI":"Norsk Titanium","DFENS":"Fjord Defence Group","NRC":"NRC Group","MDATA":"Magnora Data Center","SPOG":"Sparebanken Øst","APR":"Appear","PRS":"Prosafe","ISLAX":"Icelandic Salmon","MGN":"Magnora","NCOD":"Norcod","TRMED":"Thor Medical","EIOF":"Eidesvik Offshore","SALME":"Salmon Evolution","ROMER":"Romerike Sparebank","KOMPL":"Komplett","AURG":"Aurskog Sparebank","OTEC":"Otello Corporation","XPLRA":"Xplora Technologies","PYRUM":"Pyrum Innovations AG","NYKD":"Nykode Therapeutics","PHO":"Photocure","AZT":"ArcticZymes Technologies","AQUA":"Aqualis","SAGA":"Saga Pure","AFISH":"Arctic Fish Holding","VVL":"Voss Veksel- og Landmandsbank","LUMI":"Lumi Education Group","SDSD":"S.D. Standard ETC Plc","IDEX":"IDEX Biometrics","GYL":"Gyldendal","DDRIL":"Dolphin Drilling","OMDA":"Omda","STECH":"Soiltech","HGSB":"Haugesund Sparebank","VISTN":"Vistin Pharma","BIEN":"Bien Sparebank","ALNG":"ALNG","HKY":"Havila Kystruten","DELIA":"Dellia Group","WEST":"Western Bulk Chartering","QEC":"Questerre Energy Corporation","KING":"The Kingfish Company","REFL":"ReFuels","JIN":"Jinhui Shipping and Transportation","LYTIX":"Lytix Biopharma","GRONG":"Grong Sparebank","SCANA":"Scana","OTOVO":"Otovo","SB68":"Sparebank 68° Nord","GIGA":"Gigante Salmon","GENT":"Gentian Diagnostics","TINDE":"Tinde Sparebank","PLGC":"Pelagic Credit Plc","HEDER":"HEDER BANK","VOW":"Vow","PLCAN":"Pelican Aqua Holding Plc","STST":"Stainless Tankers","INIFY":"Inify Laboratories","BOR":"Borgestad","HBC":"Hofseth BioCare","MELG":"Melhus Sparebank","STRO":"StrongPoint","KRAB":"Kraft Bank","ZLNA":"Zelluna","TRSB":"Trøndelag Sparebank","ZENA":"Zenith Energy","ITERA":"Itera","GOD":"Goodtech","GEOS":"Golden Energy Offshore Services","ONCIN":"Oncoinvent","ININ":"Inin Group","GOLDR":"Gold Road International p.l.c.","NTG":"Nordic Technology Group","BALT":"Baltic Sea Properties","HDLY":"Huddly","AKOBO":"Akobo Minerals","PSE":"Petrolia","ENSU":"Ensurge Micropower","HAV":"HAV Group","ARR":"Arribatec Group","WSTEP":"Webstep","CONTX":"ContextVision","CAPSL":"Capsol Technologies","LOKO":"Lokotech Group","DVD":"3030 DVD","KLDVK":"Kaldvik","NORTH":"North Energy","SKAND":"Skandia GreenPower","BCS":"Bergen Carbon Solutions","NAVA":"Navamedic","MVW":"M Vest Water","SOFTX":"SoftOx Solutions","AASB":"Aasen Sparebank","HAVI":"Havila Shipping","TECH":"Techstep","ELABS":"Elliptic Laboratories","HERMA":"Hermana Holding","EQVA":"Eqva","ADS":"ADS Maritime Holding Plc","SOGN":"Sogn Sparebank","NBX":"Norwegian Block Exchange","CYVIZ":"Cyviz","FFSB":"Flekkefjord Sparebank","CODE":"CodeLab Capital","HUDL":"Huddlestock Fintech","CAVEN":"Cavendish Hydrogen","5PG":"5th Planet Games","AJAXR":"Ajax Resources Plc","LIFE":"Lifecare","HPUR":"Hexagon Purus","NISB":"Nidaros Sparebank","OBSRV":"Observe Medical","ROM":"RomReal","AIX":"Ayfie International","EAM":"EAM Solar","HSPG":"Høland og Setskog Sparebank","BARRA":"Barramundi Group","OCEAN":"Ocean GeoLoop","ABTEC":"Aqua Bio Technology","NORSE":"Norse Atlantic","ENERG":"Energeia","ABS":"Arctic Bioscience","POLAR":"Polar Resources","ACED":"Ace Digital","OSUN":"Ocean Sun","NOSN":"NOS Nova","DSRT":"Desert Control","IOX":"Interoil Exploration and Production","MPCES":"MPC Energy Solutions","HYPRO":"HydrogenPro","NOM":"Nordic Mining","PROXI":"Proximar Seafood","NOFIN":"Nordic Financials","INDCT":"Induct","GEM":"Green Minerals","VOIM":"Voim"}

def clean(n):
    return re.sub(r"\s+(ASA|AS|Ltd\.?|Limited|plc|PLC|SE|AB \(publ\)|AB|N\.V\.|Inc\.?|S\.A\.|SA|A/S)$", "", (n or "").strip())

def main():
    out = sys.argv[1]
    extra = [t.strip().upper().replace(".OL", "") for t in sys.argv[2:] if t.strip()]
    now = dt.datetime.now(OSLO)
    if now > FREEZE_AFTER:
        print("FROZEN"); sys.exit(3)
    names = dict(UNIVERSE)
    try:  # oppdater universet fra Yahoo-screener (fallback: innebygd liste)
        from yfinance import EquityQuery as Q
        q = Q("and", [Q("eq", ["exchange", "OSL"]), Q("gt", ["intradaymarketcap", 0])])
        for off in (0, 250):
            for x in yf.screen(q, offset=off, size=250, sortField="intradaymarketcap", sortAsc=False).get("quotes", []):
                s = x["symbol"]
                if s.endswith(".OL"):
                    names[s[:-3]] = clean(x.get("longName") or x.get("shortName") or s[:-3])
    except Exception as e:
        print("screener feilet:", e)
    for t in extra:
        if t not in names:
            try:
                i = yf.Ticker(t + ".OL").info
                names[t] = clean(i.get("longName") or i.get("shortName") or t)
            except Exception:
                names[t] = t
    syms = sorted(set(names))
    df = yf.download([s + ".OL" for s in syms] + ["OSEBX.OL"], start=FETCH_START, auto_adjust=False,
                     actions=True, group_by="ticker", threads=True, progress=False)
    idx = [d.date() if hasattr(d, "date") else d for d in df.index]
    today = now.date()
    dates = [d for d in idx if d.isoformat() >= WIN_START]
    keep = [i for i, d in enumerate(idx) if d.isoformat() >= WIN_START]

    def series(sym):
        sub = df[sym]
        c = sub["Close"].tolist()
        dv = sub["Dividends"].tolist() if "Dividends" in sub else [0] * len(c)
        cl = [None if v != v else round(float(v), 4) for v in c]
        if all(v is None for v in cl):
            return None
        # YTD-basis: siste close før inneværende år
        y = None
        for d, v in zip(idx, cl):
            if d.year < today.year and v is not None:
                y = v
        divs = {idx[i].isoformat(): round(float(dv[i]), 4) for i in keep if dv[i] and dv[i] == dv[i] and dv[i] > 0}
        return {"c": [cl[i] for i in keep], "dv": divs, "y": y}

    tick = {}
    for s in syms:
        try:
            r = series(s + ".OL")
        except KeyError:
            r = None
        if r:
            r["n"] = names.get(s, s)
            tick[s] = r
    ix = series("OSEBX.OL")
    # Yahoo mangler av og til dagsbarer (særlig siste handelsdag). Fyll hull de siste 7 dagene
    # med siste 60-minutterskurs samme dag. Neste kjøring overskriver når dagsbaren kommer.
    recent = [i for i, d in enumerate(dates) if (today - d).days <= 7]
    need = [s for s in syms if s in tick and any(tick[s]["c"][i] is None for i in recent)]
    if ix and any(ix["c"][i] is None for i in recent):
        need.append("OSEBX")
    filled = 0
    holes = {s: [i for i in recent if (ix["c"] if s == "OSEBX" else tick[s]["c"])[i] is None] for s in need}
    if need and recent:
        try:
            idf = yf.download([s + ".OL" for s in need], period="8d", interval="60m", auto_adjust=False,
                              group_by="ticker", threads=True, progress=False)
            for s in need:
                try:
                    cl = idf[s + ".OL"]["Close"].dropna()
                except KeyError:
                    continue
                if cl.empty:
                    continue
                if cl.index.tz is not None:
                    cl.index = cl.index.tz_convert(OSLO)
                byday = {}
                for ts, v in cl.items():
                    byday[ts.date()] = float(v)  # siste verdi per dag
                tgt = ix["c"] if s == "OSEBX" else tick[s]["c"]
                for i in recent:
                    if tgt[i] is None and dates[i] in byday:
                        tgt[i] = round(byday[dates[i]], 4)
                        filled += 1
        except Exception as e:
            print("intradag-utfylling feilet:", e)
    print("utfylt fra intradag:", filled)
    # Presise sluttkurser for deltakernes aksjer og OSEBX: Yahoo-metadata (previousClose = offisiell
    # sluttkurs forrige handelsdag, regularMarketPrice = siste kurs) overstyrer timesutfyllingen.
    closed_now = now.weekday() >= 5 or now.hour * 60 + now.minute >= 16 * 60 + 35
    exact = 0
    for s in [t for t in extra if t in holes] + (["OSEBX"] if "OSEBX" in holes else []):
        try:
            tk = yf.Ticker(s + ".OL")
            tk.history(period="1d", interval="1m")
            md = tk.history_metadata or {}
        except Exception:
            continue
        rmt, price = md.get("regularMarketTime"), md.get("regularMarketPrice")
        prev = md.get("previousClose") or md.get("chartPreviousClose")
        if not rmt:
            continue
        try:
            sdate = (dt.datetime.fromtimestamp(rmt, OSLO) if isinstance(rmt, (int, float))
                     else rmt.tz_convert(OSLO) if getattr(rmt, "tzinfo", None) else rmt.tz_localize("UTC").tz_convert(OSLO)).date()
        except Exception:
            continue
        before = [x for x in dates if x < sdate]
        tgt = ix["c"] if s == "OSEBX" else tick[s]["c"]
        for i in holes[s]:
            d = dates[i]
            if d == sdate and price and (sdate < today or closed_now):
                tgt[i] = round(float(price), 4); exact += 1
            elif before and d == before[-1] and prev:
                tgt[i] = round(float(prev), 4); exact += 1
    print("presise sluttkurser fra metadata:", exact)
    # Kvalitetssjekk: ikke overskriv gode data med en feilslått nedlasting fra Yahoo.
    probs = []
    if not ix or not any(v is not None for v in ix['c'][-5:]):
        probs.append('OSEBX mangler')
    if len(tick) < 200:
        probs.append(f'bare {len(tick)} tickere')
    lost = [t for t in extra if t in names and t not in tick]
    if lost:
        probs.append('mangler deltakeraksjer: ' + ' '.join(lost))
    if probs:
        print('AVBRUTT – data ikke lagret:', '; '.join(probs)); sys.exit(2)
    last = dates[-1] if dates else None
    closed = bool(last) and (last < today or now.hour * 60 + now.minute >= 16 * 60 + 35 or now.weekday() >= 5)
    final = bool(last) and END.isoformat() in [d.isoformat() for d in dates] and (last > END or closed)
    data = {"updated": now.isoformat(timespec="seconds"), "last": last.isoformat() if last else None,
            "closed": closed, "final": final, "dates": [d.isoformat() for d in dates],
            "idx": {"n": "OSEBX", "c": ix["c"] if ix else []}, "t": tick,
            "missing": [t for t in extra if t not in tick]}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    print("OK", len(tick), "tickere,", len(dates), "dager, siste", data["last"], "closed", closed, "final", final,
          "mangler", data["missing"])

if __name__ == "__main__":
    main()
