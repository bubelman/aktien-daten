"""A28 (20.12.2026, vom Chef): Warum schneiden „Top ja“-Aktien schlechter ab? NUR MESSUNG – ändert keine Regel.

Rechnet je Woche Fr→Fr (gleiche Wochen, Splits und Ausreißer wie wochen_reihe() in schnappschuss.py) die Rendite
und teilt Top ja/nein auf nach Abstand, Punkten, Sektor, „abstand_verdacht“ (bericht.json) und Branche Airlines.
Zusätzlich: Abstand ab 15 % aber Top nein gegen Top ja.
Aufruf: python3 top_analyse.py [bericht.json]  → schreibt data/top_analyse.json
Grenze: Sektor und abstand_verdacht sind von HEUTE (nicht vom Wochenanfang). Wenige Wochen: Zufall möglich."""
import datetime as dt, glob, json, os, sys
from schnappschuss import (ORDNER, WOCHEN_AB, AUSREISSER_HOCH, AUSREISSER_TIEF, gruppe, kurs_vorher_bereinigt,
                           splits_laden)


def abstand_gruppe(ab):
    if ab is None:
        return "ohne Abstand"
    if ab < 15:
        return "unter 15"
    return "15–30" if ab < 30 else "30–60" if ab < 60 else "60–100" if ab < 100 else "über 100"


def main():
    bericht = sys.argv[1] if len(sys.argv) > 1 else "neu/bericht.json"
    Y = {y["ticker"]: y for y in json.load(open("data/aktien.json"))["aktien"]}
    verdacht = {x["ticker"] for x in json.load(open(bericht)).get("abstand_verdacht") or []}
    splits = splits_laden()
    echt = {}
    for d in sorted(glob.glob(f"{ORDNER}/????-??-??.json")):
        tag = dt.date.fromisoformat(os.path.basename(d)[:10])
        a = json.load(open(d))
        if tag >= WOCHEN_AB and not a.get("rueckwirkend"):
            echt[tag] = a
    tage = sorted(echt)
    stand = tage[-1]
    davor = lambda f: max([t for t in tage if t <= f], default=None)
    mittel = lambda xs: round(sum(xs) / len(xs) * 100, 1) if xs else None
    tab = lambda d: {k: {"anzahl": len(v), "mittel_pct": mittel(v)} for k, v in sorted(d.items())}

    wochen, gesamt = {}, {}
    f = WOCHEN_AB + dt.timedelta(days=(4 - WOCHEN_AB.weekday()) % 7)
    while f + dt.timedelta(days=7) <= stand:
        f1 = f + dt.timedelta(days=7)
        t0, t1 = davor(f), davor(f1)
        if t0 is None or t1 is None or t1 <= t0:
            f = f1
            continue
        a, b = echt[t0]["aktien"], echt[t1]["aktien"]
        g = {}  # Aufteilung → {Gruppe: [Renditen]}
        add = lambda teil, key, r: g.setdefault(teil, {}).setdefault(key, []).append(r)
        for t, w in a.items():
            p, k0, ab, tp = w[0], w[2], w[3], w[4]
            k1 = (b.get(t) or [None] * 5)[2]
            if not k0 or not k1:
                continue
            ret = k1 / kurs_vorher_bereinigt(k0, t, t0, t1, splits) - 1
            if ret > AUSREISSER_HOCH or ret < AUSREISSER_TIEF:
                continue
            top = "Top ja" if tp else "Top nein"
            y = Y.get(t) or {}
            add("alle", "alle", ret)
            add("top", top, ret)
            add("top × abstand", f"{top} | {abstand_gruppe(ab)}", ret)
            add("top × punkte", f"{top} | {'unter 5' if p < 5 else '5–6' if p < 7 else '7–10'}", ret)
            add("top × sektor", f"{top} | {y.get('sektor') or 'unbekannt'}", ret)
            add("top × abstand_verdacht", f"{top} | {'Verdacht' if t in verdacht else 'kein Verdacht'}", ret)
            add("top × airlines", f"{top} | {'Airlines' if y.get('branche') == 'Airlines' else 'andere'}", ret)
            if ab is not None and ab >= 15:  # gleiche Grenze wie abstand_gruppe ("15–30" ab genau 15)
                add("abstand über 15", top, ret)
        name = f"{f.isoformat()} bis {f1.isoformat()}"
        wochen[name] = {"von": t0.isoformat(), "bis": t1.isoformat(), **{teil: tab(d) for teil, d in g.items()}}
        for teil, d in g.items():
            for k, v in d.items():
                gesamt.setdefault(teil, {}).setdefault(k, []).extend(v)
        f = f1
    # Test: Summen je Aufteilung = Gesamtzahl der Woche
    for name, w in wochen.items():
        n = w["alle"]["alle"]["anzahl"]
        for teil in ("top", "top × abstand", "top × punkte", "top × sektor", "top × abstand_verdacht", "top × airlines"):
            s = sum(x["anzahl"] for x in w[teil].values())
            assert s == n, (name, teil, s, n)
    aus = {"stand": stand.isoformat(), "hinweis": f"{len(wochen)} Wochen, Zufall möglich. Nur Messung, keine Regel geändert. "
           "Sektor, Branche und abstand_verdacht von heute. Alle Wochen zusammen = jede Aktie je Woche einmal gezählt.",
           "wochen": wochen, "alle_wochen_zusammen": {teil: tab(d) for teil, d in gesamt.items()}}
    json.dump(aus, open("data/top_analyse.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(aus["alle_wochen_zusammen"], ensure_ascii=False, indent=1))
    for name, w in wochen.items():
        print(name, w["alle"]["alle"], w["top"])


if __name__ == "__main__":
    main()
