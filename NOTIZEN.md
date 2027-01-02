# Notizen zum Projekt „Aktien-Liste“ (für Claude)

Diese Datei fasst zusammen, was Levin im Chat gewünscht und entschieden hat. Jede geplante Aufgabe
(auch die Nachtschicht) liest sie zuerst. Neue Entscheidungen hier unten im Protokoll ergänzen.
Ältere Einträge (Protokoll vor dem 20.11., alte Gegenprüfungen, alte Chef-Pläne, erledigte Teile von Aufträgen): NOTIZEN_ARCHIV.md (nur bei Bedarf lesen).

## TOKEN SPAREN – gilt für ALLE Aufgaben (Levin, 15.11.2026)
Levin: „sehr tokensparend, dass wir immer noch gründlich und gut machen, aber nicht so viele Tokens, dass wenn
einer keine Arbeit hat, er sich abschaltet“. Darum:
1. **Erst kurz schauen, ob es Arbeit gibt.** Wenn nicht: sofort aufhören, nur eine Zeile („Aufpasser: alles ok“,
   „Scout: nichts Neues“, „News: keine neuen Nachrichten“). Keine Agenten, kein Bericht an Levin.
2. **Agenten nur für echte Arbeit.** Kein Agent auf Vorrat, keine Rolle „nur zur Sicherheit“. Jeder Agent bekommt
   eine kleine, klare Aufgabe und hört sofort auf, wenn er fertig ist oder nichts findet („nichts gefunden“ reicht).
   Lieber 2 gute Agenten als 10 halbe.
3. **Große Dateien nicht in den Kopf laden.** alle.json, aktien.json, bericht.json usw. mit Python auswerten und nur
   die Ergebnisse ansehen. Nichts doppelt lesen, was schon im Repository liegt.
4. **Kurz schreiben.** Berichte, Commits und Agent-Antworten knapp.
5. **Gründlich bleibt Pflicht:** Tests, Gegenprüfung und Quellen nie weglassen. Gespart wird bei Leerlauf, nicht
   bei der Qualität.

## Code-Karte (graphify, seit 17.11.2026)
graphify-out/GRAPH_REPORT.md zeigt, wie das Programm aufgebaut ist (Funktionen, wer ruft wen, Gruppen). Wird bei jeder
Code-Änderung automatisch neu gebaut (graph.yml, ohne KI). **Token sparen:** Bevor eine Aufgabe große Dateien wie
bewertung.py liest, erst GRAPH_REPORT.md ansehen; für Details `pip install graphifyy --break-system-packages`, dann
`graphify explain "bewerte"` oder `graphify path "main" "dcf_wert"` (liest graphify-out/graph.json) und danach nur die
nötigen Stellen der Datei lesen. Interaktive Karte: graphify-out/graph.html.

## Wer und was
- Levin (Leipzig), Einsteiger an der Börse. Will einen „Wall-Street-Computer“: Aktien gründlich und so
  zuverlässig wie möglich bewerten, automatisch, mit kostenlosen Quellen. „Ich möchte das Beste, was geht.“
- Dashboard „Aktien-Liste“: https://claude.ai/artifact/A5Tm8Qr9ZCixo8Cg62Kf6h (Artifact vom Typ Dashboard).
  Reiter: „Meine Aktien“ (Levins Auswahl in `config/meine`), „Alle Aktien“ (alle bewerteten, Datensatz `alle`,
  mit Suche, Filtern und „NEU“-Markierung für 7 Tage) und „So wird gerechnet“.
- Repository: bubelman/aktien-daten (öffentlich). Daten: `data/aktien.json`, Programm: `bewertung.py`,
  Abruf: `fetch.py`, Aktien: `tickers.txt`.

## Levins Regeln für Antworten (immer einhalten)
- Deutsch, kurze einfache Sätze, nicht nach KI klingend. Ein nächster Schritt nach dem anderen.
- Aufgaben komplett in einem Durchgang erledigen, nicht nach jedem Schritt nachfragen.
- Beträge in Euro. Keine Kauf- oder Verkaufsempfehlung, nie sagen, eine Aktie sei sicher.
  Den Satz „Das ist keine Anlageberatung.“ NICHT mehr schreiben – weder im Chat noch in automatischen Berichten
  (Levin, 18.11.2026: „du musst das nicht immer schreiben“, für Berichte: „ja kannst du machen“).
- **Nicht halluzinieren** („ist wichtig“): nur Zahlen aus dem Programm oder aus Quellen mit Link.
  Wichtige Zahlen mit einer zweiten Quelle gegenprüfen; Abweichungen offen sagen.
- Ehrlich über Grenzen sein (inoffizielle Daten, Schätzungen sind Meinungen, Regeln nicht über Jahre getestet).
- Nie echte Käufe/Verkäufe ausführen; nur Spielgeld-Simulationen.
- **Keine Plätze (Rang) zeigen oder nennen** (Levin, 14.11.2026). Stattdessen Punkte und Feinwert.
  Intern sortiert das Programm weiter nach Punkten und Feinwert.

## Wie gerechnet wird (Kurzfassung, Details in bewertung.py)
- Rund 1700 Aktien: S&P 500 und 400, große und mittlere Index-Aktien aus Europa (Deutschland, London,
  Frankreich, Holland, Spanien, Italien, Schweiz, Skandinavien, Belgien), Favoriten von Banken. Währungen: USD, EUR, GBp/GBP, CHF, DKK, SEK, NOK (Kurse über `fx_eur` in aktien.json).
- Punkte (max. 10): PEG, Kursziel-Abstand, ROE, freier Cashflow, Nettoschulden, Analystenzahl,
  Trend lang (SMA200 + 6 Monate), Trend kurz (SMA50 + 1 Monat), Revisionen; Zykliker −2;
  Nachrichten aus data/news.json (positiv +1, negativ −1, sehr negativ −2; 7 Tage gültig, nur mit Quelle).
- Platz: Punkte, bei Gleichstand Feinwert 0–100 (Rang jeder Kennzahl unter allen).
- Faire Spanne aus drei Wegen: Gewinn × faires KGV, Cashflow-DCF (9 % Zins, 2,5 % Endwachstum, halbes
  Gewinnwachstum max. 15 %), Kursziel-Median. Mitte = mittlerer Wert; Spanne von halbem Weg zum unteren bis
  halbem Weg zum oberen Wert (Levin fand die volle Spanne zu groß).
- Top-Bedingungen: Abstand > 15 %, langer Trend nicht fallend, kein Zykliker.
- Währung der Gewinnschätzungen wird je Aktie über forwardEps erkannt (Fehler bei SAP & Co. am 01.11. behoben).

## Abläufe
- GitHub: `kurse-schleife.yml` – ein Lauf bleibt bis 5,5 h aktiv, holt stündlich um :17 die Kurse (am ersten
  Lauf des Tages auch die Grunddaten) und startet am Ende selbst den nächsten (Mo–Fr bis 21 Uhr UTC). Grund:
  GitHub ließ geplante Läufe massiv aus (nur 2–3 Kurs-Abrufe am Tag). Starthilfen 5:11–18:11 UTC.
- Geplante Aufgabe „Meine Aktien aktualisieren“: Börsentage 7:33, 13:33, 21:33 (Berlin; seit 17.11. nur noch 3-mal, Levin).
  Kurs-Alarm ab ±5 %, Zahlen-Check an Zahlentagen, Wochenbericht montags.
- Screener (GitHub, ohne KI): jeden Abend 22:47 bis 150 neue Aktien, siehe Protokoll 16.11.
- Nachtschicht: jeden Tag 21:41 und 3:41 (Berlin), prüft alles und verbessert. Der Lauf 0:41 ist auf Levins Wunsch
  wieder gestrichen (15.11.2026, 19:31). Große Aufgaben machen die Läufe 21:41 und 3:41; was nicht fertig wird, macht
  der nächste Lauf weiter. Steht in der Aufgabe noch etwas von 0:41, gilt das nicht mehr.
  Ausnahme (Levin, 15.11.2026: „außer es ist irgendwas richtig Wichtiges, so wie NVIDIA-Zahlen oder andere aus meinen
  Aktien“): Hat eine von Levins Aktien am Vorabend Zahlen gemeldet (US-Zahlen kommen meist ca. 22 Uhr), macht der
  Lauf 3:41 einen gründlichen Zahlen-Check: Umsatz und Gewinn gegen Erwartung, Ausblick, erste Reaktion, mit Quellen;
  danach bewertung.py und kurzer Bericht an Levin. Dafür gilt der Sparmodus nicht (bis 3 Agenten). Termine: config/zahlencheck
  und Quartalstermine (z. B. NVIDIA Di 17.11.2026 abends → Check Mi 18.11. 3:41).
- Aktien-Scout: Börsentage 11:48 (Berlin; seit 17.11. nur noch 1-mal, Levin), siehe Abschnitt „Aktien-Scout“.
- Aufpasser (seit 15.11.): täglich 9:13 und 23:13 (Berlin; seit 17.11. nur noch 2-mal, Levin). Prüft Aufgaben, GitHub-Läufe, Daten, Dashboard;
  behebt Kleines selbst (Workflows neu starten, Dashboard-Daten neu schreiben), Größeres als Auftrag für die Nachtschicht.
  Seit 15.11. auch Token-Wächter: prüft Laufzeiten der Aufgaben, setzt/löscht den Sparmodus nach Levins Zahl,
  schreibt bei Leerlauf-Arbeit einen Auftrag „Token sparen bei …“ für die Nachtschicht.
- Chef (seit 15.11.): seit 17.11. nur noch mittwochs und sonntags 20:27 (Levin, Tokens sparen), sonntags mit großem Bericht.
  Schaut auf das ganze System („Firma“), plant die nächsten 1–2 Wochen, schreibt
  Aufträge für die Nachtschicht (Abschnitt „Chef – Plan“), schickt Levin den Chef-Bericht; Regeländerungen, mehr
  Kosten und neue Aufgaben nur nach Levins Ja.
- News-Agenten: Börsentage 6:51 und 20:51 (seit 17.11. schlank, Levin: „nur immer die besten Aktien“): Levins Aktien +
  die 15 mit den meisten Punkten, höchstens 2 Agenten, Nachprüfung selbst, data/news.json pushen.

- **Börsen-Feiertage 21.12.2026–08.01.2027** (A26, Nachtschicht 16.12.). An diesen Tagen sind fehlende Kurse-Commits, unveränderte Kurse
  und ein fehlender oder doppelter Schnappschuss kein Problem, kein Workflow-Neustart. Die Workflows laufen trotzdem (cron Mo–Fr) und holen dann
  einfach die letzten Schlusskurse.
  • Xetra: zu 24.12., 25.12., 31.12., 01.01. ([Deutsche Börse](https://live.deutsche-boerse.com/handeln/handelszeiten-und-kalender))
  • NYSE: zu 25.12., 01.01.; 24.12. Schluss 13 Uhr New York ([ICE/NYSE](https://ir.theice.com/press/news-details/2025/NYSE-Group-Announces-2026-2027-and-2028-Holiday-and-Early-Closings-Calendar/))
  • London: zu 25.12., 28.12., 01.01.; 24.12. und 31.12. Schluss 12:30 ([LSE](https://www.londonstockexchange.com/equities-trading/business-days))
  • Hongkong: zu 25.12., 01.01.; 24.12. und 31.12. nur Vormittag; 28.12. normaler Handelstag ([HKEX-Rundschreiben](https://www.hkex.com.hk/Services/Circulars-and-Notices/Participant-and-Members-Circulars/SEHK/2026/SEHK_CT_191_2026Dec01170848?sc_lang=en))
  • Tokio: zu 31.12., 01.01. (dazu Wochenende 02./03.01.) ([JPX](https://www.jpx.co.jp/english/corporate/about-jpx/calendar/index.html))
  Schnappschuss/Trefferquote: Fr 25.12. und Fr 01.01. sind US-Feiertage. Läuft der Abruf, entsteht ein Schnappschuss mit den Schlusskursen
  vom 24.12. bzw. 31.12. (Datum aus "stand" in New Yorker Zeit) – richtig für die Woche. Fehlt er, nimmt wochen_reihe() den Schnappschuss davor. Kein Fehler.

## Aktien-Scout (Levin, 14.11.2026: „einen, der die ganze Zeit nach neuen guten Aktien sucht“)
- Liest `alle.json` (alle bewerteten Aktien, schreibt bewertung.py seit 14.11.) und meldet bis zu 5 Kandidaten:
  Top-Bedingungen erfüllt, mindestens 5 Punkte, nicht in „Meine Aktien“, höchstens 2 je Sektor.
- Schon Gemeldetes (ArtifactData `config/scout`, Feld "gemeldet") erst nach 30 Tagen oder +2 Punkten wieder.
- Kurzer Faktencheck je Kandidat (Übernahme, Skandal, Gewinnwarnung → nicht melden).
- Im Lauf 11:48 zusätzlich: Hochstufungen und Favoritenlisten großer Banken der letzten 7 Tage suchen; bis zu
  3 neue Aktien in tickers.txt aufnehmen (Börsenwert > 2 Mrd. €, mit Gewinn, Kürzel geprüft), Grund in
  `config/scout` "aufgenommen" und hier im Protokoll.
- Nimmt nie selbst Aktien in „Meine Aktien“ auf; nur wenn Levin es sagt.
- Hype (Levin, 14.11.2026: „auch nach denen mit dem besten Hype“): jeder Lauf sucht bis zu 10 Aktien mit viel
  Aufmerksamkeit (Trend-Listen, Reddit/Stocktwits, starke Kursbewegung) → data/hype.json (3 Tage gültig, mit
  Quelle). Gibt KEINE Punkte, nur 🔥 im Dashboard (Filter „nur Hype“). Meldung immer mit „Hype gibt keine Punkte
  und kann schnell kippen.“
- Mehrere Agenten: Levin möchte, dass für größere Aufgaben mehrere Agenten parallel arbeiten (14.11.2026),
  z. B. Zahlen, Nachrichten und unabhängige Gegenprüfung getrennt. Ihre Funde immer selbst nachprüfen.

## Entscheidungen (Protokoll)
- 02.01.2027 (Nachtschicht 3:41, Sa): Prüfung ok (Grunddaten 01.01. 6:35 UTC, Sa kein Lauf; Kurse bis 21:20 UTC, Wecker wartet; 5245/5245 mit Kurs; Fehlercode 0, "pruefung" leer, 989 ausgefallen, kuerzel_verdacht 0). Screener 02.01.: 0 neue. A15: Trefferquote Stand 01.01. hochgeladen (datasets/trefferquote v26).
- 01.01.2027 (Nachtschicht 21:41, Fr, Feiertag, ohne Agenten): Prüfung ok (Grunddaten 01.01. 6:35 UTC, Kurse stündlich bis 20:22 UTC, 5245/5245 mit Kurs; Fehlercode 0, "pruefung" leer, 989 ausgefallen, kuerzel_verdacht 0). Scout-Neue HBM fällt als „doppelt (gleiche Firma wie HBM.TO)“ raus – richtig so. datasets/alle frisch (01.01. 21:33, A30 ohne Eingriff). Gegenprüfung AVGO passt (Kurs und Kursziel gleich wie marketscreener). Keine Zahlen von Levins Aktien bis 08.01. (nächste SAP 28.01.).
- 01.01.2027 (Scout 11:48, Feiertag): neue Aktie HBM (Hudbay Minerals, NYSE, Börsenwert 9,1 Mrd. $, KGV 13; aus der Hype-Liste nach +13 % am 31.12. wegen US-Kupferzoll; Quelle finance.yahoo.com/quote/hbm). Hochstufungen großer Banken 25.–31.12. kaum (Citi/Nippon Paint 4612.T schon da). Gemeldet: 4443.T, 0325.HK, ETON, 1980.T (je über 30 Tage seit letzter Meldung), IPO.L. Ausgelassen: HBR.L, 2883.HK, 1585.HK, DNO.OL, ALK.AX, NLST, 0525.HK, HRMY, CPA (Sondereffekt-Muster). Hype-Liste: 10 Aktien (neu FCX, HBM, NTSK; NKE/ANT/NVDA/MU/SPCX erneuert; SMMT, USAR, GOOGL entfernt). Reddit-Zahlen von altindex 01.01., Kurse 31.12. von stocktitan; CNBC nicht abrufbar.
- 01.01.2027 (Nachtschicht 3:41, Fr, Feiertag): Prüfung ok (Grunddaten 31.12. 3:52 UTC, Morgenlauf 01.01. steht noch aus; Kurse bis 21:20 UTC; 5244/5244 mit Kurs; Fehlercode 0, "pruefung" leer, 989 ausgefallen, kuerzel_verdacht 0). Screener 01.01.: 0 neue. A15: Trefferquote Stand 31.12. hochgeladen (datasets/trefferquote v25).
- 31.12.2026 (Nachtschicht 21:41, Do, ohne Agenten): Prüfung ok (Grunddaten 31.12. 3:52 UTC, Kurse stündlich bis 20:21 UTC, 5244/5244 mit Kurs; Fehlercode 0, "pruefung" leer, 989 ausgefallen, kuerzel_verdacht 0). Screener-Neue 0579.HK, OSPN bewertet. datasets/alle frisch (31.12. 21:33, A30 ohne Eingriff). Gegenprüfung ENR.DE passt (Kursziel +0,7 % zu aktien.guide). Keine Zahlen von Levins Aktien bis 07.01. (nächste SAP 28.01.).
- 31.12.2026 (Nachtschicht 3:41, Do): Prüfung ok (Grunddaten 30.12. 4:26 UTC, Lauf 31.12. läuft seit 2:03 UTC; Kurse bis 21:20 UTC; 5242/5242 mit Kurs; Fehlercode 0, "pruefung" leer, 988 ausgefallen, kuerzel_verdacht 0). Screener-Neue 0579.HK, OSPN warten auf den laufenden Grunddaten-Lauf. A15: Trefferquote Stand 30.12. hochgeladen (datasets/trefferquote v24).
- 30.12.2026 (Nachtschicht 21:41, Mi): Prüfung ok (Grunddaten 30.12. 4:26 UTC, Kurse stündlich bis 20:21 UTC, 5242/5242 mit Kurs; Fehlercode 0, "pruefung" leer, 988 ausgefallen, kuerzel_verdacht 0). Screener-Neue 30.12.: 7 bewertet, 8966.T (keine Gewinnschätzung), 5482.T (kein Kursziel) mit Daten. **A31 erledigt**: Gegenprüfung IFX.DE passt (Kursziel −1,2 % zu TipRanks). Keine Zahlen von Levins Aktien in 7 Tagen (nächste SAP 28.01.).
- 31.12.2026 (Scout 11:48, Xetra zu): keine neue Aktie (Feiertagswoche, kaum Hochstufungen großer Banken 24.–31.12.; DG/Stifel, SPCX/Erste schon in tickers.txt). Gemeldet: WGX.AX, OBM.AX, ATAT, 4568.T, VU.PA (je über 30 Tage seit letzter Meldung). Ausgelassen: 1508.HK, HBR.L, 2883.HK, 1585.HK, DNO.OL, NLST, 0525.HK, 9618.HK, HRMY (Sondereffekt-Muster), SPM.MI (Fusion), CPA (Fluglinie). Hype-Liste: 10 Aktien (neu NKE, FTNT; ANT/NVDA/GOOGL/MU/SPCX erneuert; MP, MSTR entfernt; MOD nicht, Übernahme). Reddit-Zahlen von altindex 31.12.
- 30.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen der letzten 7 Tage kaum zu finden, Feiertagswoche; Barclays/UBS/Deutsche Bank-Liste von aktiencheck 28.12. betrifft 11.–18.12., ältere als 7 Tage). Gemeldet: 0631.HK, DIS.MI, 1910.HK (über 30 Tage seit letzter Meldung), 6856.T, MANTA.HE. Ausgelassen: 1508.HK, HBR.L, 0525.HK, 2883.HK, 1585.HK, DNO.OL, NLST, HRMY (Sondereffekt-Muster), CPA (Fluglinie). Hype-Liste: 10 Aktien (ANT/GOOGL/NVDA/MU/SPCX/USAR erneuert; Reddit-Zahlen von altindex 30.12.).
- 30.12.2026 (Nachtschicht 3:41, Mi): Prüfung ok (Grunddaten 29.12. 2:34 UTC, Lauf 30.12. läuft seit 2:21 UTC; Kurse bis 21:22 UTC, nachts Pause bis Wecker 4:30 UTC; 5233/5233 mit Kurs; Fehlercode 0, "pruefung" leer, 989 ausgefallen, kuerzel_verdacht 0). Screener-Neue 30.12. (9, u. a. BONHR.OL, MRN.PA, REG.AX) erst nach Grunddaten-Lauf prüfbar. Keine Zahlen von Levins Aktien.
- 29.12.2026 (Nachtschicht 21:41, Di): Prüfung ok (Grunddaten 29.12. 2:34 UTC, Kurse stündlich bis 20:27 UTC, 5234/5234 mit Kurs; Fehlercode 0, "pruefung" leer, 989 ausgefallen). Screener-Neue 29.12.: 5423.T, 4617.T, 0297.HK bewertet; ANGX, SVI.TO mit Daten (Gewinn nicht positiv). **BEPC.TO gesperrt** (Toronto-Zeile von BEPC, Screener nahm sie 4:05 neu auf, kein Kurs seit 23.12.). ACT.DE hat wieder Daten (nicht mehr verdächtig). A30: datasets/alle v96 von der Aufgabe selbst (29.12. 20:35 UTC). A6/A21 warten auf Levin. Keine Zahlen von Levins Aktien bis SAP 28.01.
- 29.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 22.–28.12. – AVGO, CHA, NDSN – alle schon in tickers.txt; Favoritenlisten 2027 älter als 7 Tage). Gemeldet: JEN.DE (Verkauf Hommel Etamic 23.12., Prognose für den Rest angehoben – kein Ausschluss), 6655.HK, EMR.AX, 6963.HK (je über 30 Tage seit letzter Meldung), NDX1.DE. Ausgelassen: 1508.HK, 1585.HK, DNO.OL, NLST, HBR.L, 2318.HK, HRMY, 9618.HK, 2883.HK, CPA (Sondereffekt-Muster). Hype-Liste: 10 Aktien (neu SMMT; ANT/NVDA/MU/SPCX/AGLT erneuert; 0100.HK entfernt). Reddit-Zahlen von altindex; CNBC, ApeWisdom nicht abrufbar.
- 29.12.2026 (Nachtschicht 3:41, Di): Prüfung ok (Grunddaten 29.12. 2:34 UTC, Kurse stündlich bis 2:41 UTC, 5224/5229 mit Kurs; Fehlercode 0, "pruefung" leer, 988 ausgefallen). kuerzel_verdacht 2: **BEPC gesperrt** (0e2f925; Brookfield-Vereinfachung 22.12., Tausch in BEP Inc. = BEP). ACT.DE (Alzchem) nur seit 23.12. ohne Kurs, als einzige .DE – kein Grund gefunden (ISIN-Umstellung war schon im September), 21:41 nochmal ansehen; dort auch BEP-UN.TO (alte Einheiten, gleicher Kurs wie BEP.TO) prüfen. A15: Trefferquote (Stand 28.12.) hochgeladen, datasets/trefferquote v23.
- 28.12.2026 (Nachtschicht 21:41, Mo): Prüfung ok (Grunddaten 28.12. 3:37 UTC, Kurse 28.12. stündlich bis 20:21 UTC, 5231/5231 mit Kurs; Fehlercode 0, "pruefung" leer, 988 ausgefallen). kuerzel_verdacht 2: **MKTX gesperrt** (Übernahme durch ICE abgeschlossen), **4722.T gesperrt** (TSE-Delisting 23.12.). BEP-UN.TO hat Daten (ausgefallen: Gewinn nicht positiv). A30: datasets/alle v93 schon von der Aufgabe selbst frisch (28.12. 21:35), nichts zu tun. Keine Zahlen von Levins Aktien bis SAP 28.01.
- 28.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 21.–27.12. – HIG, DG, CUBE, INVH, TREX, AVGO, SPCX – alle schon in tickers.txt; Favoritenlisten JPMorgan/Goldman vom 13./17.12. älter als 7 Tage, Namen ohnehin da). Gemeldet: TRE.MC, BDT.TO, WAF.AX, GCT, TAL (je über 30 Tage seit letzter Meldung). Ausgelassen: DNO.OL, PAF.L, 1508.HK, 9618.HK, 2318.HK, 9201.T, 2883.HK, CPA (Sondereffekt-Muster), SPM.MI (Fusion). Hype-Liste: 10 Aktien (neu MP, USAR; ANT/NVDA/AGLT/MU/SPCX/MSTR/GOOGL erneuert; COIN, ASTS, RBLX, CRWV entfernt). Reddit-Zahlen von altindex, WSB von marketgrep.
- 28.12.2026 (Nachtschicht 3:41, Mo): Prüfung ok (Grunddaten 27.12. 3:12 UTC, 5230/5230 mit Kurs; Grunddaten-Lauf 28.12. läuft seit 1:48 UTC; Wochenende ohne Kurslauf; Fehlercode 0, "pruefung" leer, 985 ausgefallen, kuerzel_verdacht 0). Screener-Neu BEP-UN.TO (28.12. 1:48) noch ohne Daten – nächsten Lauf prüfen. Trefferquote (Stand 25.12.) schon hochgeladen.
- 27.12.2026 (Nachtschicht 21:41, So): Prüfung ok (Grunddaten 27.12. 3:12 UTC, 5230/5230 mit Kurs; Fehlercode 0, "pruefung" leer, 984 ausgefallen, kuerzel_verdacht 0). BEP.TO/1302.HK haben Daten, aber ausgefallen (unvollständig, keine falschen Kürzel). **A30 erledigt** (3ba5549 + Absicherung): „aufgenommen“ aus data/verlauf, wenn alt/alle.json fehlt. Test: liste/meine gleich, alle.json nur „aufgenommen“ anders; SAP/NVDA 30.10., 19 Aktien seit 21.12. Prüf-Agent: 1 Fund (Schnappschuss kein Dict → Absturz) behoben. alle.json 8,36 MB, 4245 Zeilen hochgeladen, datasets/alle v90 (27.12. 21:50). Damit auch **A29 erledigt**. Keine Zahlen von Levins Aktien bis SAP 28.01.
- 27.12.2026 (Nachtschicht 3:41, So): Prüfung ok (So/Sa ohne Kurslauf, letzte Kurse 25.12. 21:20 UTC; Grunddaten 26.12. 4:09 UTC, 5228/5228 mit Kurs; bewertung.py Fehlercode 0, "pruefung" leer, 984 ausgefallen wie am Vorabend, kuerzel_verdacht 0). Screener-Neue BEP.TO und 1302.HK (27.12. 1:07) noch ohne Daten, da nach dem letzten Datenlauf aufgenommen – nächsten Lauf prüfen.
- 26.12.2026 (Nachtschicht 21:41, Sa, ohne Agenten): Prüfung ok (Kurse 25.12. stündlich bis 21:20 UTC, Sa ohne Kurslauf; Grunddaten 26.12. 4:09 UTC, 5228/5228 mit Kurs; bewertung.py Fehlercode 0, "pruefung" leer, 984 ausgefallen, kuerzel_verdacht 0). Screener-Neue BWE.OL hat jetzt Daten (bewertet, ohne faire Mitte). A29 unverändert (alle weiter 22.12. 21:34). Keine Code-Änderung. Keine Zahlen von Levins Aktien bis SAP 28.01.
- 26.12.2026 (Nachtschicht 3:41, Sa): Prüfung ok (Kurse 25.12. stündlich bis 21:20 UTC, 5227/5227 mit Kurs, Grunddaten 25.12. 4:04 UTC; bewertung.py Fehlercode 0, "pruefung" leer, 982 ausgefallen, kuerzel_verdacht 0). Screener-Neue BWE.OL (26.12. 1:54) noch ohne Daten, weil nach dem letzten Kurslauf aufgenommen – nächsten Lauf prüfen. A15: Trefferquote (Stand 25.12.) hochgeladen, datasets/trefferquote v22.
- 25.12.2026 (Nachtschicht 21:41, Fr, ohne Agenten): Prüfung ok (Kurse 25.12. stündlich, 5228/5228 mit Kurs, Grunddaten 25.12. 4:04 UTC; bewertung.py Fehlercode 0, "pruefung" leer, 982 ausgefallen). kuerzel_verdacht 1: **RWC.AX gesperrt** (Übernahme durch Brookfield, Handel ausgesetzt ab 07.12., ASX-Meldung). Screener-Neue CHEM.TO hat Kurs (ohne Kursziel). Keine Zahlen von Levins Aktien bis SAP 28.01.
- 25.12.2026 (Scout 11:48, Feiertag): keine neue Aktie (kaum Hochstufungen großer Banken 18.–24.12.; nur Weiss/Wall Street Zen/Erste, AVGO und SPCX schon da). Gemeldet: MRX, 1070.HK, APH (je über 30 Tage seit letzter Meldung), 3606.HK, CALX. Ausgelassen: 1585.HK, PAF.L, 1508.HK, 9618.HK, 2318.HK, 9201.T, 2883.HK, CPA (Sondereffekt-Muster). Hype-Liste: 10 Aktien (neu COIN, 0100.HK; ANT/NVDA/MU/AGLT erneuert; FTAI, GOOGL entfernt). Reddit-Zahlen von altindex; CNBC/Swingfolio nicht abrufbar.
- 24.12.2026 (Nachtschicht 21:41, Do, ohne Agenten): Prüfung ok (Kurse 24.12. stündlich 4–20 UTC, 5227/5227 mit Kurs, Grunddaten 24.12. 3:53 UTC; bewertung.py Fehlercode 0, "pruefung" leer, 984 ausgefallen, kuerzel_verdacht 0). Screener-Neue AFYA, VOS.DE, JUVE.MI, SVEAF-B.ST, SNTIA.OL, 6395.T, GNG.AX haben Kurs (JUVE.MI ohne Gewinn, SVEAF-B.ST Wachstum unplausibel). A29: nur alle bleibt alt (siehe Auftrag). Keine Code-Änderung. Keine Zahlen von Levins Aktien bis SAP 28.01.
- 24.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 17.–23.12. – CUBE, DG, INVH, ONB, PS, SCSC, SMG, GM, COHR, TKMS.DE, NDX1.DE, KBX.DE – alle schon in tickers.txt; TTRX nur von WBB, keine große Bank). Gemeldet: 1768.HK, 9911.HK, 1357.HK, BTE.TO, TPG. Ausgelassen: 1585.HK, PAF.L, 1508.HK, 9618.HK, 2318.HK, 2883.HK, 9201.T, JAZZ, CPA (Sondereffekt-Muster), SPM.MI (Fusion mit Subsea7). Hype-Liste: 10 Aktien (neu RBLX, CRWV, FTAI; ANT/NVDA/SPCX/GOOGL/MU/AGLT/ASTS erneuert; AMD, MSTR, SNDK entfernt). Reddit-Zahlen von altindex; ApeWisdom, Yahoo Trending, finanzen.net nicht abrufbar.
- 24.12.2026 (Aufpasser 9:13): Dashboard-Ausfall wiederholt sich (A29): „Meine Aktien aktualisieren“ 7:33 ohne last_run; meine neu (7:40), liste/alle/aenderungen weiter vom 22.12. Nicht selbst nachholbar (alle.json 6,4 MB), A29 ergänzt, Levin gemeldet. Sonst ok: Kurse stündlich, 5227/5227, Grunddaten 24.12., News 24.12., Schnappschuss 23.12., bewertung.py ok, kein Kurs-Alarm gesetzt.
- 23.12.2026 (Nachtschicht 21:41, Mi, ohne Agenten): Prüfung ok (Kurse 22./23.12. stündlich ohne Lücke bis 20:20 UTC, 5221/5221 mit Kurs, Grunddaten 23.12. 4:24 UTC; bewertung.py Fehlercode 0, "pruefung" leer, 977 ausgefallen, kuerzel_verdacht 3: IRDM, MNTN.L, TFIF.L). Screener-Neue PS, AVRX, NXDR, GNK, KODK, CIBUS.ST, 8237.T haben Kurs. **IRDM gesperrt** (Übernahme durch Rocket Lab 17.12. abgeschlossen). MNTN.L, TFIF.L: Londoner Fonds wie bekannt (Grenzen). A29: nicht nachholbar, siehe Auftrag. Keine Zahlen von Levins Aktien bis SAP 28.01.
- 23.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 14.–21.12. – CUBE, DG, ONB, SMG, INVH, SYY, PS, SCSC, RSI, XOM, VLO, PSX, TSN, XEL, AEP, MRVL u. a. – alle schon in tickers.txt; HNST, LEGH, INDI nur von Wall Street Zen, keine große Bank). Gemeldet: 3808.HK (über 30 Tage seit letzter Meldung), 7618.HK, FSG.L (über 30 Tage), CCL, HPE. Ausgelassen: 1508.HK, 9618.HK, HRMY, 2883.HK, 9201.T, CPA, JAZZ (Sondereffekt-Muster). Hype-Liste: 10 Aktien (neu MSTR, AMD, SNDK; NVDA/ANT/MU/GOOGL/SPCX/ASTS erneuert; RGTI, IONQ, CRWD, APP, LSCC, VST entfernt). Reddit-Zahlen von altindex und ApeWisdom.
- 23.12.2026 (Nachtschicht 3:41, Mi): Prüfung ok (Kurse 22.12. stündlich bis 21:23 UTC ohne Lücke, 5214 mit Kurs, Grunddaten 22.12. 4:53 UTC; bewertung.py Fehlercode 0, "pruefung" leer, 973 ausgefallen, kuerzel_verdacht 2: PSH.L, PCT.L wie bekannt). Screener-Neue 23.12. 1:52 (PS, AVRX, NXDR, GNK, KODK, CIBUS.ST, 8237.T) noch ohne Daten, weil nach dem letzten Kurslauf aufgenommen – Lauf 21:41 prüfen. A15: Trefferquote (Stand 22.12.) hochgeladen, datasets/trefferquote v21.
- 22.12.2026 (Nachtschicht 21:41, Di, ohne Agenten): keine Code-Änderung. Gegenprüfung SAP: passt (siehe oben). Daten: 5214 mit Kurs (22.12. 20:26 UTC), Grunddaten 22.12. 4:53 UTC, Kurse 21./22.12. stündlich ohne Lücke. bewertung.py Fehlercode 0, "pruefung" leer, 972 ausgefallen, split_verdacht 52, abstand_verdacht 209, klein_verdacht 6, kuerzel_verdacht 2: PSH.L, PCT.L (Londoner Fonds, seit 21.12. in tickers.txt; Yahoo lieferte am 22.12. keinen Namen/Börsenwert, am 21.12. noch ja; Kurse kommen) – nicht gesperrt, beobachten; fallen ohnehin raus (kein Kursziel). Screener-Neue 22.12. (MGRT, IRWD, 9551.T, 6651.T, 7004.T, TNZ.TO, 0354.HK) haben Kurse. Levins Aktien: AVGO 8, ENR.DE 7, IFX.DE 6, NVDA 5, SAP 5 Punkte, ANT nicht bewertet. Zahlen: keine bis SAP 28.01. Offen: A6, A21 warten auf Levin.
- 22.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 14.–18.12. – GM, COHR, TKMS.DE, NDX1.DE, KBX.DE, WFC, ACN, C, PG, GEV, EQIX – alle schon in tickers.txt). Gemeldet: GLBE, TIGO, AZM.MI, CARG, CAAP. Ausgelassen: SPM.MI (Fusion mit Subsea7 läuft, Zahlen unsicher), DNO.OL, 1508.HK, 9618.HK, HRMY, 9201.T, 2883.HK, CPA (Sondereffekt-Muster). Hype-Liste: 9 Aktien (neu ASTS, VST, GOOGL, LSCC, AGLT, SPCX; ANT/NVDA/MU erneuert; JBL, NVO entfernt). ApeWisdom/Yahoo Trending nicht genutzt, Reddit-Zahlen von altindex.
- 21.12.2026 (Nachtschicht 21:41, ohne Code-Änderung an bewertung.py): **A28 erledigt** – neu top_analyse.py → data/top_analyse.json (nur Messung, 4 Wochen 20.11.–18.12., 14809 Aktien-Wochen; „alle“ und Top ja/nein je Woche gleich trefferquote.json). Ergebnis: Top ja +0,6 % je Woche, Top nein +1,3 %. Der Rückstand steckt vor allem bei Top ja mit unter 5 Punkten (1835 von 2881, +0,3 %); Top ja mit 5–6 (+1,1 %) und 7–10 Punkten (+1,5 %) liegen näher am Schnitt (+1,2 %). Abstand erklärt es nicht: Top ja in allen Abstand-Gruppen +0,5 bis +0,8 %, Top nein mit Abstand ab 15 % (Trend fällt/Zykliker) dagegen +1,8 % (4532). Finanzwerte Top ja −0,8 % (685, größte Gruppe). abstand_verdacht (200 Top ja, +0,1 %) und Fluglinien (50) zu klein für den Rückstand – passt nur schwach zum Zweig zykliker-und-mitte. 4 Wochen, Zufall möglich. Prüfagent: Rechnung ok, Grenze 15 % angeglichen.
- 21.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 14.–18.12. – ACN, AAL, AXS, BBD, BYD, KMX, CM.TO, C, GS, HSTM, HLI, IMO.TO, ITUB, MS, ORA, PNW, PPG, SCCO, W, WFC, GEV, PG, EQIX – alle schon in tickers.txt). Gemeldet: SAGA.L, HUM, HAUTO.OL (je über 30 Tage seit letzter Meldung), MWH, 2400.HK. Ausgelassen: CPA, 1508.HK, 9618.HK, HRMY, PGY (Sondereffekt-Muster). Hype-Liste: 9 Aktien (neu ANT nach Nasdaq-100-Aufnahme, RGTI, IONQ, CRWD, APP; NVDA/MU erneuert; Einträge 16./17.12. entfernt). ApeWisdom/Yahoo Trending nicht abrufbar, Reddit-Zahlen von altindex.
- 20.12.2026 (Nachtschicht 21:41, So, ohne Agenten): **A27 erledigt** – NOTIZEN.md entschlackt: Protokoll vor dem 14.12. (außer Chat-Einträgen), ältere Gegenprüfungen je Aktie, A18/A24 wörtlich nach NOTIZEN_ARCHIV.md („Archiv vom 20.12.2026“); Chat-Eintrag 11.12. auf eine Zeile gekürzt. Vorher 619 Zeilen / 96,7 KB, nachher ~280 Zeilen / ~36 KB. Test: alle alten Zeilen in NOTIZEN.md ∪ Archiv, alle Überschriften da. Prüfung ok (Wochenende; Fehlercode 0, pruefung leer, 5204 mit Kurs, 971 ausgefallen wie Fr), Screener-Kürzel 19.12. (XNDU.TO, PUBM, EVLV, NWCL) haben Kurse. Keine Zahlen von Levins Aktien bis SAP 28.01.
- 22.12.2026 (Nachtschicht 3:41, Di): Prüfung ok (Kurse 21.12. stündlich bis 21:21 UTC ohne Lücke, 5207 mit Kurs, Grunddaten 21.12.; bewertung.py Fehlercode 0, "pruefung" leer, 972 ausgefallen, kuerzel_verdacht 0; Screener-Neue 6800.HK, 215A.T, 9119.T haben Kurs). A15: Trefferquote (Stand 21.12.) hochgeladen, datasets/trefferquote v20.
- 20.12.2026 (Nachtschicht 3:41, So): Prüfung ok (Wochenende, keine Lücken; bewertung.py Fehlercode 0, "pruefung" leer, 971 ausgefallen wie Vorabend). A15: Trefferquote (Stand 18.12.) hochgeladen, datasets/trefferquote v19.
- 19.12.2026 (Nachtschicht 21:41, Sa, ohne Agenten): keine Code-Änderung. Gegenprüfung NVDA: passt. Daten: 5204 mit Kurs (Fr 18.12. Schluss, Stand 19.12. 3:32 UTC), Grunddaten 19.12. 3:26 UTC; Fr 18.12. Kurse stündlich ohne Lücke, Sa keine Kurse (normal). bewertung.py Fehlercode 0, "pruefung" leer, 971 ausgefallen, split_verdacht 43, abstand_verdacht 211, kuerzel_verdacht 0. 4 Screener-Neue 19.12. (XNDU.TO, PUBM, EVLV, NWCL) haben Daten (PUBM bewertet; XNDU.TO/EVLV Gewinn nicht positiv, NWCL kein Kursziel). Levins Aktien: ENR.DE 8, AVGO 7, NVDA 6, IFX.DE 6, SAP 4 Punkte, ANT nicht bewertet. Zahlen: keine bis SAP 28.01. Offen: A6, A21 warten auf Levin. Nächste Gegenprüfung reihum: SAP.
- 18.12.2026 (Nachtschicht 21:41, ohne Agenten): keine Code-Änderung. Gegenprüfung AVGO: passt. Daten: 5200 mit Kurs (18.12. 20:21 UTC), Grunddaten 18.12. 3:11 UTC, Kurse stündlich ohne Lücke. bewertung.py Fehlercode 0, "pruefung" leer, 968 ausgefallen, split_verdacht 44, abstand_verdacht 213, kuerzel_verdacht 0. 6 Screener-Neue 18.12. haben Daten (4 bewertet, IAM Gewinn nicht positiv, 6745.T kein Kursziel). Levins Aktien: ENR.DE 8, AVGO 7, NVDA 6, IFX.DE 6, SAP 4 Punkte, ANT nicht bewertet. Zahlen: keine bis SAP 28.01. Offen: A6, A21 warten auf Levin. Nächste Gegenprüfung reihum: NVDA.
- 18.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 16./17.12. – UBSI, GMED, BZU.MI, COHR, KALU, UTHR u. a. – alle schon in tickers.txt). Gemeldet: CORT (9 statt 7 Punkte), GMD.AX, EFX.TO, JBL, DLO. Ausgelassen: CPA, 9201.T, HRMY, 1508.HK (Sondereffekt-Muster). Hype-Liste: 10 Aktien (neu NVDA +11,7 % am 17.12., JBL nach Zahlen, NVO nach Glemway-Zulassung; MU erneuert nach Rekord-Quartal; VKTX, ANT entfernt). ApeWisdom nicht abrufbar, Yahoo Trending veraltet.
- 17.12.2026 (Nachtschicht 21:41, ohne Agenten): keine Code-Änderung. Gegenprüfung ENR.DE (siehe unten): passt. Daten: 5194 mit Kurs (17.12. 20:26 UTC), Grunddaten 17.12. 2:00 UTC, Kurse stündlich ohne Lücke. bewertung.py Fehlercode 0, "pruefung" leer, 964 ausgefallen, split_verdacht 45, abstand_verdacht 218, kuerzel_verdacht 0. 8 Screener-Neue 17.12. haben Kurse (4 bewertet, 4 Gewinn nicht positiv). Levins Aktien: ENR.DE 8, AVGO 8, SAP 5, NVDA 4, IFX.DE 4 Punkte, ANT nicht bewertet. Zahlen: keine bis SAP 28.01. Offen: A6, A21 warten auf Levin. Nächste Gegenprüfung reihum: AVGO.
- 17.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 16.12. – CAT, GM, PG, RSG, WAT, CLF, ACM, ICLR, CLH, NHY.OL, YAR.OL, ORA.PA, MAQ.AX u. a. – alle schon in tickers.txt). Gemeldet: YOU, UCG.MI, QNST, HTWS.L (je über 30 Tage seit letzter Meldung), 4004.T. Ausgelassen: RRL.AX, 9201.T (Sondereffekt-Muster). Hype-Liste: 10 Aktien (neu FRVO, CIEN; MU erneuert nach Apple-Vertrag; AVGO, SPCX entfernt). ApeWisdom/CNBC nicht abrufbar.
- 16.12.2026 (Nachtschicht 21:41, ohne Agenten): A26 erledigt – Börsen-Feiertage 21.12.–08.01. mit Quellen unter „Abläufe“. schnappschuss.py, kurse-schleife.yml, kurse-wecker.yml gelesen: an Feiertagen kein Fehler (Schnappschuss nimmt Vortags-Schlusskurse oder den davor). Keine Code-Änderung. Prüfen: 5186 mit Kurs (16.12. 20:26 UTC), Grunddaten 16.12., Kurse stündlich ohne Lücke; bewertung.py Fehlercode 0, "pruefung" leer, 959 ausgefallen, kuerzel_verdacht 0. Screener-Neue 1956.HK hat Kurs. Zahlen von Levins Aktien: keine bis 28.01. (SAP).
- 16.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 14./15.12. – MTB, CE, UTHR, WAT, FHN, MRVL, CMCSA, EQIX, DLR, LII, ZBH u. a. – alle schon in tickers.txt, AMRZ/BAM/SNN/TS als AMRZ.SW/BAM.TO/SN.L/TEN.MI da). Gemeldet: CHWY, 0004.HK, BRAV.ST, 5032.T, 2510.HK. Ausgelassen: 9201.T (Fluglinien-Muster), RRL.AX (faire Mitte 15 € bei Kurs 4,05 € und Kursziel 4,40 € – Sondereffekt-Muster). Hype-Liste: 10 Aktien (neu NET, RLAY, MU, IQMX; erneuert ORCL; UAL, ABNB entfernt).
- 16.12.2026 (Nachtschicht 3:41, ohne Agenten): Daten ok (5186 mit Kurs, Kurse bis 15.12. 21:19 UTC, Grunddaten 15.12.). bewertung.py Fehlercode 0, "pruefung" leer, 961 ausgefallen, kuerzel_verdacht 0. OGN gesperrt (Übernahme durch Sun Pharma abgeschlossen, kein Kurs seit 10.12.). 6 Screener-Neue vom 15.12. haben Daten. A15: Trefferquote hochgeladen (datasets/trefferquote v17).
- 15.12.2026 (Nachtschicht 21:41, Di, ohne Agenten): A25 erledigt – Fehlalarm: 12.12.2026 war ein Samstag, keine Börse. Freitag 11.12. ist da (data/verlauf/2026-12-11.json, daten_stand 11.12. 21:20 UTC, 4222 Aktien), Woche 04.12.–11.12. steht in der Trefferquote; Schnappschuss-Läufe Sa 11:56/14:40 UTC liefen und schrieben zu Recht nichts. Start aus kurse-schleife.yml ist drin (Schritt „Nächste Runde starten“, ab 21 UTC). Keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, 960 ausgefallen (neu: PANW und 6810.HK KGV über 200, BN.TO/NANO/8957.T ohne Gewinnschätzung), split_verdacht 62 (neu QUBT, RYAM, DDD, AUR, SLS: Kursziel 3× Kurs), abstand_verdacht 224, klein_verdacht 7, kuerzel_verdacht 0. Daten: 5186 alle mit Kurs (15.12. 20:19 UTC), Grunddaten 15.12. 4:28 UTC, Kurse stündlich ohne Lücke. Screener-Neue 15.12. (MAQ.AX, 2692.HK, NANO, WAVE.PA, 8957.T, EQR.AX) haben Kurse. Zahlen von Levins Aktien: keine bis 28.01. (SAP).
- 15.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 11.12. – NET, UQA.VI, ABNB, HWM, BZU.MI, STMN.SW, TKA.DE, CBK.DE – alle schon in tickers.txt). Gemeldet: TVK.TO, 1969.T, LTMC.MI, 2328.HK, XZO.
  Ausgelassen: 9201.T, HRMY (Sondereffekt-Muster). Hype-Liste: 8 Aktien (neu ORCL nach Zahlen 14.12., ABNB nach 2 Hochstufungen; MOD nicht, da Übernahme durch Samsung vereinbart). ApeWisdom/CNBC nicht abrufbar.
- 14.12.2026 (Aufpasser 23:13): Schnappschuss vom Fr 12.12. fehlt (data/verlauf: 11.12., dann 14.12.; Lauf Fr 22:37 UTC und Reserve Sa 0:07 UTC kamen nicht). Nicht nachholbar ("stand" schon 14.12.). schnappschuss.yml für Mo 14.12. vorsorglich von Hand gestartet → data/verlauf/2026-12-14.json da. Auftrag A25 für die Nachtschicht. Sonst alles ok (Aufgaben SUCCEEDED, Kurse/Grunddaten/News von heute, 5179/5180 mit Kurs, Dashboard 21:35, bewertung.py ok, keine Kurs-Alarme gesetzt).
- 14.12.2026 (Nachtschicht 21:41, Mo, 1 Hilfs-Agent): A24 erledigt (Gegenprüfung neue Felder + IFX.DE, siehe „Gegenprüfung“): keine Einheitenfehler; Grenze Insider „gekauft“ = Zuteilungen. Keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, 955 ausgefallen, split_verdacht 57, abstand_verdacht 223, klein_verdacht 7, kuerzel_verdacht 0. Daten: 5180 alle mit Kurs (14.12. 20:19 UTC), Grunddaten 14.12. 6:56 UTC, Kurse stündlich ohne Lücke. Screener-Neue 14.12. (2866.HK, 0977.HK, 8956.T, 7476.T, 0600.HK) haben Kurse; 7476.T bewertet, andere ohne Kursziel/Schätzung. Zahlen von Levins Aktien: keine bis 28.01. (SAP).
- 14.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 7.–11.12. alle schon in tickers.txt; VLRS zu klein, ca. 0,9 Mrd. €, ohne Gewinn). Gemeldet: 2276.HK, BGL.AX, 2142.HK, 6814.T, 2507.HK.
  Ausgelassen: 9201.T (Fluglinien-Muster), 1801.HK (2. Gesundheit nach Sektor-Grenze). Hype-Liste: 6 Aktien (neu VKTX, UAL, SPCX; erneuert ANT, AVGO, NVDA; Einträge 10.12. entfernt). Markt: S&P 500 −3,2 % in der Woche.
- 11.12.2026 (Chat, Levin: „dann mach das alles“): Info-Funktionen wie andere Aktien-Apps (Kurs-Chart, Dividende, Leerverkauf, Insider, Institutionen, kgv_branche; Watchlist mit Kaufkurs und Kurs-Alarm; Aufpasser meldet Kurs-Alarme) – keine Punkte. Langfassung im Archiv.
- 10.12.2026 (Chat): Zweig **vorschlag/zykliker-und-mitte** (wartet auf Levins Ja): Fluglinien (Branche Airlines, 32 Aktien) als Zykliker; faire Mitte/Spanne höchstens 2× Kursziel. Test: 21 Aktien −2 Punkte (nur Fluglinien), 13 verlieren Top-Bedingungen, 131 Mitten gedeckelt, Levins Aktien unverändert.
- 10.12.2026 (Chat): Rückblick-Test um **Momentum 12-1** erweitert (Levin: „einfach noch mal besser machen“): IC und Fünftel-Gruppen, 1 und 3 Monate, gleiche 800 Aktien. Nur Messung, keine Punkte. rueckblick.yml läuft jetzt auch bei Push auf rueckblick_trend.py. Ergebnis in data/rueckblick_trend.json.
- 07.12.2026 (Chat): Nachtschicht-Budget von 7 % auf 4 % pro Nacht (Levin: „dann mach das er weniger verbraucht“). Aufgabe „Nachtschicht Aktien“ neu und schlank geschrieben (2 Läufe, 1 Agent, Seite/Skills nur auf Auftrag). Erledigt A6 Teil 2 (0:41 gestrichen).
- 30.11.2026 15:45 (Chat): **Watchlist** ins Dashboard eingebaut (Levins Wunsch): Knopf „👁 Auf die Watchlist“ in jeder Detailansicht speichert Kurs, Punkte, Feinwert, faire Mitte, Abstand und Datum in data/users/<id>/watchlist/eintraege (nur Levin sieht es); neuer Reiter „Watchlist“ zeigt damals → jetzt. Neuer Datensatz datasets/watchlist (kind store). Seite live v39 (Kopie in dashboard/index.html am 30.11. 21:41 erneuert). Nichts davon gibt Punkte.

## Gegenprüfung mit dem Internet (Nachtschicht, reihum)
- ENR.DE: 31.12.2026 – Kurs Yahoo 139,96 € (30.12.) = aktien.guide 139,96 € (Kursziel-Tabelle, Stand 30.12.) → passt. Kursziel-Mittel Yahoo 190,07 € (28, 100–260) / aktien.guide 188,70 € (32, 101–273; aktien.guide/kursziel/Siemens-Energy-DE000ENER6Y0) → +0,7 %. Passt. Gewinn +1y Yahoo 9,03 €: keine Zweitquelle (FMP für .DE nicht im Abo, Seite marketscreener nicht abrufbar). Vorher 17.12.: Kursziel −0,8 % zu marketscreener.
- AVGO: 01.01.2027 – Kurs Yahoo 386,85 $ (Schluss 31.12.) = Twelve Data 386,85 $ (NASDAQ). Kursziel-Mittel Yahoo 504,28 $ (46, 350–690) = marketscreener 504,28 $ (50, 350–690, Stand 31.12.; marketscreener.com/quote/stock/BROADCOM-INC-42668543/consensus/) → passt (wohl gleiche Datenbasis). Gewinn +1y Yahoo 30,78 $: FMP nicht im Abo, nicht geprüft. Vorher 18.12.: −0,4 %.
- SAP: 22.12.2026 – Kurs Yahoo 200,45 $ / Twelve Data 200,53 $ (NYSE, 22.12. im Handel) → passt. Kursziel-Mittel Yahoo 283,75 $ (12) = investing.com 283,75 $ (12, 263–333 $, Analysten-Meldungen bis 04.12.; ng.investing.com/equities/sap-ag-ads-exch-consensus-estimates) → passt (wohl gleiche Datenbasis). FMP und Twelve-Data-Kursziele nicht im Abo.
- IFX.DE: 30.12.2026 – Kurs Yahoo 49,44 € (30.12.) / TipRanks 49,17 € (Schluss 29.12.) → passt. Kursziel-Mittel Yahoo 78,28 € (25 Analysten, 50–124) /
  TipRanks 79,20 € (11, letzte 3 Monate; tipranks.com/stocks/de%3Aifx/forecast) → −1,2 %; marketscreener 80,16 € (25, 50–124, nur Kopie vom 27.11.;
  uk.marketscreener.com/quote/stock/INFINEON-TECHNOLOGIES-AG-436299/consensus/) → −2,3 %. Passt. Gewinn +1y Yahoo 3,88 €: keine frische Zweitquelle
  (FMP/Twelve Data nicht im Abo, Seiten ohne EPS); am 14.12. +18 % über marketscreener, Grund „bereinigt“ (bekannte Grenze). Kein Abruffehler.
- NVDA: 19.12.2026 – Kurs 141,22 $ (Schluss 18.12.) = FMP 141,22 $. Kursziel-Median Yahoo 230 $ (58 Analysten) = FMP 230 $; Mittel Yahoo 232,07 $ / FMP 246,18 $ (+6 %, unter 10 %).
  Gewinn FY2028 (eps_+1y) Yahoo 16,62 $ / FMP 16,43 $ (−1 %). → passt. Quelle: Financial Modeling Prep (quote, price-target-consensus, financial-estimates).
- Als Nächstes: NVDA (zuletzt 19.12.), dann SAP (22.12.). Ältere Gegenprüfungen je Aktie sowie A18 (29.11.–01.12., HK-Währung) und A24 (14.12., neue Felder): im Archiv.

## Offene Aufträge von Levin (die Nachtschicht erledigt sie zuerst, danach ins Protokoll verschieben)

### A6 (15.11.2026, Nachtschicht): Aufgaben-Texte ändern – braucht Levins Freigabe im Chat
Die geplante Nachtschicht darf update_trigger nicht ausführen („Permission denied … Scheduled Task Write“). Darum offen:
1. „Meine Aktien aktualisieren“ (trig_01CkcqBfDNXG1orD3A9WFXB8), ein Aufruf, ganzer Text:
   - „rund 1.700“ → „rund 2.400“ (zwei Stellen); Reiter „So wird gerechnet (mit Trefferquote)“ nennen.
   - Erlaubte Datensätze: liste, aenderungen, meine, alle, trefferquote.
   - Schritt 1: auch datasets/trefferquote lesen (version).
   - Schritt 4: ist "stand" in data/trefferquote.json neuer als updated.at von datasets/trefferquote → data/trefferquote_zeilen.json als
     trefferquote.json hochladen; nie leere Liste; sonst nicht anfassen. (A3.3)
   - Wochenbericht: eine Zeile zur Trefferquote mit Hinweis „wenige Wochen sagen wenig; vor dem 15.11. rückwirkend“. (A3.4)
2. „Nachtschicht Aktien“ (trig_01S5nJRTnMwn8cKRnQR1DUfy): „DREI LÄUFE PRO NACHT“ → zwei Läufe (21:41 alles inkl. großer Aufgaben;
   3:41 alles, dazu US-Schluss, Termine, Zahlen-Check nach Zahlen von Levins Aktien); alle anderen Erwähnungen von 0:41 streichen. (A5.2)
Bis dahin: Trefferquote im Dashboard nur so aktuell wie der letzte Upload von Hand (15.11. abends).
Wer es mit Levin im Chat macht: danach diesen Auftrag löschen.

### A15 (Rest, 25.11.2026, vom Chef): Trefferquote frisch halten – Schritt 1 und 3 am 25.11. erledigt
Ab jetzt in jedem Lauf 3:41 (Teil von Schritt 1, ohne Agenten): ist "stand" in data/trefferquote.json neuer als updated.at von
datasets/trefferquote → data/trefferquote_zeilen.json (nie leer) mit Artifact publish asset true hochladen und datasets/trefferquote
(if_version) source.url + updated = {at, by: "Claude (Nachtschicht)"} setzen. (Ersetzt A6.1 Schritt 4, bis Levin A6 freigibt.)
Alte Datei nach Upload nicht löschen können (Löschen wurde am 25.11. nicht erlaubt) – liegen lassen, schadet nicht.

### A21 (06.12.2026, vom Chef): Dashboard schlanker – alle.json kleiner, Seite schneller
Warum: alle.json ist am 06.12. 6,75 MB groß (4213 Aktien × 54 Felder) und wächst jede Woche (+380 bewertet in 7 Tagen). Allein „warum“ (1,4 MB)
und „finanzen“ (1,2 MB) sind fast 40 %. Am Handy lädt die Seite das bei jedem Öffnen. Keine Regeländerung, nur die Form der Daten.
Schritte (Lauf 21:41, 1 Code-Agent mit eigener Arbeitskopie, 1 Prüf-Agent):
1. Messen: Seite lokal (Playwright, 390 px, CPU 4× gebremst) mit echter alle.json laden; Zeit bis die Liste steht notieren. Dateigröße notieren.
2. In dashboard/index.html nachsehen, welche Felder aus alle.json die Seite wirklich nutzt (auch Detailansicht, Watchlist, Filter, Überblick-Leiste).
   Auch Scout, News-Agenten und „Meine Aktien aktualisieren“ lesen alle.json (neu/alle.json lokal) – Felder, die sie brauchen, bleiben.
3. In bewertung.py beim Schreiben von alle.json (nicht liste.json, nicht meine.json) sparen: Kommazahlen sinnvoll runden (z. B. % auf 1, € auf 2 Stellen),
   leere Felder (null, "", []) weglassen, wenn die Seite damit klarkommt, Felder, die keiner nutzt, weglassen (z. B. je Zeile "stand", wenn es oben steht).
   Texte in „warum“/„finanzen“ nicht kürzen oder umformulieren.
4. Test: bewertung.py Fehlercode 0, "pruefung" leer; Punkte, Feinwert, faire Spanne, Abstand, top_bedingungen aller Aktien vorher/nachher gleich
   (nach Rundung); meine.json und liste.json unverändert; Seite lokal 1440/390 px hell/dunkel: Liste, Suche, Filter, Sortieren, NEU, 🔥, Detailansicht,
   Watchlist-Knopf, Überblick-Leiste gehen, 0 Konsolenfehler. Größe und Ladezeit vorher/nachher ins Protokoll.
Erfolg: alle.json mindestens 30 % kleiner, alles sichtbar wie vorher. Muss die Seite geändert werden: vorher Kopie in dashboard/index.html (Regeln 2e).
**Stand 06.12. 21:41:** Teil 1 auf main (6a73951, −4,5 %, ohne Seitenänderung). Mehr geht nur mit Seitenänderung. Nächster Schritt (1 Code-Agent + Seiten-Test):
„warum“ und „finanzen“ in eigene Datei (z. B. alle_texte.json, eigener Datensatz) auslagern, die die Seite erst beim Öffnen der Detailansicht lädt (gut −40 %);
prüfen, ob Scout/News-Agenten „warum“ aus alle.json brauchen (lokal neu/alle.json – dann dort behalten und nur den Dashboard-Datensatz trennen).
**Stand 07.12. 21:41: blockiert.** Datensätze lädt nur die Aufgabe „Meine Aktien aktualisieren“ hoch (3× je Börsentag, erlaubt: liste, aenderungen, meine, alle,
trefferquote). Ein neuer Datensatz alle_texte würde nie frisch. Erst Levins Ja im Chat, dann deren Text ergänzen (wie A6) – vorher nichts an Seite/Code ändern.

### A30 (Rest, 27.12.2026, vom Chef): datasets/alle frisch halten, bis Levin „Meine Aktien aktualisieren“ anpasst
Teil 1–3 erledigt 27.12. (3ba5549). Jeder Lauf 21:41: updated.at von datasets/alle älter als 24 h an einem Börsentag → bewertung.py mit leerem --alt
(aufgenommen kommt jetzt aus data/verlauf), neu/alle.json mit upload_asset hochladen, datasets/alle (ifVersion) source.url + updated setzen. Nichts leer hochladen.
**Stand 28.12.:** „Meine Aktien aktualisieren“ schreibt datasets/alle wieder selbst (v93, 28.12. 21:35). Prüfung bleibt; nach einer Woche ohne Eingriff löschen.

## Chef – Plan
### 30.12.2026 (Mi) – heute Nacht
Lage: alle Aufgaben SUCCEEDED, Kurse/Grunddaten/News/Schnappschuss aktuell, datasets alle/meine/liste vom 30.12. 13:33 (A30 greift nicht mehr ein). Seit So: BEPC, BEPC.TO gesperrt, 9 Screener-Neue 30.12.
1. A31: Gegenprüfung IFX.DE nachholen (liegt seit 22.12.). Erfolg: Zeile vom 30.12. mit Quelle.
2. A15 im Lauf 3:41: Trefferquote Stand 29.12. hochladen (fehlte). Erfolg: datasets/trefferquote v24.
Trefferquote (Stand 29.12.): 1 Monat seit 27.11.: 7–10 Punkte +7,0 % (72), 5–6 +3,3 %, 3–4 +3,0 %, unter 3 +2,2 %, alle +2,8 %; Top ja +1,9 % / nein +3,1 %. Wenige Wochen sagen wenig.
Stand Chef-Aufträge: A30 läuft (löschen ab 04.01., wenn bis dahin ohne Eingriff); A6, A21 Teil 2 und Zweig zykliker-und-mitte warten auf Levin.
### 27.12.2026 (So) – Plan für 1–2 Wochen
Lage: 5230 Aktien im Programm, 4245 bewertet, 984 ausgefallen; neu in 7 Tagen 28 (Screener), gesperrt 2 (IRDM, RWC.AX). Alle Aufgaben SUCCEEDED,
nur „Meine Aktien aktualisieren“ ohne last_run. Problem der Woche: datasets/alle seit 22.12. alt (Ursache: alte alle.json 8,36 MB nicht mehr lesbar).
1. A30: alle.json-Abhängigkeit lösen, „Alle Aktien“ wieder frisch (Lauf 21:41 heute). Erfolg: datasets/alle von heute.
2. Laufend: A15 Trefferquote (3:41), Gegenprüfung reihum IFX.DE. Jahreswechsel: Feiertage 31.12./01.01. stehen unter „Abläufe“.
3. Vor SAP-Zahlen 28.01.: nichts Neues nötig, Zahlen-Check läuft über config/zahlencheck.
Levin gefragt: (a) Text „Meine Aktien aktualisieren“ anpassen (A6 + alle ohne alt/alle.json + A21 Teil 2), (b) Zweig zykliker-und-mitte übernehmen.
Trefferquote (Stand 25.12.): 1 Monat seit 25.11.: 7–10 Punkte +9,0 % (61 Aktien), 5–6 +5,1 %, 3–4 +4,6 %, unter 3 +3,3 %, alle +4,2 %; Top ja +2,5 % / nein +4,7 %. 1 Woche: alle +1,3 %. Wenige Wochen sagen wenig.
Stand Chef-Aufträge: A23–A28 erledigt; A29 → A30; A21 Teil 2, A6 warten auf Levin.
### Frühere Pläne kurz: 23.12. A29 (Dashboard-Ausfall, eingegrenzt); 20.12. A27, A28 erledigt, Levin gefragt A6 + A21 Teil 2 (ohne Antwort); 16.12. A26 erledigt; 13.12. A23, A24 erledigt; 09.12. keine Aufträge; 06.12. A21 Teil 1, A22 erledigt; 22.11.–02.12. A7, A11–A20 erledigt.

## Bekannte Grenzen und offene Ideen
- Yahoo-Schätzungen sind oft „bereinigt“ (ohne Sonderkosten); andere Quellen nennen niedrigere Gewinne
  (z. B. Infineon). Analysten können optimistischer sein als die Firma (z. B. Siemens Energy 2027).
- Sonderkosten verzerren manchmal das Wachstum → Aktie fällt raus („Wachstum unplausibel“, z. B. Merck).
- Firmen ohne Gewinn (Quantencomputer) sind nicht bewertbar.
- Sehr hohe Abstände (z. B. TUI +342 %, bpost, CNX, Jazz): wenn Gewinn × faires KGV und DCF beide weit über dem
  Kursziel liegen, wird die Mitte sehr hoch. Oft steckt ein Sondereffekt im freien Cashflow (Kundenanzahlungen bei
  Reise- und Postfirmen). Idee für die Nachtschicht: Vorschlag mit Rückblick-Test (z. B. Mitte höchstens doppelt so
  hoch wie das Kursziel oder Cashflow-Rendite über 15 % als Sondereffekt behandeln).
- Rund 70 Londoner Investmentfonds (Investment Trusts aus dem FTSE 250, z. B. SMT.L, FCIT.L) haben kein Kursziel und
  werden nie bewertet. Idee: in tickers_gesperrt.txt verschieben (mit Levin klären, ob er sie sehen will).
- Fluglinien (24.11., AF.PA): nicht in ZYKLIKER, KGV oft 3–5, Cashflow mit Kundenanzahlungen → faire Mitte sehr hoch (AF.PA +705 %).
  Idee für den Chef: Fluglinien (Branche „Airlines“, 17 bewertet) als Zykliker zählen – Regeländerung, nur mit Levins Ja und Zweig.
- ML.PA (Michelin): Yahoo liefert seit dem 14.11. keine Gewinnschätzung und Börsenwert 0 → fällt raus (beobachten).
- HKD/CNY (A18, 30.11.): Faktor 1,18 ist zu nah an 1, um über forwardEps sicher zu erkennen, ob Schätzungen in CNY oder HKD stehen
  (schaetz_faktor). Bei 3 von 20 geprüften HK-Aktien CNY als HKD genommen (EPS 15 % zu niedrig, also eher zu schlechte Bewertung). Lösung braucht ein
  zweites Merkmal (z. B. finanz_waehrung CNY bei H-Aktien und Firmen mit Sitz in China). Nacht 3 (01.12.): Merkmal „forwardEps = Schätzung +1y“ taugt NICHT
  (meist Kurswährung, auch bei .TO mit USD-Bericht). Fehlerquote ~10 % (3 von ~29), Fehler macht die Bewertung eher zu schlecht, nicht zu gut. Ohne neue Idee so lassen.
- Noch „Währung unklar“: SHC.L, ABB.ST, EQT.ST, HEXA-B.ST (forwardEps passt zu keiner Umrechnung, Abweichung 25–60 %).
- Insider „gekauft“ 6 Monate (Yahoo) enthält Zuteilungen und Optionsausübungen, keine reinen Börsenkäufe (A24, 14.12.). Institutionen-Anteil kann über 100 % liegen (Doppelzählung).
- Ideen: Rückblick-Test der Trend-Regeln mit Kursdaten; Kurs-Gegenprüfung mit Twelve Data; Hinweis, wenn
  Analystenschätzung deutlich über dem Firmenausblick liegt.

## Regeln für die Nachtschicht
- Darf ohne Rückfrage: Datenfehler und Abstürze beheben, Prüfungen ergänzen, Texte/Erklärungen verbessern,
  neue Aktien aufnehmen (seit 15.11. ohne Obergrenze, Levins Wünsche vom 14./15.11.2026; Regeln in der Aufgabe, Schritt 2b). Vor jedem Push: `bewertung.py` mit aktuellen Daten laufen
  lassen (Fehlercode 0, "pruefung" leer oder erklärt) und mit dem Stand vorher vergleichen.
- Darf NICHT ohne Levins Ja: Punkte-Regeln, Gewichte, faire-Spanne-Methode oder Top-Bedingungen ändern;
  Depots wieder starten; Aktien in „Meine Aktien“ aufnehmen oder entfernen. Solche Ideen nur vorschlagen.
- Jede Änderung hier im Protokoll eintragen. Keine Zahlen erfinden.
- Seit 14.11.2026 (Levins Wunsch): jede Nacht Verbesserungen der Arbeitsweise (mit Test vorher/nachher);
  seit 15.11. („jeden Tag die Sachen verbessern“, „immer so viel machen, wie er findet“): keine feste Obergrenze
  mehr für Verbesserungen und neue Aktien – alles, was sich sauber prüfen lässt; höchstens 2 Regel-Vorschläge je Bericht.
  Regeländerungen (Punkte, Gewichte, faire Spanne, Top-Bedingungen) nur auf Zweig `vorschlag/<name>` mit
  Rückblick-Test vorbereiten und nach Levins Ja übernehmen. „zurück“ von Levin = git revert.
- Seit 15.11.2026 (Levins Ja): die Dashboard-Seite darf jede Nacht verbessert werden (schöner, übersichtlicher,
  vor allem am PC) – immer mit lokalem Test (PC und Handy), keine Funktion entfernen, im Bericht sagen, was neu ist;
  „zurück“ von Levin = vorherige Version von files/index.html wiederherstellen (vorher Kopie im Repository unter
  dashboard/index.html ablegen und mit committen).
- Seit 15.11.2026 (Levin: „noch mehr Agenten, das soll richtig gut sein“, „die Hälfte meiner wöchentlichen Tokens“): Team mit vielen
  Agenten und tiefes Arbeiten – heute durch das BUDGET NACHTSCHICHT unten begrenzt. Weiter gilt: Code- und Seiten-Agenten
  mit eigener Arbeitskopie, nur die Leitung pusht. Voller Wortlaut in NOTIZEN_ARCHIV.md.
- Grenze (Levin, 15.11.2026): alle Aufgaben zusammen höchstens **75 % von Levins Wochenlimit** (neu jeden Mittwoch).
  Den Zähler sieht nur Levin (Einstellungen → Nutzung). Er schreibt die Zahl in den Chat, sie wird hier eingetragen.
  Ab 60 %: Sparmodus wie unten. Ab 75 %: Nachtschicht nur noch Schritt 1 (Prüfen), keine Agenten, bis Mittwoch.
- **BUDGET NACHTSCHICHT (Levin, 07.12.2026: „dann mach das er weniger verbraucht“; vorher 7 %, davor 10 %): etwa 4 % von Levins Wochenlimit pro Nacht** (beide Läufe zusammen).
  Gilt vor allem anderen und ersetzt ältere Angaben („Hälfte der Wochen-Tokens“, „noch mehr Agenten“, „keine feste Obergrenze“, 7 %).
  • Lauf 21:41 macht die Arbeit: höchstens 1 Agent, nur der wichtigste offene Auftrag ODER 1 Verbesserung. Rest bleibt für die nächste Nacht. Ziel: nach etwa 20 Minuten fertig.
  • Lauf 3:41 nur Schritt 1 (Prüfen), ohne Agenten, etwa 10 Minuten. Ist alles in Ordnung: sofort aufhören, eine Zeile. Ausnahme: Zahlen-Check nach Zahlen von Levins Aktien (1 Agent).
  • Dashboard-Seite nur ändern, wenn ein Auftrag es verlangt (nicht mehr jede Nacht). Skills nur auf Auftrag.
  • Prüf-Agent am Schluss nur, wenn Code geändert wurde. Neue Aktien: nur prüfen, ob screener.py-Kürzel Daten bekommen.
  • Große Dateien nur mit Python auswerten. NOTIZEN.md: altes Protokoll nicht komplett lesen, nur die letzten 2 Tage.
  • Levin schickt ab und zu seine Zahl; liegt eine Nacht klar über 4 %, weiter kürzen.
- Höchstens ein Skill pro Nacht (propose_skills, sonst skills/<name>/SKILL.md), nur wenn er wirklich hilft.

## Skills
- (noch keine von der Nachtschicht vorgeschlagen; 14.11.: bewusst keiner, A1 hatte Vorrang)
- 15.11.: keiner (kein Werkzeug propose_skills; für die NVIDIA-Zahlen am 17.11. gibt es schon equity-research:earnings-preview).
