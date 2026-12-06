"""Speichert jeden Tag einen kleinen Schnappschuss aller Bewertungen (data/verlauf/JJJJ-MM-TT.json) und rechnet
die Trefferquote: Wie haben sich Aktien seit früheren Schnappschüssen entwickelt – je nach Punkten?
Levin, 15.11.2026: „geht noch besser“ → erst messen, ob die Bewertung funktioniert.

  python schnappschuss.py       (läuft per GitHub Actions, schnappschuss.yml)

Schreibt data/verlauf/<heute>.json, data/trefferquote.json und data/trefferquote_zeilen.json (Zeilen fürs Dashboard).
trefferquote.json enthält unter "vorhersagekraft" den IC/Fünftel-Test aus vorhersagekraft.py.
rueckwirkend.py nutzt bewerten(), schnappschuss() und trefferquote() für Tage vor dem 15.11.2026.
"""
import datetime as dt, glob, json, os, subprocess, sys, tempfile

HEUTE = dt.datetime.now(dt.timezone.utc).date()  # nur Ersatz, wenn aktien.json kein "stand" hat
ORDNER = "data/verlauf"
FELDER = ["punkte", "feinwert", "kurs_eur", "abstand_pct", "top", "piotroski", "revision_90t_pct"]
# piotroski (0–9, nur Info) und revision_90t_pct (Schätzungs-Trend 90 Tage, nur Info) seit 25.11.2026 (A13 Rest),
# damit vorhersagekraft.py sie messen kann. Ältere Dateien haben nur die ersten 5 Felder.
ZEITRAEUME = (("1 Woche", 7), ("1 Monat", 30), ("3 Monate", 91), ("6 Monate", 182), ("1 Jahr", 365))
GRUPPEN = ("7–10", "5–6", "3–4", "unter 3")
AUSREISSER_HOCH = 1.5   # mehr als +150 %: eher Datenfehler (Pence/Pfund) – melden, nicht zählen
AUSREISSER_TIEF = -0.75  # mehr als −75 %: eher Datenfehler (Pence/Pfund, Split ab 4:1) – melden, nicht zählen
# (bis 15.11. war die Grenze ±80 %; dadurch fiel AppLovin mit echten +81 % heraus)
HINWEIS_RUECK = ("Rückblick mit heutigen Regeln auf alte Yahoo-Daten (rueckwirkend), kein echter Test aus der "
                 "Vergangenheit; wenige Wochen sagen wenig.")


def bewerten(yahoo="data/aktien.json", jetzt=None, news=None, hype=None):
    """bewertung.py auf eine Yahoo-Datei, mit leerem alt-Ordner und ohne Depots. Gibt alle.json (Liste) zurück.
    news/hype: Pfade; None = Standard von bewertung.py (Dateien neben der Yahoo-Datei)."""
    tmp = tempfile.mkdtemp()
    alt = os.path.join(tmp, "alt"); neu = os.path.join(tmp, "neu"); os.makedirs(alt)
    jetzt = jetzt or dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    befehl = [sys.executable, "bewertung.py", "--yahoo", yahoo, "--alt", alt, "--neu", neu,
              "--jetzt", jetzt, "--ohne-depots", "--keine-trades"]
    if news:
        befehl += ["--news", news]
    subprocess.run(befehl, check=True, stdout=subprocess.DEVNULL)
    return json.load(open(os.path.join(neu, "alle.json")))


def schnappschuss(alle, datum, **extra):
    """Baut den Schnappschuss {datum, felder, aktien: {Kürzel: [Punkte, Feinwert, Kurs €, Abstand, Top, Piotroski,
    Schätzungs-Trend 90 T]}} (Reihenfolge wie FELDER; fehlt ein Info-Wert: None)."""
    snap = {r["ticker"]: [r["punkte"], r["feinwert"], r["kurs_eur"], r["abstand_pct"], bool(r.get("top_bedingungen")),
                          r.get("piotroski"), r.get("revision_90t_pct")]
            for r in alle}
    return {"datum": datum, **extra, "felder": FELDER, "aktien": snap}


def _split_datum(d):
    """split_datum aus aktien.json als date: ISO-Text (so schreibt es fetch.py) oder Zahl in Sekunden/Millisekunden
    (wie Yahoos lastSplitDate; Umwandlung wie fetch.split_aus_info). Unlesbar: None."""
    try:
        if isinstance(d, (int, float)) and not isinstance(d, bool):
            sek = d / 1000 if d > 1e11 else d
            return dt.datetime.fromtimestamp(sek, dt.timezone.utc).date()
        return dt.date.fromisoformat(str(d)[:10])
    except (ValueError, TypeError, OverflowError, OSError):
        return None


def splits_laden(pfad="data/aktien.json"):
    """{Kürzel: (split_datum als date, split_faktor)} aus aktien.json (A20, 02.12.2026). split_faktor = neue Aktien je
    alte (3:1 → 3, Zusammenlegung 1:10 → 0,1). Nur deutliche Splits (Faktor ≥ 1,5 oder ≤ 0,67, 3:2 zählt noch); kleinere
    (5:4, Gratisaktien) bleiben unbereinigt.
    GRENZE: fetch.py speichert nur Yahoos lastSplitDate/lastSplitFactor und nur, wenn der Split höchstens 60 Tage alt
    ist. Also nur der LETZTE Split der letzten 60 Tage: zwei Splits im Zeitraum oder ältere Splits (Zeitraum 3 Monate
    und länger) werden nicht bereinigt (fallen dann ggf. weiter über die Ausreißer-Grenze raus).
    Fehler beim Laden: {} (dann ohne Bereinigung), der Lauf bricht nicht ab."""
    try:
        Y = json.load(open(pfad))
        aus = {}
        for y in Y.get("aktien") or []:
            f, d = y.get("split_faktor"), _split_datum(y.get("split_datum"))
            if not isinstance(f, (int, float)) or not d or f <= 0 or 0.67 < f < 1.5:
                continue
            aus[y["ticker"]] = (d, float(f))
        return aus
    except Exception as e:
        print("Splits nicht geladen, Trefferquote ohne Split-Bereinigung:", repr(e)[:200], file=sys.stderr)
        return {}


def kurs_vorher_bereinigt(k0, ticker, von, bis, splits):
    """Alter Kurs k0 vom Tag von (date), umgerechnet auf Aktien nach einem Split, der nach von und spätestens am Tag
    bis (date, Endkurs) lag: k0 / split_faktor. Sonst k0 unverändert. Splitdatum = erster Handelstag mit neuem Kurs
    (so in den Verlauf-Dateien geprüft: SNDK 20.11., 6861.T 19.11., GRT-UN.TO 24.11. schon mit geteiltem Kurs).
    Schnappschüsse vom Wochenende enthalten Freitagskurse, darum zählen von/bis am Wochenende als Freitag."""
    s = splits.get(ticker)
    freitag = lambda d: d - dt.timedelta(days=max(0, d.weekday() - 4))  # Wochenend-Datei = Freitagskurse
    if s and freitag(von) < s[0] <= freitag(bis):
        return k0 / s[1]
    return k0


def gruppe(p):
    return "7–10" if p >= 7 else "5–6" if p >= 5 else "3–4" if p >= 3 else "unter 3"


WOCHEN_AB = dt.date(2026, 11, 20)  # erster Freitag mit echtem Schnappschuss (nicht rückwirkend)


def wochen_reihe(dateien, stand, splits):
    """A22 (06.12.2026, Chef): Trefferquote je volle Kalenderwoche, Freitag-Schluss → Freitag-Schluss, nur echte
    Schnappschüsse ab 20.11. Fehlt der Freitag: nächster vorhandener Schnappschuss davor. Splits wie A20 bereinigt,
    Ausreißer wie bisher nicht gezählt (nur Anzahl je Woche; die Liste "ausreisser" bleibt unverändert).
    Gibt (wochen, wochen_zusammen) zurück. Ändert keine bestehenden Felder."""
    echt = {}
    for d in dateien:
        tag = dt.date.fromisoformat(os.path.basename(d)[:10])
        if tag < WOCHEN_AB or tag > stand:
            continue
        a = json.load(open(d))
        if not a.get("rueckwirkend"):
            echt[tag] = a
    tage = sorted(echt)
    davor = lambda f: max([t for t in tage if t <= f], default=None)  # Freitag oder nächster Schnappschuss davor
    mittel = lambda xs: round(sum(xs) / len(xs) * 100, 1) if xs else None
    wochen = {}
    f = WOCHEN_AB + dt.timedelta(days=(4 - WOCHEN_AB.weekday()) % 7)  # erster Freitag ab WOCHEN_AB
    while f + dt.timedelta(days=7) <= stand:
        t0, t1 = davor(f), davor(f + dt.timedelta(days=7))
        f_naechst = f + dt.timedelta(days=7)
        if t0 is None or t1 is None or t1 <= t0:
            f = f_naechst
            continue
        a, b = echt[t0]["aktien"], echt[t1]["aktien"]
        grp, top, aus = {}, {"ja": [], "nein": []}, 0
        for t, werte in a.items():
            p, k0, tp = werte[0], werte[2], werte[4]
            k1 = (b.get(t) or [None] * 5)[2]
            if not k0 or not k1:
                continue
            k0 = kurs_vorher_bereinigt(k0, t, t0, t1, splits)
            ret = k1 / k0 - 1
            if ret > AUSREISSER_HOCH or ret < AUSREISSER_TIEF:
                aus += 1
                continue
            grp.setdefault(gruppe(p), []).append(ret)
            top["ja" if tp else "nein"].append(ret)
        alle_r = [x for v in grp.values() for x in v]
        wochen[f"{f.isoformat()} bis {f_naechst.isoformat()}"] = {
            "von": t0.isoformat(), "bis": t1.isoformat(),
            "nach_punkten": {g: {"anzahl": len(grp[g]), "mittel_pct": mittel(grp[g])} for g in GRUPPEN if g in grp},
            "top_bedingungen": {k: {"anzahl": len(v), "mittel_pct": mittel(v)} for k, v in top.items()},
            "alle": {"anzahl": len(alle_r), "mittel_pct": mittel(alle_r)},
            "ausreisser": aus,
        }
        f = f_naechst
    w = list(wochen.values())
    besser = lambda x, y: x is not None and y is not None and x > y
    m710 = [x for x in w if "7–10" in x["nach_punkten"]]
    zusammen = {
        "wochen": len(w),
        "punkte_7_10_besser_als_alle": sum(besser(x["nach_punkten"]["7–10"]["mittel_pct"], x["alle"]["mittel_pct"]) for x in m710),
        "wochen_mit_7_10": len(m710),
        "top_ja_besser_als_nein": sum(besser(x["top_bedingungen"]["ja"]["mittel_pct"], x["top_bedingungen"]["nein"]["mittel_pct"]) for x in w),
        "hinweis": "Wenige Wochen sagen wenig.",
    }
    return wochen, zusammen


def trefferquote(ende):
    """Rechnet data/trefferquote.json und data/trefferquote_zeilen.json. ende = Schnappschuss mit den
    Schlusskursen (normal der von heute). Für jeden Zeitraum der jüngste Schnappschuss, der mindestens so alt ist."""
    stand = dt.date.fromisoformat(ende["datum"])
    jetzt = ende["aktien"]
    dateien = sorted(glob.glob(f"{ORDNER}/????-??-??.json"))
    ergebnis = {"stand": stand.isoformat(), "zeitraeume": {}, "ausreisser": []}
    zeilen = []
    mittel = lambda xs: round(sum(xs) / len(xs) * 100, 1) if xs else None
    genutzt = {}
    splits = splits_laden()  # Aktiensplits (A20): alten Kurs auf neue Aktienzahl umrechnen
    ergebnis["split_bereinigt"] = []
    for name, tage in ZEITRAEUME:
        alt = [d for d in dateien if (stand - dt.date.fromisoformat(os.path.basename(d)[:10])).days >= tage]
        if alt:
            genutzt[name] = alt[-1]
    # so lange es noch keinen Monat Daten gibt: zusätzlich ab dem ältesten Schnappschuss
    if dateien and "1 Monat" not in genutzt and (stand - dt.date.fromisoformat(os.path.basename(dateien[0])[:10])).days > 0 \
            and dateien[0] not in genutzt.values():
        genutzt["seit Beginn"] = dateien[0]
    for name, datei in genutzt.items():
        a = json.load(open(datei))
        rueck = bool(a.get("rueckwirkend"))
        grp, top = {}, {"ja": [], "nein": []}
        for t, werte in a["aktien"].items():
            p, fw, k0, ab, tp = werte[:5]  # alte Dateien: 5 Felder, ab 25.11.2026: 7
            k1 = (jetzt.get(t) or [None] * 5)[2]
            if not k0 or not k1:  # kein Kurs am Anfang oder am Ende: überspringen
                continue
            k0b = kurs_vorher_bereinigt(k0, t, dt.date.fromisoformat(a["datum"]), stand, splits)
            if k0b != k0:
                ergebnis["split_bereinigt"].append(dict(zeitraum=name, seit=a["datum"], ticker=t, split_faktor=splits[t][1],
                                                        split_datum=splits[t][0].isoformat(), kurs_eur_vorher=k0,
                                                        kurs_eur_vorher_bereinigt=round(k0b, 4), kurs_eur_jetzt=k1))
                k0 = k0b
            ret = k1 / k0 - 1
            if ret > AUSREISSER_HOCH or ret < AUSREISSER_TIEF:
                ergebnis["ausreisser"].append(dict(zeitraum=name, seit=a["datum"], ticker=t,
                                                   kurs_eur_vorher=k0, kurs_eur_jetzt=k1, aenderung_pct=round(ret * 100)))
                continue
            grp.setdefault(gruppe(p), []).append(ret)
            top["ja" if tp else "nein"].append(ret)
        alle_r = [x for v in grp.values() for x in v]
        z = {
            "seit": a["datum"],
            "rueckwirkend": rueck,
            "nach_punkten": {g: {"anzahl": len(grp[g]), "mittel_pct": mittel(grp[g])} for g in GRUPPEN if g in grp},
            "top_bedingungen": {k: {"anzahl": len(v), "mittel_pct": mittel(v)} for k, v in top.items()},
            "alle": {"anzahl": len(alle_r), "mittel_pct": mittel(alle_r)},
        }
        ergebnis["zeitraeume"][name] = z
        reihe = [(f"{g} Punkte", grp.get(g, [])) for g in GRUPPEN] + [("alle Aktien", alle_r),
                 ("Top-Bedingungen erfüllt", top["ja"]), ("Top-Bedingungen nicht erfüllt", top["nein"])]
        for g, v in reihe:
            zeilen.append(dict(zeitraum=name, seit=a["datum"], gruppe=g, anzahl=len(v), schnitt_pct=mittel(v), rueckwirkend=rueck))
    if any(z["rueckwirkend"] for z in ergebnis["zeitraeume"].values()):
        ergebnis["hinweis"] = HINWEIS_RUECK
    elif ergebnis["zeitraeume"]:
        ergebnis["hinweis"] = "Wenige Wochen sagen wenig."
    try:  # Vorhersagekraft (IC, Fünftel; A10 Teil 3) – ein Fehler darf den Schnappschuss nicht abbrechen
        import vorhersagekraft
        ergebnis["vorhersagekraft"] = vorhersagekraft.berechnen(ORDNER, splits=splits)
    except Exception as e:
        print("Vorhersagekraft fehlgeschlagen:", repr(e)[:200], file=sys.stderr)
        ergebnis["vorhersagekraft"] = {"fehler": repr(e)[:200]}
    # Zeilen für die Tabelle „Vorhersagekraft“ im Dashboard (Feld art; die Trefferquote-Ansicht überspringt sie)
    for v in (ergebnis["vorhersagekraft"].get("zeilen") or []):
        zeilen.append(dict(art="vorhersagekraft", zeitraum="Vorhersagekraft", gruppe=f'{v["faktor"]} {v["tage_vorne"]} T {v["teil"]}',
                           teil=v["teil"], faktor=v["faktor"], tage_vorne=v["tage_vorne"], ic_mittel=v["ic_mittel"] if isinstance(v["ic_mittel"], (int, float)) else None,
                           tage=v["tage"], anteil_positiv=v["anteil_positiv"], rueckwirkend=v["teil"] == "rueckwirkend"))
    try:  # Wochen-Reihe (A22) – ein Fehler darf den Schnappschuss nicht abbrechen
        ergebnis["wochen"], ergebnis["wochen_zusammen"] = wochen_reihe(dateien, stand, splits)
    except Exception as e:
        print("Wochen-Reihe fehlgeschlagen:", repr(e)[:200], file=sys.stderr)
        ergebnis["wochen"], ergebnis["wochen_zusammen"] = {"fehler": repr(e)[:200]}, None
    if not zeilen:  # das Dashboard kann keine leere Datei lesen
        zeilen = [dict(zeitraum="", seit=None, gruppe="noch keine Daten", anzahl=0, schnitt_pct=None, rueckwirkend=False)]
    json.dump(ergebnis, open("data/trefferquote.json", "w"), ensure_ascii=False, indent=1)
    json.dump(zeilen, open("data/trefferquote_zeilen.json", "w"), ensure_ascii=False, indent=1)
    return ergebnis


def datenstand_datum(yahoo="data/aktien.json"):
    """Handelstag der Kurse: Datum von "stand" in aktien.json in New Yorker Zeit (US-Handelstag).
    Nicht die Uhr nehmen: GitHub startet geplante Läufe manchmal Stunden zu spät (17.11.2026: Lauf für Mo 16.11.
    erst um 04:44 UTC am Di → Montags-Daten landeten als 2026-11-17.json, Auftrag A8)."""
    from zoneinfo import ZoneInfo
    try:
        stand = json.load(open(yahoo)).get("stand")
        t = dt.datetime.fromisoformat(stand.replace("Z", "+00:00")).astimezone(ZoneInfo("America/New_York"))
        # 8 Stunden abziehen: Kurse aus der Nacht/vom frühen Morgen (vor 8 Uhr New York, z. B. Wecker-Lauf 4:30 UTC)
        # gehören noch zum letzten US-Handelstag – auch im Sommer, wenn Mitternacht New York schon 4 Uhr UTC ist.
        return (t - dt.timedelta(hours=8)).date()
    except Exception:
        return HEUTE


def _stand_ny_stunde(stand):
    from zoneinfo import ZoneInfo
    try:
        return dt.datetime.fromisoformat(str(stand).replace("Z", "+00:00")).astimezone(ZoneInfo("America/New_York")).hour
    except Exception:
        return None


def stand_fertig(stand):
    """True, wenn "stand" (ISO, UTC) zwischen US-Börsenschluss und Handelsbeginn in Australien/Japan liegt:
    16–18 Uhr New York (Sydney öffnet im Dezember 23 Uhr UTC = 18 Uhr New York). Nur dann sind alle Kurse
    Schlusskurse desselben Tages. 8–16 Uhr = laufender US-Handel; ab 18 Uhr und am Morgen danach stehen schon
    Kurse des nächsten Tages aus Asien/Europa drin (A19, Prüf-Agent 02.12.)."""
    h = _stand_ny_stunde(stand)
    return h is not None and 16 <= h < 18


def handel_vorbei(tag, jetzt=None):
    """True, wenn es in New York schon nach 17 Uhr am Tag `tag` ist (oder später). Dann kommen für diesen Tag keine
    besseren Kurse mehr (Kurse-Schleife endet 22 Uhr UTC) – auch wenn der letzte Abruf vor Börsenschluss lag."""
    from zoneinfo import ZoneInfo
    jetzt = (jetzt or dt.datetime.now(dt.timezone.utc)).astimezone(ZoneInfo("America/New_York"))
    return (jetzt.date(), jetzt.hour) >= (dt.date.fromisoformat(tag), 17) and jetzt.date() >= dt.date.fromisoformat(tag)


def main():
    """A19 (02.12.2026): GitHub startet den geplanten Lauf oft viele Stunden zu spät (02.12.: Lauf für den 01.12. erst
    um 17:48 UTC am 02.12. → Schnappschuss 2026-12-02 mit Tageskursen). Darum:
    - Schreiben nur mit Kursen von 16–18 Uhr New York (nach US-Schluss, vor Asien). Kurse aus dem US-Handel nur als
      Notlösung, wenn es in New York schon nach 17 Uhr ist; Kurse vom späten Abend/Morgen danach nie (sonst Kurse
      vom nächsten Tag aus Asien/Europa in der Datei).
    - Datei für den Tag gibt es schon und sie stammt aus Schlusskursen ("daten_stand" nach Börsenschluss) → aufhören.
    - Sonst (keine Datei, alte Datei ohne daten_stand oder mit Tageskursen) → schreiben bzw. ersetzen.
    So schaden doppelte Auslöser (cron, Kurse-Schleife, Reserve-cron, Hand-Start) nicht.
    --erzwingen: immer schreiben (nur für Hand-Starts)."""
    os.makedirs(ORDNER, exist_ok=True)
    tag = datenstand_datum().isoformat()
    try:
        stand = json.load(open("data/aktien.json")).get("stand")
    except Exception:
        stand = None
    pfad = f"{ORDNER}/{tag}.json"
    if "--erzwingen" not in sys.argv:
        h = _stand_ny_stunde(stand)
        if not stand_fertig(stand):
            # Notlösung: letzter Abruf lag im US-Handel (8–16 Uhr New York) und heute kommt nichts mehr → trotzdem
            # schreiben (ein späterer Lauf mit Schlusskursen ersetzt die Datei). Kurse vom Abend/Morgen danach: nie.
            if not (h is not None and 8 <= h < 16 and handel_vorbei(tag)):
                print(f"Kurse nicht aus der Zeit nach US-Schluss (stand {stand}) – kein Schnappschuss, nichts zu tun.")
                return
        if os.path.exists(pfad):
            try:
                alt_stand = json.load(open(pfad)).get("daten_stand")
            except Exception:
                alt_stand = None
            if alt_stand and stand_fertig(alt_stand):
                print(f"Schnappschuss {tag} gibt es schon (Schlusskurse, stand {alt_stand}) – nichts zu tun.")
                return
    s = schnappschuss(bewerten(), tag, daten_stand=stand)
    json.dump(s, open(f"{ORDNER}/{tag}.json", "w"), separators=(",", ":"))
    ergebnis = trefferquote(s)
    print(json.dumps(ergebnis, ensure_ascii=False)[:600])


if __name__ == "__main__":
    main()
