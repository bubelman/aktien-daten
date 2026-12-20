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
- 13.12.2026 (Nachtschicht 21:41, So, ohne Agenten): A23 erledigt (31eb9bf): dashboard/index.html = Live-Seite v59 (102864 Zeichen, gleicher Hash; Chart, „Mehr Zahlen“, Kurs-Alarm drin). Keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, 950 ausgefallen, split_verdacht 57, abstand_verdacht 227, klein_verdacht 7, kuerzel_verdacht 0. Daten: 5175 alle mit Kurs (12.12. 20:49 UTC), Grunddaten 12.12. 4:31 UTC; Wochenende, keine Lücke. Screener 13.12.: 0 neue. Zahlen von Levins Aktien: keine bis 28.01. (SAP).
- 12.12.2026 (Nachtschicht 21:41, Sa, ohne Agenten): keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, 951 ausgefallen, split_verdacht 57, abstand_verdacht 227, klein_verdacht 7, kuerzel_verdacht 1 (BNT.TO). Daten: 5176 alle mit Kurs (12.12. 11:42 UTC), Grunddaten 12.12. 4:31 UTC; Fr 11.12. Kurse stündlich ohne Lücke. Gesperrt: BNT.TO (Brookfield Wealth Solutions, Umbau mit Brookfield Corp., Handel ausgesetzt 03.12., NYSE-Delisting 14.12. laut Form 25; BN.TO hat weiter Kurse). Screener-Neue 12.12. (TRLN, SYSR.ST, BBNX, FRNM, SWIM, INN) haben Kurse; TRLN ohne Kursziel, BBNX/FRNM/INN Gewinn nicht positiv. Levins Aktien: keine Zahlen bis 19.12. (SAP 28.01., IFX 03.02., ENR 11.02., NVDA 24.02., AVGO 03.03.; ANT ohne Termin). A6, A21 warten auf Levin.
- 12.12.2026 (Nachtschicht 3:41, Sa, ohne Agenten): keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, 949 ausgefallen, split_verdacht 59, abstand_verdacht 228, klein_verdacht 7. Daten: 5172 alle mit Kurs (11.12. 21:20 UTC), Grunddaten 11.12. 6:17 UTC, Kurse stündlich ohne Lücke. Gesperrt: SMDS (DS Smith, Übernahme durch International Paper schon 31.01.2025 – Screener-Neuer vom 11.12. ohne Umsatz/Schätzung), SPI.L (Spire Healthcare, Übernahme wird abgewickelt, Kurs fest 250p). BNT.TO weiter ohne Kurs seit 03.12. (Brookfield-Umbau, Delisting nicht belegt) – Lauf 21:41 klären. A15: Trefferquote Stand 11.12. hochgeladen (/_blob/90fc5035…, datasets/trefferquote v15). Lauf 21:41 am 11.12. hat keinen Eintrag hinterlassen. Keine Zahlen von Levins Aktien am Vorabend.
- 11.12.2026 (Chat, Levin: „dann mach das alles“): Funktionen wie andere Aktien-Apps – alles nur Info, keine Punkte:
  • fetch.py: Feld „wochen“ (1 Jahr, jeder 5. Handelstag, Promille vom aktuellen Kurs) für den Kurs-Chart; dividende_5j_pct, ausschuettung, ex_dividende, leerverkauf_anteil, insider_anteil, institutionen_anteil; insider_6m (nur USA, 1×/Woche, max. 600 Abrufe je Lauf).
  • bewertung.py: reicht die Felder durch (wochen, dividende_5j_pct, ausschuettung_pct, ex_dividende, leerverkauf_pct, insider_pct, institutionen_pct, insider_netto_6m) und rechnet kgv_branche (Median-KGV der Branche, ab 5 Aktien). Test: alle alten Felder unverändert.
  • Dashboard (files/index.html v59): Detailansicht mit Kurs-Chart (Tooltip, faire Mitte gestrichelt) und Abschnitt „Mehr Zahlen“; Watchlist mit Kaufkurs/Stück → „Mein Gewinn“ und Kurs-Alarm (unter/über €), Formular unter der Tabelle; Titel jetzt als Drawing (behebt stray_write bei al-titel). check: passed.
  • Aufpasser prüft seit 11.12. die Kurs-Alarme (Schritt 1b) und meldet sie.
  • dashboard/index.html im Repo ist älter als die Live-Seite – nächste Nachtschicht bitte Kopie erneuern.
- 11.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 10.12. alle schon in tickers.txt; GMEXICOB.MX nicht an großer Börse, LAR zu klein/ohne Gewinn). Gemeldet: 2698.HK, 1681.HK, 2096.HK, 1316.HK, JOYY.
  Ausgelassen: 9201.T, CPA (Fluglinien-/Sondereffekt-Muster, Gewinn-Wert 439 € bei Kurs 136 €), SPM.MI (Fusion mit Subsea7 zu Saipem7 steht an, Zahlen im Umbruch). Hype-Liste: 10 Aktien (neu ANT, AVGO, NVDA über AltIndex/Reddit, Benzinga, StockTitan; CHTR, PANW, AKAM entfernt wegen Höchstzahl 10). CNBC nicht abrufbar.
- 11.12.2026 (Nachtschicht 3:41, Fr, ohne Agenten): keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, 944 ausgefallen, split_verdacht 58, abstand_verdacht 222, klein_verdacht 7, kuerzel_verdacht 1 (BNT.TO: kein Kurs seit 03.12., 5 Börsentage – Lauf 21:41 klären). Daten: 5168 alle mit Kurs (21:24 UTC), Grunddaten 10.12. 5:03 UTC, Kurse stündlich ohne Lücke. Keine Zahlen von Levins Aktien am Vorabend (AVGO war 09.12.).
- 10.12.2026 (Nachtschicht 21:41, Do, ohne Agenten): keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, 945 ausgefallen, split_verdacht 56, abstand_verdacht 220, klein_verdacht 7, kuerzel_verdacht 2 (BNT.TO beobachten; NG.TO). Gesperrt: NG.TO (Novagold verlässt TSX, NG an NYSE American bleibt). Daten: 5169 alle mit Kurs (20:28 UTC), Grunddaten 10.12. 5:03 UTC, Kurse stündlich ohne Lücke. Screener-Neue 10.12. (8279.HK, 2145.HK, GLIBK, COSH.OL, 3046.T, 2128.HK) haben Daten (8279.HK, GLIBK ohne Kursziel). Levins Aktien: ENR.DE 7, AVGO 5, SAP 5, NVDA 4, IFX.DE 4 Punkte, ANT nicht bewertet (KGV 232). Keine Zahlen in den nächsten 7 Tagen gefunden. Offene Aufträge: A6, A21 warten auf Levin.
- 10.12.2026 (Chat): Zweig **vorschlag/zykliker-und-mitte** (wartet auf Levins Ja): Fluglinien (Branche Airlines, 32 Aktien) als Zykliker; faire Mitte/Spanne höchstens 2× Kursziel. Test: 21 Aktien −2 Punkte (nur Fluglinien), 13 verlieren Top-Bedingungen, 131 Mitten gedeckelt, Levins Aktien unverändert.
- 10.12.2026 (Chat): Rückblick-Test um **Momentum 12-1** erweitert (Levin: „einfach noch mal besser machen“): IC und Fünftel-Gruppen, 1 und 3 Monate, gleiche 800 Aktien. Nur Messung, keine Punkte. rueckblick.yml läuft jetzt auch bei Push auf rueckblick_trend.py. Ergebnis in data/rueckblick_trend.json.
- 10.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 1.–9.12. alle schon in tickers.txt; KRT zu klein). Gemeldet: FRSH, UTDI.DE, ASIC, ADMA, SEI.
  Ausgelassen: RRL.AX, DNO.OL, 9201.T, EZJ.L (Sondereffekt-Muster). Hype-Liste: 10 Aktien (neu MBX, AVAV, CHWY, NAVN, RBLX, AKAM, NTSK; MOD erneuert: Samsung-Übernahme 267,35 $; Einträge 7.12. und OKTA, SAIL entfernt wegen Höchstzahl 10). Yahoo Trending/ApeWisdom nicht abrufbar.
- 10.12.2026 (Nachtschicht 3:41, Do, 1 Agent für Zahlen-Check): keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, 942 ausgefallen, split_verdacht 48, abstand_verdacht 215, klein_verdacht 7, kuerzel_verdacht 1 (BNT.TO: kein Kurs seit 03.12., Brookfield-Umbau, Delisting nicht belegt → beobachten). Gesperrt: AES (Übernahme GIP/EQT), ATH.TO (Übernahme Cenovus 03.12.). Daten: 5165 alle mit Kurs (Stand 09.12. 21:20 UTC), Grunddaten 09.12. 6:46 UTC. Screener-Neue 09.12. haben Daten (NG ohne Kursziel). A15: Trefferquote Stand 09.12. hochgeladen (/_blob/39d192b5…, datasets/trefferquote v14). AVGO Q4: Umsatz 35,44 Mrd. $ (Erw. 34,88), EPS 3,91 $ (Erw. 3,83), KI 22,3 Mrd. $, Ausblick Q1 38,7 Mrd. $, Dividende 0,72 $ (8-K sec.gov/Archives/edgar/data/0001730168/000173016826000089/); im Programm noch 5 Punkte (Grunddaten vor den Zahlen). NVDA 10-Q am 09.12. eingereicht (sec.gov/Archives/edgar/data/1045810/000104581026000101/).
- 09.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 8.12. alle schon in tickers.txt; Mersen MRN.PA fehlt, aber Börsenwert ca. 0,9 Mrd. € laut stockopedia). Gemeldet: PDD (9 statt 7 Punkte), NUE, 0340.HK, 2076.HK, 0999.HK.
  Ausgelassen: RRL.AX, 9201.T, HRMY, EZJ.L (Sondereffekt-Muster), KTB (wie 27.11.). Hype-Liste: 10 Aktien (neu CHTR, OKTA, SAIL, PANW; DOCU entfernt). ApeWisdom/CNBC nicht abrufbar.
- 08.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 30.11.–7.12. alle schon in tickers.txt). Gemeldet: 3939.HK, SDE.TO, PDI.AX, 4194.T, 8795.T.
  Ausgelassen: RRL.AX, 9201.T, HRMY, EZJ.L (Sondereffekt-Muster), KTB (wie 27.11.). Hype-Liste: 7 Aktien (neu MOD, SLS; Einträge 4.12. entfernt). ApeWisdom nicht abrufbar.
- 09.12.2026 (Nachtschicht 3:41, Mi, ohne Agenten): nur Prüfung, keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer, 939 ausgefallen (keine neue unplausible Aktie seit Schnappschuss 08.12.), split_verdacht 55, abstand_verdacht 219, klein_verdacht 7. Daten: 5159 alle mit Kurs (Stand 08.12. 21:20 UTC), Grunddaten 08.12. 6:30 UTC. Screener-Neue 08.12. (CRTO, REF, BNZ.AX, 2595.HK, 0116.HK) haben Daten. A15: Trefferquote Stand 08.12. hochgeladen (/_blob/72258a3b…, datasets/trefferquote v13). Zahlen: AVGO heute 09.12. abends → Zahlen-Check 10.12. 3:41.
- 08.12.2026 (Nachtschicht 3:41, Di, ohne Agenten): nur Prüfung, keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer, 936 ausgefallen, split_verdacht 53, abstand_verdacht 217, klein_verdacht 6. Daten: 5154 alle mit Kurs (Stand 07.12. 21:21 UTC), Grunddaten 07.12. 4:59 UTC. A15: Trefferquote Stand 07.12. hochgeladen (/_blob/2c79a5e6…, datasets/trefferquote v12). Zahlen: AVGO 09.12.
- 07.12.2026 (Nachtschicht 21:41, Mo, ohne Agenten): nur Prüfung, keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer, 4217 bewertet, 936 ausgefallen, split_verdacht 53, abstand_verdacht 217, klein_verdacht 6. Daten: 5153 von 5154 mit Kurs (Stand 20:25 UTC), Kurse Mo stündlich 5–20 UTC, Grunddaten 07.12. 4:59 UTC. Neue Screener-Kürzel AFG.OL, 2737.T, 2154.T, 0038.HK haben Daten (2737.T ohne Kursziel). A21 Teil 2 blockiert (neuer Datensatz braucht Text-Änderung an „Meine Aktien aktualisieren“ → Levin gefragt). Zahlen: AVGO 09.12.
- 07.12.2026 (Chat): Nachtschicht-Budget von 7 % auf 4 % pro Nacht (Levin: „dann mach das er weniger verbraucht“). Aufgabe „Nachtschicht Aktien“ neu und schlank geschrieben (2 Läufe, 1 Agent, Seite/Skills nur auf Auftrag). Erledigt A6 Teil 2 (0:41 gestrichen).
- 07.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 30.11.–4.12. alle schon in tickers.txt). Gemeldet: 9858.HK, CEU.TO, 4203.T, AMRQ.L, SONO.
  Ausgelassen: RRL.AX, 9201.T, EZJ.L (Sondereffekt-Muster), KTB (wie 27.11.). Hype-Liste: 10 Aktien (neu FTNT, SMMT, DOCU, THEON.AS; erneuert S; Einträge 2./3.12. und CRWD, SAIL, MSTR, NVDA entfernt). ApeWisdom/AltIndex nicht abrufbar.
- 07.12.2026 (Nachtschicht 3:41, Mo, ohne Agenten): nur Prüfung, keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer, 4213 bewertet,
  936 ausgefallen (415 Gewinn nicht positiv, 291 kein Kursziel, 40 ohne Schätzung), split_verdacht 43, abstand_verdacht 212, klein_verdacht 6. Daten: 5150 = tickers.txt, alle mit Kurs
  (5149 Stand 04.12., 1 Stand 03.12.; Wochenende), Grunddaten 06.12. 6:33 UTC. Trefferquote Stand 04.12. schon hochgeladen (A15: nichts zu tun).
  Gegenprüfung NVDA: Kursziel-Mittel 239,11 $ / Median 235 $ = stockanalysis.com (63 Analysten, Stand 04.12.), Gewinn nächstes Jahr 16,61 $ = Yahoo 16,61 $ (evtl. gleiche Datenbasis S&P).
  Hinweis für alle Läufe: --meine braucht eine Datei mit einem Kürzel pro Zeile (JSON-Liste geht nicht: dann fällt SAP als „doppelt“ raus).
  Levins Aktien: ENR.DE 8, NVDA 5, AVGO 5, IFX.DE 5, SAP 4 Punkte, ANT nicht bewertet (KGV 253). Keine Zahlen am Vorabend, heute keine Termine (AVGO und NVDA-10-Q-Frist 09.12. → Check Do 10.12. 3:41).
- 06.12.2026 (Nachtschicht 21:41, So, 2 Agenten: A21-Code, Prüf-Agent): **A22 erledigt** (834f402): trefferquote.json hat neu "wochen" (je volle Woche Fr→Fr, echte Schnappschüsse ab 20.11.;
  Gruppen, Top ja/nein, alle; Splits wie A20, Ausreißer nicht gezählt) und "wochen_zusammen". Stand: 2 Wochen, 7–10 Punkte 2 von 2 besser als alle (20.→27.11.: +6,0 % / 41 Aktien vs. +4,8 %;
  27.11.→04.12.: +3,9 % vs. +1,6 %), Top ja 0 von 2 besser als nein. Alte Felder und trefferquote_zeilen.json gleich, Woche 1 von Hand und vom Prüf-Agenten nachgerechnet.
  **A21 Teil 1** (6a73951): alle.json 6,75 → 6,45 MB (−4,5 %; im Betrieb eher −3,3 %), Ladezeit 390 px/CPU 4× 993 → 906 ms. Weggelassen: bewertet, rang, hinweis_abstand, leeres haken/aufgenommen,
  nachrichten_pkt 0; operative_marge_pct ganz, dividende_pct 1 Stelle (wie angezeigt). Test: Punkte/Feinwert/faire Spanne/Abstand/Top/warum/finanzen aller 4213 gleich, liste/meine gleich, Seite 1440/390 px pixelgleich, 0 Konsolenfehler.
  30 % gehen nur mit Seitenänderung (Feldnamen 44 %, warum/finanzen 40 % der Datei) → Rest von A21 offen. **FII gesperrt** (Fonds, a91cb62). Prüf-Agent: keine Funde.
  Prüfung: Fehlercode 0, "pruefung" leer, 4213 bewertet, 937 ausgefallen, split_verdacht 43, abstand_verdacht 212, klein_verdacht 6. Daten: 5151 alle mit Kurs (5150 Stand 04.12.), Grunddaten 06.12. 6:33 UTC.
  Levins Aktien: ENR.DE 8, NVDA 5, AVGO 5, IFX.DE 5, SAP 4 Punkte, ANT nicht bewertet. Nächste Zahlen: AVGO 09.12. abends (fool.com/investing/2026/12/02/what-to-watch-when-broadcom-reports-on-dec-9) → Check Do 10.12. 3:41.
- 06.12.2026 (Nachtschicht 3:41, So, ohne Agenten): nur Prüfung, keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer, 4211 bewertet,
  935 ausgefallen (414 Gewinn nicht positiv, 290 kein Kursziel, 41 ohne Schätzung), split_verdacht 43, abstand_verdacht 214, klein_verdacht 6 (WZR.AX weg). Daten: 5147 = tickers.txt, alle mit Kurs
  (5146 Stand 04.12., 1 Stand 03.12.; Wochenende), Grunddaten 05.12. 5:30 UTC. Kein Kurssprung > 30 %. Trefferquote Stand 04.12. schon hochgeladen (A15: nichts zu tun). universum.yml gestartet (Sonntag).
  Gegenprüfung SAP: Kursziel-Mittel 285 $ (12 Analysten), Kurs 204,46 $ = investing.com (ng.investing.com/equities/sap-ag-ads-exch-consensus-estimates, Stand 04.12.).
  Levins Aktien: ENR.DE 8, NVDA 5, AVGO 5, IFX.DE 5, SAP 4 Punkte, ANT nicht bewertet (KGV 253). Keine Zahlen am Vorabend, heute Sonntag keine Termine (AVGO 09.12. → Check Do 10.12. 3:41).
- 05.12.2026 (Nachtschicht 21:41, Sa, ohne Agenten): **Neue Prüfung „klein_verdacht“** in bericht.json (bewertete Aktien mit Börsenwert unter 0,3 Mrd. €, nur Hinweis, keine Punkte).
  Heute 7: WZR.AX 40, ONTEX.BR 100, BPOST.BR 162, NUS 172, VRRM 191, VTY.L 227, JACK 255 Mio. €. **WZR.AX entfernt und gesperrt** (Wisr, Börsenwert ca. 53 Mio. AUD laut stockopedia/stockanalysis, Yahoo-Daten unstimmig:
  eps_forward 0,009 vs. +1y 0,90 AUD → hatte 5 Punkte). Test: alle.json vorher/nachher gleich (WZR.AX fällt erst mit den nächsten Grunddaten weg), Fehlercode 0, "pruefung" leer, 4212 bewertet,
  935 ausgefallen (414 Gewinn nicht positiv, 290 kein Kursziel), split_verdacht 43, abstand_verdacht 215, kuerzel_verdacht leer. Daten: 5148 Aktien alle mit Kurs (5142 Stand 04.12.), Grunddaten 05.12. 5:30 UTC; Screener 05.12. +9, alle mit Daten, 5 bewertet.
  Auffällig (echte Kursstürze, keine Datenfehler): VRRM 1,36 $ (52-W-Hoch 23 $), GTM 3,24 $. **NVDA:** 10-Q verspätet (Form 12b-25), Firma meldet Schwächen in den Finanzkontrollen wegen der Huang-Untersuchung; neue Frist 09.12.
  (techcrunch.com/2026/12/04/in-new-sec-filing-nvidia-faults-its-own-bosses-as-huang-probe-continues/). Gegenprüfung SAP-Kursziel nicht möglich (WebFetch im unbeaufsichtigten Lauf nicht freigegeben).
  Levins Aktien: ENR.DE 8, NVDA 5, AVGO 5, IFX.DE 5, SAP 4 Punkte, ANT nicht bewertet (KGV 253). Nächste Zahlen: AVGO 09.12. abends → Zahlen-Check Do 10.12. 3:41.
- 05.12.2026 (Nachtschicht 3:41, Sa, ohne Agenten): nur Prüfung, keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer, 4208 bewertet,
  930 ausgefallen (408 Gewinn nicht positiv, 289 kein Kursziel, 42 ohne Schätzung), split_verdacht 42, abstand_verdacht 218. Daten: 5139 = tickers.txt, alle mit Kurs (5134 Stand 04.12., 5 Stand 03.12.),
  Grunddaten 04.12. 4:58 UTC, Schnappschuss 04.12. da. **A15:** trefferquote.json (Stand 04.12., 26 Zeilen) hochgeladen (/_blob/94eba811…), datasets/trefferquote Version 11.
  Kurssprung > 30 %: nur SPWR +58 % (2,28 → 3,60 $, nicht bewertet). US-Schluss da: NVDA 138,81 $ (−7,8 %), AVGO 317,18 $ (−7,8 %) = Twelve Data.
  Levins Aktien: ENR.DE 8, NVDA 5, AVGO 5, IFX.DE 5, SAP 4 Punkte, ANT nicht bewertet. Keine Zahlen am Vorabend, heute Samstag keine Termine (AVGO 09.12. → Check Do 10.12. 3:41).
- 04.12.2026 (Nachtschicht 21:41, Fr, ohne Agenten): nur Prüfung, keine Code- oder Seitenänderung (nichts sauber Prüfbares offen, Budget). bewertung.py Fehlercode 0, "pruefung" leer,
  kuerzel_verdacht leer, 4208 bewertet, 930 ausgefallen (408 Gewinn nicht positiv, 289 kein Kursziel, 116 Wachstum), split_verdacht 42, abstand_verdacht 219. Daten: 5139 = tickers.txt, alle mit Kurs
  (5134 Stand 04.12., 5 Stand 03.12.), Grunddaten 04.12. 4:58 UTC, stündliche Kurse bis 20:25 UTC. **Screener ist durch**: Lauf 04.12. nur noch 11 Kandidaten (data/screener.json kandidaten_gesamt 11),
  ab jetzt nur noch einzelne Neue. Kein Kurssprung > 30 %. **Chip-Ausverkauf 04.12.**: NVDA −8 % (Bericht, Nvidia verpasse die 10-Q-Frist 04.12., forbes.com/sites/antoniopequenoiv/2026/12/04/major-tech-stocks-tumble-amid-nvidia-filing-delay-and-poor-jobs-report/),
  AVGO −8 %, dazu Bericht über stockendes OpenAI-Wachstum und US-Arbeitsmarkt −6000 Stellen. Levins Aktien: ENR.DE 8, NVDA 5, AVGO 5 (vorher 7, Kurs −8 %), IFX.DE 5 (vorher 4), SAP 4 Punkte, ANT nicht bewertet (KGV 245).
  Nächste Zahlen: AVGO 09.12. abends → Zahlen-Check Do 10.12. 3:41.
- 04.12.2026 (Nachtschicht 3:41, Fr, ohne Agenten): **BOW entfernt und gesperrt** (Bowhead Specialty, Übernahme durch American Family abgeschlossen; beinsure.com, insurancejournal.com
  in tickers_gesperrt.txt; Kurs nur bis 30.11.; war nicht bewertet, alle.json vorher/nachher gleich). **A15:** trefferquote.json (Stand 03.12., 26 Zeilen) hochgeladen (/_blob/63a95ecf…),
  datasets/trefferquote Version 10. Schnappschuss 03.12. kam pünktlich (daten_stand 21:20 UTC, A19 wirkt). Prüfung: Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer, 4204 bewertet,
  924 ausgefallen (405 Gewinn nicht positiv, 290 Kursziel, 115 Wachstum), split_verdacht 34, abstand_verdacht 206. Daten: 5128 Aktien, alle mit Kurs 03.12. bis auf 4; Screener 03.12. +150, alle mit Grunddaten, 91 bewertet.
  Kein Kurssprung > 30 %. US-Schluss da: NVDA 150,57 $, AVGO 344,08 $ = Twelve Data. Levins Aktien: ENR.DE 8, AVGO 7, NVDA 5, IFX.DE 4, SAP 4 Punkte, ANT nicht bewertet. Keine Zahlen am Vorabend, heute keine Termine (AVGO 09.12.).
- 03.12.2026 (Nachtschicht 21:41, Do, 1 Recherche-Agent): **6 Übernahmen entfernt und gesperrt**: VAL (Transocean, 01.12.), TECH (Merck KGaA), DSGR (Going-Private 01.12.),
  PSNL (Tempus), VAU.AX (Genesis Minerals, ASX-Delisting 27.11.), JWEL.TO (Kirin); Quellen in tickers_gesperrt.txt. Ohne frischen Kurs, nichts gefunden: BNT.TO, ZIPDC.AX, BBBY, ACT.DE, 1440.HK (beobachten).
  Test: 4116 → 4112 bewertet (VAL, TECH, DSGR, VAU.AX), keine Punkte/fairen Mitten sonst geändert, Feinwert max ±0,1. Prüfung: Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer,
  868 ausgefallen (384 ohne Gewinn, 258 ohne Kursziel), split_verdacht 33, abstand_verdacht 200. Daten: 4985 Aktien, 4974 mit Kurs 03.12., Grunddaten 03.12. 5:10 UTC; kein Screener-Zuwachs seit 02.12.
  Kein Kurssprung > 30 % bei bewerteten Aktien. Levins Aktien: ENR.DE 8 (vorher 6), AVGO 7, NVDA 5 (News negativ: Kongress befragt Huang), IFX.DE 4, SAP 4 Punkte, ANT nicht bewertet (KGV 240).
  Nächste Zahlen: AVGO 09.12. abends → Zahlen-Check Do 10.12. 3:41. Keine Code- oder Seitenänderung (Budget, nichts sauber Prüfbares offen).
- 03.12.2026 (Nachtschicht 3:41, Do, ohne Agenten): **Schnappschuss 02.12. nachgeholt** – der Lauf um 19:20 UTC lief noch mit der alten Schleife (vor A19), die Reserve 0:07 UTC kam nicht
  → schnappschuss.yml um 2:43 UTC von Hand gestartet; 2026-12-02.json jetzt mit Schlusskursen (daten_stand 22:23 UTC = 17:23 New York), 4117 Aktien. **A15:** trefferquote.json (Stand 02.12., 26 Zeilen)
  hochgeladen (/_blob/83ec9873…), datasets/trefferquote Version 9. **DV und HZO entfernt und gesperrt** (7c281ac; DV: Nielsen-Übernahme abgeschlossen 30.11., HZO: Safe Harbor/Blackstone, NYSE-Handel
  eingestellt; Quellen sec.gov in tickers_gesperrt.txt). Test: 4117 → 4115 bewertet, sonst keine Punkte/fairen Mitten geändert. Prüfung: Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer,
  split_verdacht 35, abstand_verdacht 199. Daten: 4987 Aktien, 4975 mit Kurs 02.12. (US-Schluss da: NVDA 151,72 $, AVGO 340,36 $ = Twelve Data); AES, TECH, VAL, BBBY, ACT.DE u. a. 01.12. (beobachten).
  Kurssprung > 30 %: **THEON.AS +44 %** echt: Safran in exklusiven Gesprächen über Mehrheit zu ca. 47 € je Aktie (nltimes.nl/2026/12/02/french-group-safran-talks-acquire-majority-stake-dutch-listed-theon) → bei Abschluss sperren.
  Levins Aktien: AVGO 7, ENR.DE 6, NVDA 5, IFX.DE 4, SAP 4 Punkte, ANT nicht bewertet (KGV 224). Keine Zahlen am Vorabend, heute keine Termine (AVGO 09.12.).
- 02.12.2026 (Nachtschicht 21:41, Mi, 2 Agenten: A20-Code, Prüf-Agent): **A19 erledigt** (Commits 1c24bf3 + Nachbesserung): schnappschuss.py schreibt nur mit Kursen
  von 16–18 Uhr New York (nach US-Schluss, vor Asien; neues Feld daten_stand); gibt es die Datei schon aus Schlusskursen → sauber aufhören. Notlösung: Kurse aus dem
  US-Handel nur, wenn es in NY schon nach 17 Uhr ist. Neue Auslöser: kurse-schleife.yml startet schnappschuss.yml nach dem letzten Abruf; Reserve-cron 0:07 UTC Di–Sa.
  Anlass: GitHub startete den 22:37-Lauf am 02.12. erst 17:48 UTC → 2026-12-02.json mit Tageskursen (ohne daten_stand, wird heute Abend ersetzt).
  Grenze: schlägt der Abruf 21:17 UTC fehl, behält der Tag die Kurse vom letzten Abruf im US-Handel. **A20 erledigt** (61a7ca6): Splits (split_datum/split_faktor,
  Faktor ≥ 1,5 oder ≤ 0,67) in Trefferquote und Vorhersagekraft bereinigt. Test: Trefferquote nur SNDK 1 Monat −91,5 % (Ausreißer) → −31,8 %; Vorhersagekraft 12 Paare
  (SNDK, 6861.T, GRT-UN.TO −65,5 % → +3,5 %), IC max ±0,001. Grenze: nur letzter Split der letzten 60 Tage. 6787.T, 1440.HK ohne Kurs in den Schnappschüssen.
  **OCI.AS, HQH, JFR entfernt und gesperrt** (OCI: Delisting Euronext 27.11. nach Zusammenschluss mit Orascom, ideal-investisseur.fr; HQH/JFR Fonds; keine war bewertet).
  Prüfung: bewertung.py Fehlercode 0, "pruefung" leer, 4117 bewertet, 872 ausgefallen, split_verdacht 35, abstand_verdacht 199. Daten: 4990 Aktien, 4934 mit Kurs 02.12.,
  Grunddaten 02.12. 6:11 UTC. Levins Aktien: AVGO 7, ENR.DE 6, NVDA 5, IFX.DE 4, SAP 4 Punkte, ANT nicht bewertet. Prüf-Agent: Morgen-Kurse als „fertig“ → behoben; sonst keine Funde.
- 02.12.2026 9:15 Aufpasser: Schnappschuss vom 01.12. fehlte (geplanter Lauf 22:37 UTC kam nicht) → schnappschuss.yml von Hand gestartet, Lauf ok, data/verlauf/2026-12-01.json da. Sonst alles ok.
- 02.12.2026 (Nachtschicht 3:41, Mi, ohne Agenten): nur Prüfung, keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer,
  4028 bewertet, 811 ausgefallen (364 ohne Gewinn, 229 ohne Kursziel, 39 ohne Schätzung), split_verdacht 36, abstand_verdacht 190. Daten: 4840 = tickers.txt, alle mit Kurs
  (4831 Stand 01.12., US-Schluss da; OCI.AS weiter 26.11.), Grunddaten 01.12. 6:20 UTC. Kurse NVDA 156,67 $, AVGO 341,86 $ (+5,4 %) = Twelve Data.
  Kurssprünge > 30 %: 9926.HK +31 %, 1626.HK −31 %, 2020.OL −47 % (alle nicht bewertet; 2020.OL-Daten weiter unstimmig). **A15:** trefferquote.json (Stand 30.11., 24 Zeilen)
  hochgeladen (/_blob/bd5fa784…), datasets/trefferquote Version 8. Levins Aktien: AVGO 7 (vorher 5), ENR.DE 6, NVDA 5, IFX.DE 4, SAP 4, ANT −1 Punkte (jetzt bewertet).
  Keine Zahlen am Vorabend, heute keine Termine (AVGO 09.12.). runs fehlt weiter.
- 01.12.2026 (Nachtschicht 21:41, Di, 1 Recherche-Agent): **A18 abgeschlossen (Nacht 3), keine Code-Änderung.** Idee geprüft: Bei 39 HK-Aktien (Bericht CNY) und 16 Toronto-Aktien
  (Bericht USD) ist forwardEps = Schätzung +1y („gleich“) → Programm nimmt Faktor 1. Verdacht: dann stehen beide in Berichtswährung. Zweite Quelle (marketscreener, stockanalysis) widerlegt das:
  von 11 „gleich“-Fällen 0 klar in Berichtswährung, 5 in Kurswährung (LUG.TO, KNT.TO, EFN.TO klar; 0688.HK, CS.TO eher), 2 unklar (1109.HK, TXR.TO), 4 nicht prüfbar. Kontrolle 9988.HK (Faktor umgerechnet) = CNY, richtig.
  → Regel „gleich = Berichtswährung umrechnen“ wäre falsch (doppelte Umrechnung). Gesamt A18: ~29 Aktien geprüft, 3 Währungsfehler (1688.HK, 0525.HK, 9911.HK, ~10 %), kein sicheres zweites Merkmal → bleibt unter Bekannte Grenzen.
  Prüfung: bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer, 4028 bewertet, split_verdacht 35, abstand_verdacht 188. Daten: 4840 = tickers.txt, alle mit Kurs (4831 Stand 01.12.;
  OCI.AS 26.11., „Wachstum unplausibel“, beobachten), Grunddaten 01.12. 6:20 UTC, Screener 01.12. +150 alle mit Daten. News-Agenten 20:51 liefen. Keine Zahlen von Levins Aktien in den nächsten 7 Tagen (AVGO 09.12.). runs fehlt weiter.
- 01.12.2026 (Nachtschicht 3:41, Di, ohne Agenten): nur Prüfung, keine Änderung. bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer,
  3931 bewertet, 757 ausgefallen (337 ohne Gewinn, 205 ohne Kursziel, 105 Wachstum), split_verdacht 31, abstand_verdacht 184. Daten: 4689 = tickers.txt, Grunddaten 30.11. 5:00 UTC,
  4686 mit Kurs 30.11. (US-Schluss da); BBBY, ACT.DE 27.11., OCI.AS 26.11. (ohne Börsenwert, beobachten). Screener 30.11. abends noch nicht gelaufen. Trefferquote Stand 27.11. schon hochgeladen (A15: nichts zu tun).
  Kurssprünge > 30 %: **VTY.L −75 %** (206 → 51 p) echt: Kapitalerhöhung 500 Mio. £ (cityam.com/vistry-taps-shareholders-for-500m-as-housebuilder-faces-huge-loss/), Kursziel bei Yahoo noch alt, 0 Punkte;
  SMMT +92 %, CABO +49 % (Börsenwert nur 12 Mio. $), 2020.OL +35 % – alle drei nicht bewertet. Kurse NVDA 152,55 $, AVGO 324,30 $, ANT 106,45 $ (+15,9 %) = Twelve Data.
  Levins Aktien: ENR.DE 6, NVDA 5, AVGO 5, IFX.DE 4, SAP 4 Punkte, ANT nicht bewertet (KGV 208). Keine Zahlen am Vorabend, heute keine Termine (AVGO 09.12.).
- 30.11.2026 (Nachtschicht 21:41, Mo, 2 Agenten: A18-Gegenprüfung, A17-Seite): **A17 erledigt** – Dashboard Version 40 (Commit 4f56c56): Überblick-Leiste über den Reitern
  (Stand, bewertete Aktien, Zahl mit Top-Bedingungen, Levins Aktien mit Punkten, Trefferquote 1 Woche mit „wenige Wochen sagen wenig“). Nur vorhandene Datensätze (alle, meine,
  trefferquote), nichts entfernt; lokal getestet 1440/390 px hell/dunkel, 0 Konsolenfehler, 0 stray_write, Zahlen mit Python nachgerechnet. Keine Punkte-Pfeile (kein Feld dafür).
  Vorher Kopie der Live-Seite v39 (mit Watchlist) in dashboard/index.html (1054cbf). **8 Kürzel gesperrt** (5 Fonds EXG, UTF, ETY, USA, BST; WMK, NRP ohne Börsenwert/Schätzungen, NGL ohne Börsenwert/Kursziel
  bei Yahoo; Screener 30.11.; alle.json vorher/nachher gleich). **A18 Nacht 2**: 10 Aktien, 3 Währungsfehler HKD/CNY (siehe Gegenprüfung) – nicht behoben, Grund unter Bekannte Grenzen.
  Prüfung: Fehlercode 0, "pruefung" leer, 3931 bewertet, 765 ausgefallen (337 ohne Gewinn, 213 ohne Kursziel), split_verdacht 32, abstand_verdacht 185.
  Daten: 4697 Aktien alle mit Kurs 30.11., Grunddaten 30.11. 5:00 UTC, Screener 30.11. +150. Levins Aktien: ENR.DE 6, NVDA 5, AVGO 5, IFX.DE 4, SAP 4 Punkte, ANT nicht bewertet (KGV 204).
  News: ANT verschiebt Training des nächsten Modells (Reuters 30.11., News-Agenten). Keine Zahlen in den nächsten 7 Tagen (AVGO 09.12.). runs fehlt weiter.
- 30.11.2026 15:45 (Chat): **Watchlist** ins Dashboard eingebaut (Levins Wunsch): Knopf „👁 Auf die Watchlist“ in jeder Detailansicht speichert Kurs, Punkte, Feinwert, faire Mitte, Abstand und Datum in data/users/<id>/watchlist/eintraege (nur Levin sieht es); neuer Reiter „Watchlist“ zeigt damals → jetzt. Neuer Datensatz datasets/watchlist (kind store). Seite live v39 (Kopie in dashboard/index.html am 30.11. 21:41 erneuert). Nichts davon gibt Punkte.
- 30.11.2026 (Nachtschicht 3:41, Mo, ohne Agenten): nur Prüfung, keine Änderung. bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer,
  3833 bewertet, 713 ausgefallen (316 ohne Gewinn, 191 ohne Kursziel), split_verdacht 36, abstand_verdacht 180. Daten: 4547 = tickers.txt, Grunddaten 29.11. 6:53 UTC,
  4546 mit Kurs 27.11. (eine 26.11.; Wochenende). Screener 29.11. abends noch nicht gelaufen. Trefferquote Stand 27.11. schon hochgeladen → nichts zu tun (A15).
  Levins Aktien: ENR.DE 6, NVDA 5, AVGO 5, SAP 4, IFX.DE 4, ANT 2 Punkte. Keine Zahlen am Vorabend, heute keine Termine (AVGO 09.12.).
- 29.11.2026 (Nachtschicht 21:41, So, 2 Agenten: A18-Gegenprüfung, Prüf-Agent): **A16 erledigt.** Schritt 1 auf main (Commits 9eed0ca, a5d6824): Haken vorn
  „Faire Mitte weit über Kursziel – Sondereffekt möglich“ (Mitte > 2 × Kursziel, 104 Aktien) bzw. „Abstand über 150 % – Sondereffekt möglich“ (76), Satz in warum,
  Feld hinweis_abstand, bericht.json "abstand_verdacht". Test: nur haken/warum/hinweis_abstand bei 180 Aktien anders, Punkte/faire Werte gleich, Levins Aktien ohne Hinweis.
  Prüf-Agent fand: Text „weit über Kursziel“ auch bei Fällen nur mit Abstand > 150 % (z. B. 1377.HK) → behoben (a5d6824).
  Schritt 2 auf Zweig **vorschlag/deckel** (wartet auf Levins Ja): Variante A Deckel Mitte ≤ 2 × Kursziel: 104 Mitten gedeckelt, 0 Punkte, 0 Top-Bedingungen geändert,
  Abstand > 150 %: 160 → 122 (AF.PA 753 % → 97 %, BTO.TO 349 % → 199 %). Variante B (FLUG_ZYKLIKER=1): 18 Fluglinien −2 Punkte, 11 verlieren Top (AF.PA, 9201.T, DAL, LHA.DE …).
  Levins Aktien in beiden gleich. **A18 Nacht 1**: 10 Aktien, 0 Währungsfehler (siehe Gegenprüfung). Prüfung: Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer,
  3833 bewertet, 713 ausgefallen (316 ohne Gewinn, 191 ohne Kursziel), split_verdacht 36. Daten: 4547 = tickers.txt, alle mit Kurs 27.11. (eine 26.11.).
  Levins Aktien: ENR.DE 6, NVDA 5, AVGO 5, SAP 4, IFX.DE 4, ANT 2 Punkte. Keine neuen Nachrichten (Sonntag), keine Zahlen in 7 Tagen (AVGO 09.12.).
- 29.11.2026 (Nachtschicht 3:41, So, ohne Agenten): **REC.MI entfernt und gesperrt** (Recordati, Übernahme durch Respighi BidCo/CVC+GBL, Delisting ab 24.11.;
  websim.it/azioni/small-mid-cap/notizie/recordati-delisting-dal-24-novembre/; Kurs nur bis 24.11.). Test: nur REC.MI fehlt in alle.json, sonst keine Punkte/fairen Mitten geändert.
  Prüfung: Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer, 3737 bewertet, 659 ausgefallen (291 ohne Gewinn, 168 ohne Kursziel, 98 Wachstum), split_verdacht 31.
  Daten: 4398 Aktien = tickers.txt (jetzt 4397), Grunddaten 28.11. 5:38 UTC, 4396 mit Kurs 27.11. Screener 28.11. abends noch nicht gelaufen.
  **A15:** trefferquote.json (Stand 27.11., 24 Zeilen) neu hochgeladen (/_blob/4103219b…), datasets/trefferquote Version 7. universum.yml gestartet (Sonntag).
  Levins Aktien: ENR.DE 6, NVDA 5, AVGO 5, SAP 4, IFX.DE 4, ANT 2 Punkte. Keine Zahlen am Vorabend, heute Sonntag keine Termine (AVGO 09.12.). runs fehlt weiter.
- 28.11.2026 (Nachtschicht 21:41, Sa, 1 Hilfs-Agent zum Lesen von Webseiten): **HWX.TO entfernt und gesperrt** (Headwater von Tamarack Valley übernommen, Abschluss 19.11.,
  Delisting von der TSX mit Start der Ausgründung Tributary/TBX; boereport.com/2026/11/19/headwater-exploration-inc-and-tributary-exploration-inc-announce-completion-of-previously-announced-plan-of-arrangement-with-tamarack-valley-energy-ltd/amp/;
  kuerzel_verdacht: kein Kurs seit 20.11.). TVE.TO bleibt (handelt weiter, Kurs 27.11.). TBX nicht aufgenommen (kleine Explorationsfirma, Börsenwert/Gewinn nicht belegt).
  **REC.MI** Kurs weiter 24.11.: Respighi BidCo (CVC/GBL) hält 91,45 % (borsaitaliana.it Teleborsa 17.11.), Restkauf und Delisting angekündigt, Datum nicht gefunden → beobachten, bei Bestätigung sperren.
  Prüfung: Fehlercode 0, "pruefung" leer, kuerzel_verdacht nach Änderung leer, 3736 bewertet, 662 ausgefallen (291 ohne Gewinn, 168 ohne Kursziel), split_verdacht 31; vorher/nachher alle.json gleich (HWX.TO war nicht bewertet).
  Daten: 4399 Aktien = tickers.txt, Grunddaten 28.11. 5:38 UTC; Screener 28.11.: 150 neu, alle mit Daten, 107 bewertet. Kein Kurssprung > 30 %. Gegenprüfung ausgelassen (Wochenende, Kurse seit Fr unverändert, zuletzt 26./27.11.).
  Levins Aktien: ENR.DE 6, NVDA 5, AVGO 5, SAP 4, IFX.DE 4, ANT 2 Punkte. Keine Zahlen in den nächsten 7 Tagen (AVGO 09.12.). runs fehlt weiter.
- 28.11.2026 (Nachtschicht 3:41, Sa, ohne Agenten): nur Prüfung, keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer,
  3628 bewertet, 620 ausgefallen (273 ohne Gewinn, 152 ohne Kursziel, 94 Wachstum), split_verdacht 31. Daten: 4249 Aktien = tickers.txt, 4245 mit Kurs 27.11.
  (US-Schluss Fr da: NVDA 150,49 $, AVGO 312,34 $, SAP 213,65 $, ANT 91,88 $); REC.MI weiter 24.11. Screener 27.11. abends noch nicht gelaufen.
  **A15:** trefferquote.json (Stand 26.11., 24 Zeilen) neu hochgeladen (/_blob/426be35d…), datasets/trefferquote Version 6.
  Kurssprünge > 30 %: 9630.HK +34,7 % und 2020.OL +30 % (beide nicht bewertet, keine Schätzung; 2020.OL-Daten wirken unstimmig: 1,2 Mrd. Aktien, 52-W-Tief 2,8 → beobachten).
  Levins Aktien: ENR.DE 6, NVDA 5, AVGO 5, SAP 4, IFX.DE 4, ANT 2 Punkte. Keine Zahlen am Vorabend, heute Samstag keine Termine (AVGO 09.12.).
  IFX.DE-Kurs bei Twelve Data nur mit teurem Tarif. runs fehlt weiter.
- 27.11.2026 (Nachtschicht 21:41, Fr, 1 Hilfs-Agent zum Lesen einer Webseite): **UTZ entfernt und gesperrt** (Übernahme durch Intersnack am 20.11. abgeschlossen,
  NYSE-Handel eingestellt; sec.gov/Archives/edgar/data/0001739566/000119312526470261/d165801dex991.htm; kuerzel_verdacht meldete „kein Kurs seit 19.11.“).
  Prüfung: Fehlercode 0, "pruefung" leer, 3628 bewertet, 621 ausgefallen (273 ohne Gewinn, 152 ohne Kursziel, 37 doppelt, 17 Währung unklar), split_verdacht 31.
  Daten: 4250 Aktien, Grunddaten 27.11. 5:32 UTC, 4244 mit Kurs 27.11. Keine Code-Änderung (keine sauber prüfbare Verbesserung gefunden; „Währung unklar“
  sind meist ADRs aus Brasilien/Argentinien/Türkei mit Schätzung in Heimatwährung und unbekanntem ADR-Verhältnis → bleiben ausgelassen).
  Levins Aktien: ENR.DE 6, NVDA 5 (News negativ: Behördenermittlungen, News-Agenten 27.11.), AVGO 5, SAP 4, IFX.DE 4, ANT 2 Punkte. Keine Zahlen in den nächsten 7 Tagen (AVGO 09.12.).
- 27.11.2026 (Nachtschicht 3:41, Fr, ohne Agenten): nur Prüfung, keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer,
  3541 bewertet, 558 ausgefallen (235 ohne Gewinn, 139 ohne Kursziel, 85 Wachstum), split_verdacht 37. Daten: 4100 Aktien = tickers.txt, alle mit Kurs
  (2157 Stand 26.11., 1942 Stand 25.11. = US wegen Thanksgiving; REC.MI 24.11.). Screener und Schnappschuss 26.11. noch nicht gelaufen (GitHub spät).
  **A15:** trefferquote.json (Stand 25.11., 22 Zeilen) neu hochgeladen (/_blob/a6ed6605…), datasets/trefferquote Version 5. Kurssprünge > 30 % zum 25.11.:
  6810.HK (Sunmi) −31,8 % (189,9 → 129,6 HKD, bewertet mit 1 Punkt; Ursache nicht gefunden, beobachten) und 2020.OL (2020 Bulkers) +32 % (19,94 → 26,32 NOK;
  nicht bewertet, keine Gewinnschätzung; 52-W-Hoch 131, Tief 2,8, Kursziel 145 passen nicht zum Kurs → Kürzel/Daten bei Gelegenheit prüfen).
  Levins Aktien: ENR.DE 6, NVDA 6, AVGO 5, SAP 4, IFX.DE 4, ANT 2 Punkte. Keine Zahlen am Vorabend, heute keine Termine (US-Börse kurz). runs fehlt weiter.
- 26.11.2026 (Nachtschicht 21:41, 1 Hilfs-Agent Gegenprüfung, 1 Prüf-Agent): **A14 erledigt (nur Zweig vorschlag/wachstum, Commit dort)** –
  Yahoo liefert nur Schätzungen für dieses und nächstes Jahr (eps_0y, eps_+1y), kein +2y → Variante „+1y→+2y“ nicht möglich. Stattdessen:
  Gewinnsprung über +200 % → Aktie nicht auslassen, sondern Wachstum nicht werten (0 %: keine PEG-Punkte, faires KGV 12, DCF ohne Wachstum),
  Hinweis in haken/warum. Rückgänge unter −50 % bleiben ausgelassen (Test mit beiden Seiten: Tanker DHT/TNK/INSW bekämen sonst 5–6 Punkte trotz
  echtem Gewinnrückgang). Test: 3541 → 3593 bewertet (+52), 0 Punkte/faire Mitten bisheriger Aktien geändert, Feinwert max ±0,5, Levins Aktien gleich;
  neu ab 4 Punkten: RF.PA 5, LQDA, SPCX, MMED, HGTY, XHR 4; MRK 0 Punkte. Rückblick-Test nicht möglich (keine alten Schätzungen). Wartet auf Levins Ja.
  **BIPC.TO und EIT-UN.TO entfernt und gesperrt** (BIPC.TO wie BIPC, Kurs nur bis 20.11.; EIT-UN.TO ist ein Fonds). Prüfung: Fehlercode 0, "pruefung" leer,
  3541 bewertet, 560 ausgefallen (235 ohne Gewinn, 141 ohne Kursziel, 85 Wachstum, 37 doppelt), split_verdacht 37. Daten: 4102 Aktien, alle mit Grunddaten
  26.11., Kurse 26.11. 20:20 UTC (Thanksgiving: US-Kurse vom 25.11.). Screener 26.11.: 150 neu, alle mit Daten, 123 bewertet. Levins Aktien: ENR.DE 6,
  NVDA 6, AVGO 5, SAP 4, IFX.DE 4, ANT 2 Punkte. Keine Zahlen in den nächsten 7 Tagen (AVGO 09.12.). runs fehlt weiter.
- 26.11.2026 (Nachtschicht 3:41, Do, ohne Agenten): nur Prüfung, keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer,
  3417 bewertet, 534 ausgefallen (226 ohne Gewinn, 129 ohne Kursziel, 37 doppelt), split_verdacht 36. Daten: 3952 Aktien = tickers.txt, alle mit Kurs,
  3949 Stand 25.11. (US-Schluss da; NVDA 149,30 $ und AVGO 300,86 $ = Twelve Data); BBBY, REC.MI, ACT.DE weiter 1 Tag zurück. Kein Kurssprung > 30 %.
  **BIP hat Daten**, fällt aber raus („KGV 262 unplausibel“, Schätzung +1y 0,17 $) – kein Kürzel-Fehler. Trefferquote: Stand 24.11., Datensatz 25.11. → nichts hochzuladen (A15).
  Levins Aktien: ENR.DE 6, NVDA 6, AVGO 5, IFX.DE 4, SAP 4, ANT 2 Punkte. Keine Zahlen am Vorabend; heute Thanksgiving (US-Börse zu). IFX.DE-Kursziel bei
  Twelve Data nur mit teurem Tarif → zweite Quelle weiter offen. runs fehlt weiter.
- 25.11.2026 (Nachtschicht 21:41, 3 kleine Hilfs-Agenten zum Lesen von Webseiten, 1 Prüf-Agent): **A15 Schritt 1+3 erledigt** – trefferquote.json
  (22 Zeilen, Stand 24.11.) neu hochgeladen (/_blob/ed46897d…), datasets/trefferquote updated 25.11.; Beschreibungen alle/meine/liste ohne feste Zahl.
  Alte Datei /_blob/db6a0037… nicht gelöscht (Löschen nicht erlaubt). **A13 Rest erledigt** (Commit c7dee4a): Schnappschuss speichert piotroski und
  revision_90t_pct (Schätzungs-Trend 90 T), vorhersagekraft.py misst sie, sobald es Tage gibt; Dashboard-Beschriftung dafür (Seite Version 32).
  Test: trefferquote mit echten Verlauf-Dateien vorher/nachher gleich. **BIPC und BIP-UN.TO entfernt und gesperrt, BIP neu** (Commit d742ae7):
  Brookfield-Vereinfachung am 19.11. abgeschlossen, Tausch 1:1 in BIP Inc. (sec.gov 6-K Ex. 99.1). Nach Grunddaten prüfen, ob BIP Daten bekommt.
  Prüfung: Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer, 3417 bewertet, 535 ausgefallen (227 ohne Gewinn, 129 ohne Kursziel, 81 Wachstum,
  37 doppelt), split_verdacht 36. Daten: 3953 Aktien, Grunddaten 25.11. 3:54 UTC, 3947 mit Kurs 25.11. Levins Aktien: ENR.DE 6, NVDA 6, AVGO 5,
  IFX.DE 4, SAP 4, **ANT jetzt bewertet: 2 Punkte** (KGV 163). Keine Zahlen in den nächsten 7 Tagen (AVGO 09.12.). Prüf-Agent: keine Funde.
- 25.11.2026 (Nachtschicht 3:41, Mi, ohne Agenten): nur Prüfung, keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer,
  3286 bewertet, 516 ausgefallen (222 ohne Gewinn, 122 ohne Kursziel, 37 doppelt), split_verdacht 25. Daten: 3803 Aktien, Grunddaten 24.11. 5:44 UTC,
  3797 mit Kurs 24.11. (US-Schluss da); BBBY, REC.MI, ACT.DE, BIP-UN.TO, 1440.HK Stand 23.11., BIPC 20.11. (beobachten, Ursache nicht gefunden).
  **GRT-UN.TO −66 % = Aktiensplit 3:1** (finanznachrichten.de/nachrichten-2026-11/70040382-granite-reit-announces-three-for-one-unit-split-004.htm);
  Kursziel und Schätzung +1y bei Yahoo schon angepasst, nur eps_forward alt → kein Fehler (0 Punkte, KGV 13,9). Levins Aktien: ENR.DE 6, NVDA 6, AVGO 5,
  IFX.DE 4, SAP 4 Punkte, ANT nicht bewertet (KGV 283). Keine Zahlen am Vorabend, heute keine Termine. IFX.DE: wieder nur Einzelziele, kein Durchschnitt. runs fehlt weiter.
- 24.11.2026 (Nachtschicht 21:41, 1 Prüf-Agent): **A13 Hauptteil erledigt** (Commits 90de5eb, c33aaa5) – rueckblick_trend.py + rueckblick.yml (nur von Hand),
  Lauf auf GitHub ok (1 Min.): 792 von 800 Aktien (120 .DE + 680 US), Monate 2023-12 bis 2026-10, 27 396 Signale → data/rueckblick_trend.json.
  Ergebnis: Trend-Summe +2 hatte 1 Monat danach +0,29 % Mehrrendite zum Monatsmittel, −2 hatte −0,54 % (3 Monate: +0,18 % / −1,16 %).
  IC 1 Monat +0,031 (t 1,32, 56 % der Monate positiv), 3 Monate +0,028 (t 1,17). → Richtung stimmt, aber schwach und statistisch nicht sicher.
  Prüf-Agent: Trend-Formeln Index für Index wie fetch.py, keine Vorausschau, keine Funde. Prüfung: bewertung.py Fehlercode 0, "pruefung" leer,
  kuerzel_verdacht leer, 3286 bewertet, 516 ausgefallen (222 ohne Gewinn, 122 ohne Kursziel, 37 doppelt). Daten: 3803 Aktien, 3797 mit Kurs 24.11.
  **AF.PA (Auftrag Scout) geprüft:** Rechnung stimmt (Gewinn +1y 4,68 € × faires KGV 25 = 117 €, DCF zufällig auch ~117 €; Kursziel 13,10 €).
  Kein Datenfehler, sondern Methode: Fluglinien zählen nicht als Zykliker (ZYKLIKER nur 5 Speicher-Aktien) und Cashflow enthält Kundenanzahlungen.
  17 Fluglinien bewertet, 4 mit 7 Punkten (AF.PA, 9201.T, CPA, DAL). Regelfrage → nur Idee (siehe Bekannte Grenzen). Levins Aktien: ENR.DE 6, NVDA 6,
  AVGO 5, IFX.DE 4, SAP 4 Punkte, ANT nicht bewertet (KGV 277). Keine Zahlen in den nächsten 7 Tagen (AVGO 09.12.). runs fehlt weiter.
- 24.11.2026 (Nachtschicht 3:41, Di, ohne Agenten): nur Prüfung, keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer,
  3192 bewertet, 459 ausgefallen (189 ohne Gewinn, 113 ohne Kursziel, 37 doppelt), split_verdacht 23. Daten: 3652 Aktien, US-Schluss 23.11. da; 352 .T mit
  Stand 20.11. = Feiertag Japan 23.11. (kein Fehler); BBBY, REC.MI, ACT.DE, BIP-UN.TO, BIPC Stand 20.11. (beobachten). Split-Felder noch nicht da (Grunddaten
  vom 23.11. 3:32 UTC, nächster Lauf Di früh). Schnappschuss 23.11. und Screener noch nicht gelaufen (GitHub spät, wie sonst). **NVDA +31,5 % am 23.11.**
  (125,53 → 165,05 $, Twelve Data bestätigt): Jensen Huang wieder Chef (cnn.com/2026/11/23/markets/us-stocks-rebound-intl). Levins Aktien: ENR.DE 7, NVDA 6,
  AVGO 5, IFX.DE 4, SAP 4 Punkte, ANT nicht bewertet (KGV 2418). Keine Zahlen am Vorabend, heute keine Termine. IFX.DE: wieder nur Einzelziele 70–96 € gefunden
  (Yahoo-Mittel 80,79 € liegt darin), kein Durchschnitt. runs fehlt weiter → A5.4-Test offen.
- 23.11.2026 (Nachtschicht 21:41, 1 Recherche-Agent, 1 Prüf-Agent): **A12 erledigt** – Splits automatisch: fetch.py speichert split_datum/split_faktor
  aus Yahoos info (lastSplitFactor/lastSplitDate, kein Zusatz-Abruf, nur letzte 60 Tage); bewertung.py lässt die Aktie aus, solange Kursziel/Kurs
  > 0,75 × Faktor (Zusammenlegung: < Wurzel(Faktor)), SPLIT_NOCH_ALT bleibt als Handliste. Neu in bericht.json "split_verdacht" (Kursziel > 3 × Kurs ohne
  bekannten Split, nur Hinweis): heute 22, davon 8 bewertet. Recherche-Agent: keine nicht angepassten Splits, meist echte Kurseinbrüche mit veralteten
  Kurszielen (0881.HK, NUS, 6809.HK, 0148.HK, 1377.HK); unklar 3986.HK, 2476.HK, 5706.T (Split 1:10 im Sept., Kurs bei Yahoo 1120 vs. 2602 JPY am 14.10.
  bei marketscreener, forwardEps 601 passt nicht zu +1y 176 → beobachten). Test: mit echten Daten alle/liste/meine gleich, "pruefung" leer, 3192 bewertet;
  Ersatzdaten: SNDK Faktor 8 mit altem Ziel fällt aus, AAPL Faktor 4 mit angepasstem Ziel bleibt. Fund Prüf-Agent behoben: automatisch nur Faktor ≥ 2 bzw. ≤ 0,5 (bei 3:2, 5:4 wären sonst fast alle 60 Tage ausgefallen); Datum in Millisekunden wird erkannt. Felder kommen mit dem nächsten Grunddaten-Lauf (Di früh). **A7 erledigt**: Mi 18.11. 4:35 UTC und
  Mo 23.11. 4:33 UTC Kurse vor 6:30. **TCBI → TXCP** (Wechsel an die Texas Stock Exchange; finviz.com/news/419237). Levins Aktien: ENR.DE 7, NVDA 6, AVGO 5,
  SAP 4, IFX.DE 4 Punkte, ANT nicht bewertet (KGV 2352).
- 23.11.2026 (Nachtschicht 3:41, Mo, ohne Agenten): nur Prüfung, keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer,
  3056 bewertet, 444 ausgefallen (186 ohne Gewinn, 110 ohne Kursziel, 37 doppelt). Daten: 3501 Aktien mit Grunddaten (So 22.11. 4:34 UTC), alle mit Kurs vom 20.11.
  (Wochenende). Screener Mo 2:05 UTC +150 Kürzel (3651 in tickers.txt); Grunddaten-Lauf dafür läuft seit 2:05 UTC. Levins Aktien: ENR.DE 6, NVDA 5, AVGO 5, SAP 5,
  IFX.DE 4 Punkte, ANT nicht bewertet (KGV 2453). Keine Zahlen am Vorabend. runs fehlt weiter → A5.4-Test offen. A7-Test (Kurse vor 6:30 UTC) prüft Lauf Di 3:41.
- 22.11.2026 (Nachtschicht 21:41, 1 Prüf-Agent): **A11 erledigt** – NOTIZEN.md entschlackt: Protokoll vor 20.11., alte Gegenprüfungen,
  alte Chef-Pläne, ältere Teile von A5/A7, A11-Text und überholte Zeilen (Team-/Token-Regeln 15.11., Wochenlimit-Zahl, SDAX offen) wörtlich nach
  NOTIZEN_ARCHIV.md. 503 → 294 Zeilen, 55 → 30 KB (−46 %). Ziel „unter 230“ nicht erreicht: allein die Teile, die laut A11 bleiben
  (Regeln, Aufträge, Protokoll ab 20.11.), sind ~280 Zeilen. Zusammengefasst: A5 (3 Absätze → 1), Team-/Token-Regeln 15.11. (→ 1 Hinweis). Prüfung: Fehlercode 0, "pruefung" leer,
  3057 bewertet, 444 ausgefallen, kuerzel_verdacht leer. Kurse: 3501 mit Stand 20.11. **PCRX entfernt und gesperrt** (Übernahme durch Viatris abgeschlossen, pulse2.com; Kurs nur bis 18.11.). Levins Aktien: ENR.DE 6,
  NVDA 5, AVGO 5, SAP 5, IFX.DE 4 Punkte, ANT nicht bewertet.
- 22.11.2026 (Nachtschicht 3:41, So, ohne Agenten): nur Prüfung, keine Code-Änderung. bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer,
  2932 bewertet (wie Sa). Daten: 3352 Aktien mit Grunddaten (Sa 21.11. 5:29 UTC), 3333 mit Kurs vom 20.11., 19 mit 19.11./18.11. (u. a. TCBI, ACT.DE, PCRX,
  REC.MI; Wochenende, unter 3 Börsentagen). Screener So 1:43 UTC +150 Kürzel (3502 in tickers.txt); Grunddaten-Lauf dafür läuft noch (seit 1:43 UTC).
  universum.yml gestartet (Sonntag). Levins Aktien wie Sa (ENR.DE 6, NVDA 5, AVGO 5, SAP 5, IFX.DE 4, ANT nicht bewertet). Keine Zahlen am Vorabend.
  runs unverändert (20.11. 18:15, stray_write #alle-sektor vor dem Fix) → A5.4-Test weiter offen. IFX.DE: zweite Quelle für Kursziel-Durchschnitt wieder nicht gefunden.
- 21.11.2026 (Nachtschicht 21:41, 1 Prüf-Agent, 1 Hilfs-Agent zum Lesen von Webseiten): **Fehler behoben: falsche „doppelt“-Treffer** (Commit ab0feed).
  DOM.L (Domino's Pizza Group, UK) fiel als „gleiche Firma wie DPZ“ raus, FBNC (First Bancorp, North Carolina) als „wie FBP“ (First BanCorp.,
  Puerto Rico). firma() streicht „group“ nicht mehr; zwei US-Kürzel gelten nur bei ähnlichem Kürzel als gleiche Firma (GOOG/GOOGL, FOX/FOXA,
  LLYVA/LLYVK). Test: 2930 → 2932 bewertet, keine Punkte/fairen Mitten geändert, Feinwert max ±0,1, "pruefung" leer; Prüf-Agent: keine Funde.
  Daten: Grunddaten Sa 21.11. 5:29 UTC, 3352 Aktien, 3333 mit Kurs vom 20.11. (Rest 19.11., PCRX 18.11.); 150 Screener-Aktien vom 21.11. alle mit
  Daten, 127 bewertet. kuerzel_verdacht leer, 421 ausgefallen (175 ohne Gewinn, 99 ohne Kursziel). **SKHY KGV 2,5 kein Umrechnungsfehler**: 1 ADR = 1/10
  Aktie (morningstar.com/en-gb/stocks/sk-hynix-adrs-begin-trading-under-new-ticker), Börsenwert und Gewinn je ADR passen zusammen; niedriges KGV wie
  MU/SNDK (Speicher-Boom, Schätzung 2027). Levins Aktien: ENR.DE 6, NVDA 5, AVGO 5, SAP 5, IFX.DE 4 Punkte, ANT nicht bewertet (KGV 2453).
  runs unverändert seit 20.11. 18:15 (Seite seitdem nicht geöffnet) → A5.4-Test weiter offen. FMP gibt für Nicht-US-Aktien nichts (Tarif).
- 21.11.2026 (Nachtschicht 3:41, ohne Agenten, 1 Hilfs-Agent zum Lesen einer Webseite): **BKH entfernt und gesperrt** (Black Hills, seit der Fusion
  16.11. Bright Horizon Energy = HZN; BKH-Kurs nur bis 19.11.; stockanalysis.com/stocks/hzn/ führt Black Hills unter HZN). HZN fiel bisher als
  „doppelt (gleiche Firma wie BKH)“ raus und wurde mit veralteten BKH-Zahlen gezeigt. Test: nur BKH → HZN getauscht (1 Punkt, Feinwert 39,1),
  sonst keine Punkte/fairen Mitten geändert, Fehlercode 0, "pruefung" leer, 2803 bewertet, 398 ausgefallen (167 ohne Gewinn, 92 ohne Kursziel).
  **SNDK kein Datenfehler**: Aktiensplit 8:1 am 20.11. (stock3.com/news/sandisk-aktiensplit-81-das-aendert-sich-am-20-november-im-depot-17399975);
  Yahoo hat Kurs, Kursziel (2050 → 256,25 $) und Schätzung +1y schon angepasst, nur eps_forward/Börsenwert noch alt → KGV 2,2 war auch vorher ~2,6.
  Daten: Kurse Fr 20.11. 21:19 UTC (US-Schluss da), 3197 von 3203 mit Stand 20.11.; BBBY, TCBI, REC.MI, ACT.DE, BKH 19.11., PCRX 18.11. (beobachten).
  Levins Aktien (zum 19.11.): AVGO 7 → 5 Punkte (Kurs −12 %), ENR.DE 6, NVDA 5, SAP 5, IFX.DE 4, ANT nicht bewertet. Keine Zahlen am Vorabend; nächste: AVGO 09.12.
- 20.11.2026 (Nachtschicht 21:41, 2 kleine Hilfs-Agenten zum Lesen von Webseiten): **A5.4 Rest behoben**: runs meldete nach dem Öffnen
  (20.11. 18:15 UTC) stray_write jetzt bei #alle-sektor (Region ist weg). Branchen-Auswahl steht fest im HTML (17 Branchen aus bewertung.py),
  Füllen in dash.onData gestrichen. Lokal getestet (1440/390 px, 18 Optionen, Filter Halbleiter 75 Zeilen = alle.json, keine Konsolenfehler).
  Seite Version 31, Kopie in dashboard/index.html. **CDI.PA gesperrt** (Christian Dior SE, Holding von LVMH; Yahoo ohne Börsenwert/Schätzungen).
  Prüfung: Fehlercode 0, "pruefung" leer, 2803 bewertet, 400 ausgefallen (167 ohne Gewinn, 93 ohne Kursziel), liste/alle bis auf "stand" gleich.
  Daten: 3204 Aktien, alle mit Grunddaten, 3198 mit Kurs vom 20.11.; HZN, UMI.BR, PTRN mit Daten. **Ausverkauf Chips 20.11.** (Stand 20:19 UTC):
  NVDA −12,8 %, AVGO −12,3 %, ANT −9,7 % (zum Vortag; Ursache laut finance.yahoo.com: Chip-Sektor nach dem Anthropic-Börsengang, Sorge um
  KI-Finanzierung, Abgang Jensen Huang). GILD „Gewinn nicht positiv“: Yahoo-Schätzung 2026 −0,99 $ (2027 +10,15 $) – nicht weiter geprüft.
- 20.11.2026 (Nachtschicht 3:41, ohne Agenten): **NWE und ITGR entfernt** (seit 16.11. ohne Kurs): NorthWestern ist mit Black Hills zu
  Bright Horizon Energy verschmolzen (16.11., wowt.com), Integer von KKR übernommen (biopharmawatch.com). Nachfolger **HZN** (Bright Horizon
  Energy, laut upstox.com/us-stocks/hzn-share-price/ und panabee.com) aufgenommen – nach dem Grunddaten-Abruf prüfen, ob Yahoo Daten liefert.
  Prüfung: Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer, 2691 bewertet, 362 ausgefallen (147 ohne Gewinn, 88 ohne Kursziel).
  Daten: US-Schluss 19.11. da (3048 von 3054 mit Stand 19.11.; BBBY, TCBI, ACT.DE, PCRX Stand 18.11. – beobachten). Commit „Daten (Morgenlauf)
  22:19 UTC“ war nur der Grunddaten-Lauf nach dem Push von tickers.txt (Grunddaten schon da → nur Kurse), kein Fehler. Levins Aktien: keine Zahlen
  am Vorabend, nächste: AVGO 09.12. ANT (Börsengang 19.11., Schluss 97,17 $) noch nicht bewertet (Gewinnschätzung 2027 −0,12 $).
- 20.11.2026 (Scout 11:48): 1 neue Aktie: UMI.BR (Umicore, Hochstufung auf Kaufen durch Kepler Cheuvreux 19.11., Börsenwert ca. 4,9 Mrd. €,
  mit Gewinn; dailytradealert.com, investing.com). Hype-Liste: 8 Aktien (neu INTU, ROST; erneuert ANT, APP, AMD). KTB ausgelassen (Lee-Verkauf, Zahlen im Umbruch).
- 23.11.2026 (Scout 11:48): 1 neue Aktie: AVAH (Aveanna Healthcare, Truist stuft am 23.11. auf Kaufen hoch, Ziel 15 $; Börsenwert ca. 2,2 Mrd. €;
  investing.com, stockanalysis.com; Gewinn nicht mit Quelle bestätigt, Programm prüft). Hype-Liste: 9 Aktien (neu NVDA, GPN, INSM, GAP; erneuert ANT).
- 24.11.2026 (Scout 11:48): 1 neue Aktie: FRVIA.PA (Forvia, Kepler Cheuvreux stuft am 23.11. auf Kaufen hoch; Gewinn je Aktie 2026e 0,88 €;
  dailytradealert.com, stockanalysis.com; Börsenwert nicht mit Quelle bestätigt, Programm prüft). FRO nicht aufgenommen (schon als FRO.OL da).
  Gemeldet: WGX.AX, 6963.HK, MRX, MGNI, 1070.HK. Ausgelassen: KTB (Lee-Verkauf, Zahlen im Umbruch), **AF.PA unplausibel** (faire Mitte 117 € bei
  Kurs 14,78 € und Kursziel 13,1 € → DCF prüfen, Auftrag für Nachtschicht). Hype-Liste: 9 Aktien (neu KYMR, ALAB, CRWV, CMG; erneuert NVDA).
- 25.11.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 24.11. alle schon in tickers.txt; SHLS Börsenwert unklar). Gemeldet: 1980.T, BDT.TO,
  PDD, TAL, DIA.MC. Ausgelassen: AF.PA (unplausibel, wie 24.11.). Hype-Liste: 11 Aktien (neu DELL; erneuert APP, NVDA).
- 26.11.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 17./18.11. alle schon in tickers.txt; MPTI zu klein). Gemeldet: VU.PA, EMR.AX,
  1910.HK, WAF.AX, SAX.DE. Ausgelassen: AF.PA, KTB (wie bisher), 9201.T (Fluglinie, faire Mitte 114 % über Kurs bei Kursziel ≈ Kurs, gleiches
  Muster wie AF.PA). Hype-Liste: 10 Aktien (neu SAN.PA, HPQ, CHTR; ANT, GAP, GPN, INSM entfernt, Obergrenze 10).
- 27.11.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 17.–26.11. alle schon in tickers.txt). Gemeldet: TRE.MC, CHA, GCT, 1177.HK, CHYM.
  Ausgelassen: AF.PA und 9201.T (Fluglinien-Muster), KTB (Lee-Verkauf, Zahlen im Umbruch). Hype-Liste: 10 Aktien (neu INSM, GKOS, SPCX; erneuert APP, KYMR; ALAB, CMG, CRWV entfernt).
- 30.11.2026 (Scout 11:48): keine neue Aktie (keine Hochstufungen nach dem 26.11. mit Quelle gefunden). Gemeldet: OBM.AX, WGX.AX (+2 Punkte seit 24.11.),
  6490.T, 4568.T, ETON. Hype-Liste: 8 Aktien (neu XERS, NXT.AX, VRDN; NVDA, DELL, SAN.PA, HPQ, CHTR nach 3 Tagen entfernt). Reddit/Stocktwits-Seiten waren nicht abrufbar.
- 01.12.2026 (Aufpasser 9:13): Schnappschuss vom 30.11. fehlte (geplanter GitHub-Lauf Mo 22:37 UTC wurde nicht gestartet). Workflow schnappschuss.yml von Hand gestartet, data/verlauf/2026-11-30.json ist da.
- 01.12.2026 (Scout 11:48): 1 neue Aktie: GALP.LS (Galp Energia, BNP Paribas stuft am 30.11. auf Outperform hoch, Quelle dailytradealert.com; erste Aktie aus Lissabon). Gemeldet: RSG.AX, ALK.AX, 4443.T, NFI.TO, 0325.HK.
  Ausgelassen: 0293.HK, AF.PA, 9201.T (Fluglinien-Muster), KTB (wie 27.11.). Hype-Liste: 10 Aktien (neu ANT, NVDA, GOOGL, MU über AltIndex/Reddit; erneuert APP, INSM, KYMR; GKOS, SPCX entfernt). CNBC/Stocktwits nicht abrufbar.
- 03.12.2026 (Scout 11:48): keine neue Aktie (Hochstufungen 1.12. fast alle schon in tickers.txt; COMP: Gewinn nicht belegt). Gemeldet: TDW, 6857.T, PD.TO, IMG.TO, 9449.T.
  Ausgelassen: EQH (Fusion mit Corebridge steht kurz bevor), WAWI.OL und 9201.T (Sondereffekt-Muster). Hype-Liste: 10 Aktien (neu CRM, SNOW, RIOT, ARGX, MDB; erneuert NVDA, MU;
  behalten ANT, APP, BRK-B; Rest entfernt, Obergrenze 10). altindex.com war veraltet (Stand 27.10.), ApeWisdom nicht abrufbar.

## Gegenprüfung mit dem Internet (Nachtschicht, reihum)
- ENR.DE: 15.11.2026 – Kurs 131,28 €, Kursziel-Durchschnitt 192,21 € (28 Analysten), Gewinn GJ 2028 8,48 € – alles gleich wie
  marketscreener. Achtung: Geschäftsjahr endet im September, eps_forward = GJ 2028 (in ~2 Jahren).
- AVGO: 19.11.2026 – Kursziel-Durchschnitt Yahoo 528 $ (47 Analysten) / tikr.com 533 $ (https://www.tikr.com/blog/is-rothschild-co-redburn-wrong-to-give-up-on-broadcom-wall-street-still-sees-533) → passt (−1 %).
- NVDA: 20.11.2026 – zweite Quelle FMP (Financial Modeling Prep): Gewinn FY2028 16,59 $ / Yahoo 16,61 $ (passt). Kursziel-Median FMP 255 $ /
  Yahoo 240 $ (−6 %), Mittel FMP 275,86 $ / Yahoo 246,67 $ (−11 %): Yahoo hat wohl schon gesenkte Ziele nach dem Kursrutsch, FMP ältere.
- SAP: 21.11.2026 – Kurs 198,93 $ (Schluss 20.11.) passt genau zu marketscreener.com (ae.marketscreener.com/quote/stock/SAP-SE-14320/consensus/).
  Kursziel-Durchschnitt Yahoo 284,50 $ (12 Analysten, ADR) = 259 € / marketscreener 243,54 € (29 Analysten) → +6 %, unter 10 %. Gewinnschätzung dort nicht lesbar (Login).
- IFX.DE: 21.11.2026 – Yahoo Kurs 45,44 € (20.11.), Kursziel-Mittel 80,79 € (24 Analysten), Gewinn +1y 3,88 €. Zweite Quelle für den
  Durchschnitt nicht gefunden (FMP nur US; Suche brachte nur Einzelziele, z. B. Jefferies 74 €). → noch offen.
- IFX.DE: 26.11.2026 – Kursziel-Mittel Yahoo 80,16 € (25 Analysten) = marketscreener 80,16 € (25, Stand 26.11.;
  marketscreener.com/quote/stock/INFINEON-TECHNOLOGIES-AG-436299/). Gewinn eps_0y 2,87 € = GJ 2027 (Infineon-Konsens Vara 02.11.: 2,84 € bereinigt,
  infineon.com/assets/row/public/documents/corporate/investors/analyst-consensus/vara-consensus-on-infineon-as-of-2026-11-02-v01-00-en.pdf);
  eps_+1y 3,89 € = GJ 2028 (keine zweite Quelle). Achtung wie ENR.DE: +1y ist das GJ in ~2 Jahren.
- ENR.DE: 26.11.2026 – Kursziel-Mittel 191,53 € (28) = marketscreener (uk.marketscreener.com/quote/stock/SIEMENS-ENERGY-AG-113013151/consensus/);
  Gewinn GJ 2028 Yahoo 8,665 € = marketscreener 8,665 € (…/finances/). Alles gleich.
- SAP: 27.11.2026 – Kurs 209,37 $ (Schluss 25.11.) = Twelve Data 209,37 $ (NYSE). Kursziel nicht neu geprüft (zuletzt 21.11.).
- ENR.DE: 17.12.2026 – Kursziel-Mittel Yahoo 189,42 € (28) / marketscreener 190,89 € (28, Stand 08.12.) → −0,8 %. Gewinn GJ 2027 Yahoo 6,43 € / ms 6,25 € (+2,8 %), GJ 2028 8,95 € / 8,79 € (+1,8 %) (uk.marketscreener.com/quote/stock/SIEMENS-ENERGY-AG-113013151/consensus/ und …/finances/). Passt.
- AVGO: 18.12.2026 – Kursziel-Mittel Yahoo 502,07 $ (47) / marketscreener 503,98 $ (50, Stand 11.12., marketscreener.com/quote/stock/BROADCOM-INC-42668543/consensus/) → −0,4 %. Passt. Gewinnschätzung: FMP-Schätzungen nicht im Abo, nicht geprüft.
- AVGO: 27.11.2026 – Kurs 312,34 $ = Twelve Data 312,24 $ (Schluss 27.11.). Kursziel/Gewinn: Twelve Data und FMP nur mit teurem Tarif (zuletzt 19.11. geprüft).
- NVDA: 27.11.2026 – Kurs 150,49 $ / Twelve Data 150,62 $ (Schluss 27.11.) → passt.
- AVGO: 04.12.2026 – Kursziel-Mittel Yahoo 519,17 $ (47 Analysten) / marketscreener 523,28 $ (50, Stand 27.11.; marketscreener.com/quote/stock/BROADCOM-INC-42668543/consensus/) → −0,8 %, passt.
  Gewinnschätzung zweite Quelle nicht abrufbar.
- SAP: 06.12.2026 – Kursziel-Mittel Yahoo 285 $ (12 Analysten) = investing.com 285,00 $ (12, Stand 04.12.; ng.investing.com/equities/sap-ag-ads-exch-consensus-estimates) → passt (evtl. gleiche Datenbasis).
- NVDA: 07.12.2026 – Kursziel-Mittel Yahoo 239,11 $ (58) = stockanalysis.com 239,11 $ (63, Stand 04.12.; stockanalysis.com/stocks/nvda/forecast/), Median 235 $ gleich,
  Gewinn nächstes Jahr 16,61 $ gleich → passt (wohl gleiche Datenbasis).
- Als Nächstes: IFX.DE (zuletzt 26.11.), dann ENR.DE.
- A18 Nacht 1 (29.11.2026, 1 Hilfs-Agent; Quellen v. a. stockanalysis.com/quote/<börse>/<kürzel>/forecast/, investing.com, marketscreener):
  Währung der Gewinnschätzung bei allen 10 richtig (CNY bei 6655/6963/2400/9618/1508.HK, HKD 0293.HK, AUD, JPY; USD bei BTO.TO nicht ausdrücklich belegt).
  Kursziele alle innerhalb ±5 % (6655.HK nicht prüfbar). Passt: BTO.TO, OBM.AX, 9201.T, 6963.HK, 2400.HK, 1508.HK.
  EPS nächstes GJ > 10 % höher als zweite Quelle: 9618.HK (Yahoo 16,62 / SA 13,58 CNY, −18 %), 0293.HK (2,07 / 1,82 HKD), 6655.HK (2,21 / 1,96 CNY, A-Aktie) –
  wohl andere Analystenauswahl. **WGX.AX** Yahoo 0,448/0,547 AUD vs SA 0,67/0,80 (GJ 6/27, 6/28) → +46–50 %, evtl. Perioden-Verschiebung → nachprüfen.

- A18 Nacht 3 (01.12.2026, 1 Hilfs-Agent; marketscreener, stockanalysis): Währung der Schätzung +1y bei „forwardEps = +1y“-Fällen: LUG.TO (Yahoo 5,90 / MS 6,32 CAD), KNT.TO (2,886 / 2,88 CAD),
  EFN.TO (~CAD) in Kurswährung; 0688.HK (1,433 / 1,394 HKD) und CS.TO eher Kurswährung; 1109.HK, TXR.TO unklar. 9988.HK (7,63 CNY) = stockanalysis.com/quote/hkg/9988/forecast/, richtig umgerechnet. Keine neuen Fehler.
- A18 Nacht 2 (30.11.2026, 1 Hilfs-Agent; stockanalysis.com, marketscreener, investing.com): ok: 1070.HK (HKD), 1860.HK (USD richtig umgerechnet), ALK.AX, RRL.AX, 0425.HK (CNY ×1,1767 richtig).
  **Währungsfehler (Schätzung in CNY, als HKD genommen, EPS ~15 % zu niedrig, KGV zu hoch → Bewertung eher zu schlecht):** 1688.HK (0,614 = CNY, stockanalysis.com/quote/she/002600/forecast/),
  0525.HK (marketscreener.com/quote/stock/GUANGSHEN-RAILWAY-COMPANY-6499376/), 9911.HK (Yahoo meldet USD als Berichtswährung; uk.marketscreener.com/quote/stock/NEWBORN-TOWN-INC-103501720/).
  WGX.AX: Yahoo eps_0y/+1y (0,448/0,547 AUD) wohl noch nicht ins nächste GJ weitergerollt (forwardEps 0,778 ≈ stockanalysis FY28 0,80) → Programm rechnet vorsichtig; RRL.AX ähnlich.
  SDE.TO: +1y 1,49 vs 1,04 CAD (nur 2 Analysten, andere Auswahl).
- A24 (14.12.2026, Nachtschicht, 1 Hilfs-Agent): neue Felder vom 11.12. gegen 2. Quelle. **Passt:** Dividende (AVGO 0,8/0,82 %, KKR 0,9/0,90 %, SAP 1,5/1,51 % GJ-Tabelle),
  Ausschüttungsquote (AVGO 32/30,9 %, NVDA 6/6,6 %, SAP 36/36 %, SBRA 444/459 % – echt so hoch), Ex-Tag (AVGO 21.12., NVDA 02.12., KKR 19.11., SAP 05.05. – alle gleich),
  Leerverkauf (AVGO 1,3/1,28 %, KKR 1,9/1,89 %, NVDA 1,4/1,30 %), Insider-Anteil KKR 23,2/23,1 %, NVDA 4,1/3,9 %, Institutionen NVDA 72/70,7 %, Insider-Verkäufe 6 M NVDA 5,21/5,26 Mio, KKR 10 000/10 000.
  Quellen: stockanalysis.com/stocks/{avgo,NVDA,KKR,sbra}/statistics/, simplywall.st/stocks/us/software/nyse-sap/sap/dividend, marketchameleon.com/Overview/NVDA/Dividends/,
  earningswhispers.com/whales/NVDA/insiders?days=180, massive.com/quote/kkr/insider-trading.md. Keine Einheitenfehler, kein falsches Jahr.
  **Weicht ab:** AVGO Insider-Anteil 2,0 / 1,09 % (Quellen zählen Insider anders). SBRA Leerverkauf 12,0 / 7,71 % (Quelle vom Sept., nicht entscheidbar).
  **Grenze:** Insider „gekauft“ 6 M (NVDA 2,64 Mio, KKR 993 415) sind laut Quellen keine Börsenkäufe (0 Käufe), sondern Zuteilungen/Ausübungen – Yahoo zählt sie mit; Verkäufe stimmen.
  Institutionen über 100 %: 648 Aktien (max 137 %); stockanalysis zeigt bei SBRA auch 103,9 % → Doppelzählung bei den Quellen, kein Abruffehler. Plausibilität sonst: leerverkauf über 60 % nur VG (71,4 %); ausschuettung, insider, kgv_branche ohne Ausreißer.
- IFX.DE: 14.12.2026 – Kursziel-Mittel 79,48 € = marketscreener 79,48 € (25 Analysten, 50–124) → passt genau
  (marketscreener.com/quote/stock/INFINEON-TECHNOLOGIES-AG-436299/consensus/). Gewinn +1y (GJ 2028) Yahoo 3,89 € / marketscreener 3,31 € (Kopie 02.10.), GJ 2027 2,86 / 2,42 €:
  beide Jahre +18 %, also gleiche Periode, aber Yahoo „bereinigt“ höher (bekannte Grenze, siehe oben). Kein Abruffehler.
- NVDA: 19.12.2026 – Kurs 141,22 $ (Schluss 18.12.) = FMP 141,22 $. Kursziel-Median Yahoo 230 $ (58 Analysten) = FMP 230 $; Mittel Yahoo 232,07 $ / FMP 246,18 $ (+6 %, unter 10 %).
  Gewinn FY2028 (eps_+1y) Yahoo 16,62 $ / FMP 16,43 $ (−1 %). → passt. Quelle: Financial Modeling Prep (quote, price-target-consensus, financial-estimates).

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

### A27 (20.12.2026, vom Chef): NOTIZEN.md entschlacken – jede Aufgabe liest sie, das kostet Tokens
Warum: NOTIZEN.md hat am 20.12. 603 Zeilen / 92 KB (nach A11 am 22.11. waren es 294 Zeilen / 30 KB). Scout und Chef lesen sie komplett, die anderen große Teile.
Allein das Protokoll (Zeilen ~117–428) ist über die Hälfte. Keine Regeländerung, nur Ordnung. Feiertage = ruhige Zeit dafür.
Schritte (Lauf 21:41, ohne Agent oder 1 Prüf-Agent):
1. Wörtlich nach NOTIZEN_ARCHIV.md verschieben (oben neuer Abschnitt „Archiv vom 20.12.2026“): Protokoll-Einträge vor dem 14.12.2026 (Nachtschicht,
   Scout, Aufpasser) – AUSSER Einträgen mit „(Chat“ oder Levins Wörtern/Entscheidungen; die bleiben, auf eine Zeile gekürzt, Langfassung ins Archiv.
   Gegenprüfungen: je Aktie nur die neueste behalten (A18/A24-Absätze ins Archiv, eine Zeile Verweis lassen). Chef-Pläne vor dem 20.12. ins Archiv.
2. Nichts an den Abschnitten TOKEN SPAREN, Levins Regeln, Wie gerechnet wird, Abläufe, Aktien-Scout, Offene Aufträge, Bekannte Grenzen, Regeln für die Nachtschicht ändern
   (außer offensichtlich doppelte Sätze).
3. Test: jede entfernte Zeile steht wörtlich im Archiv (Python: Zeilen-Menge alt ⊆ neu ∪ Archiv); alle Überschriften da; Zeilen/KB vorher/nachher ins Protokoll.
Erfolg: NOTIZEN.md unter 45 KB, keine Information verloren. Danach diesen Auftrag ins Protokoll verschieben.

### A28 (20.12.2026, vom Chef): Warum schneiden „Top ja“-Aktien schlechter ab? – nur messen, keine Regel ändern
Warum: data/trefferquote.json (Stand 18.12.): in 4 von 4 echten Wochen waren Aktien mit Top-Bedingungen schlechter als ohne
(+4,1/+5,0; +0,8/+1,8; −2,2/−2,0; +1,1/+1,9 %); 1 Monat seit 18.11.: Top ja −1,1 % (510 Aktien), nein +1,6 % (1899). 7–10 Punkte waren 3 von 4 Wochen besser als alle.
4 Wochen sagen wenig – aber das Muster ist gleichmäßig. Wir wollen wissen, welcher Teil es macht, bevor jemand über Regeln redet.
Schritte (Lauf 21:41, höchstens 1 Agent, nur Python, kein Internet nötig):
1. Aus data/verlauf (echte Schnappschüsse ab 20.11., Felder punkte, abstand_pct, top, kurs_eur) je Woche Fr→Fr wie wochen_reihe() die Rendite rechnen (Splits/Ausreißer wie A20/A22).
2. Aufteilen: Top ja/nein jeweils nach Abstand-Gruppen (15–30, 30–60, 60–100, über 100 %), nach Punkten (unter 5 / 5–6 / 7–10), nach Sektor (aus data/aktien.json),
   und ob die Aktie in bericht.json "abstand_verdacht" steht. Zusätzlich: Aktien mit Abstand > 15 % aber Top nein (Trend fällt oder Zykliker) gegen Top ja.
3. Ergebnis als data/top_analyse.json (Tabellen mit Anzahl und Mittel) + 3–5 Sätze im Protokoll: Wo kommt der Rückstand her? Immer mit Hinweis „4 Wochen, Zufall möglich“.
4. Nur Messung: bewertung.py nicht ändern. Passt ein Fund zum Zweig vorschlag/zykliker-und-mitte (Mitte höchstens 2× Kursziel), das im Protokoll sagen – der Chef legt es Levin vor.
Test: Summen der Gruppen = Gesamtzahl der Woche; Wochenmittel „alle“ = Wert in trefferquote.json (±0,1). Erfolg: data/top_analyse.json da, Protokollzeile mit Ergebnis.

## Chef – Plan
### 20.12.2026 (So) – Plan für die nächsten 1–2 Wochen (Feiertage 21.12.–08.01.)
Lage: 5204 Aktien im Programm (alle mit Kurs, Stand Fr 18.12. Schluss), 4232 bewertet, 971 ausgefallen; Fehlercode 0, pruefung leer, kuerzel_verdacht 0.
Woche: +29 Kürzel (Screener), OGN gesperrt, +8 bewertet. Alle Aktien-Aufgaben zuletzt SUCCEEDED (Nachtschicht 3:41 ~2 Min., Aufpasser ~1 Min., Scout ~9 Min.); Dashboard-Daten 18.12. 21:34 (Wochenende ok), Trefferquote v19 (20.12. 3:45).
Gut: A24, A25 (Fehlalarm), A26 erledigt; Gegenprüfungen ENR.DE, AVGO, NVDA passen; Kurse stündlich ohne Lücke. Schwach: alle.json 8,25 MB (wächst weiter, A21 Teil 2 blockiert); NOTIZEN.md 92 KB.
Trefferquote (4 echte Wochen): 7–10 Punkte 3 von 4 besser als alle; Top ja 0 von 4 besser als nein → A28.
1. A27 NOTIZEN.md entschlacken (Lauf Mo 21.12. 21:41).
2. A28 Top-Bedingungen messen (Lauf Di 22.12. 21:41 oder danach).
3. Laufend: A15 (3:41), Gegenprüfung reihum SAP. Feiertage siehe „Abläufe“ – kein Workflow-Neustart nötig. Keine Zahlen von Levins Aktien bis SAP 28.01.
An Levin gefragt (20.12.): Freigabe A6 + A21 Teil 2 (Text „Meine Aktien aktualisieren“ ändern). Zweig zykliker-und-mitte wartet weiter (13.12. gefragt), erst nach A28 wieder vorlegen.
Stand Chef-Aufträge: A23, A24, A26 erledigt; A25 Fehlalarm; A21 Teil 2 und A6 blockiert (Levin); A27, A28 offen.
### Frühere Pläne kurz: 16.12. A26 erledigt; 13.12. A23, A24 erledigt, Fragen an Levin (A21 Teil 2, Zweig) ohne Antwort; 09.12. keine Aufträge; 06.12. A21 Teil 1, A22 erledigt; 22.11.–02.12. A7, A11–A20 erledigt.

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
