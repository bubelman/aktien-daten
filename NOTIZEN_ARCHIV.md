# Archiv zu NOTIZEN.md (nur bei Bedarf lesen)

Wörtlich aus NOTIZEN.md verschoben am 22.11.2026 (Auftrag A11). Gilt nicht mehr als aktuell; Regeln stehen in NOTIZEN.md.

## Archiv vom 20.12.2026 (Auftrag A27, wörtlich aus NOTIZEN.md)

### Protokoll vor dem 14.12.2026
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

### Gegenprüfungen (ältere je Aktie, A18, A24)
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
- AVGO: 27.11.2026 – Kurs 312,34 $ = Twelve Data 312,24 $ (Schluss 27.11.). Kursziel/Gewinn: Twelve Data und FMP nur mit teurem Tarif (zuletzt 19.11. geprüft).
- NVDA: 27.11.2026 – Kurs 150,49 $ / Twelve Data 150,62 $ (Schluss 27.11.) → passt.
- AVGO: 04.12.2026 – Kursziel-Mittel Yahoo 519,17 $ (47 Analysten) / marketscreener 523,28 $ (50, Stand 27.11.; marketscreener.com/quote/stock/BROADCOM-INC-42668543/consensus/) → −0,8 %, passt.
  Gewinnschätzung zweite Quelle nicht abrufbar.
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

## Protokoll vor dem 20.11.2026
- 19.11.2026 (Nachtschicht 21:41, 2 kleine Hilfs-Agenten zum Lesen von Webseiten): **Fehler behoben: JBS mit KGV 1,6 statt ~9** (Commit 4b75afe).
  Yahoo nennt Dollar als Berichtswährung, die Jahresschätzungen stehen aber in Real (7,23 statt 1,27 $ für 2027 laut
  stockanalysis.com/stocks/jbs/forecast/, Stand 22.10.). schaetz_faktor prüft jetzt auch bei gleicher Währung gegen forwardEps
  (3- bis 20-fach höher, KGV < 3, mit forwardEps 3–60 → „Währung unklar“). Test: nur JBS fällt raus (2692 → 2691), keine Punkte
  geändert, Feinwert höchstens ±0,1. **PHYS.TO, PSLV.TO gesperrt** (Gold-/Silber-Fonds vom Screener, Commit 71b0f7b). Londoner Fonds
  (TMPL.L, TRY.L, VEIL.L, WWH.L, TFIF.L) bleiben, bis Levin zu Vorschlag (b) antwortet. Prüfung: Fehlercode 0, "pruefung" leer,
  kuerzel_verdacht leer, **Morgenabruf 19.11. vollständig** (3056 Aktien, 3050 mit Kurs vom 19.11., nur 2 ohne Grunddaten),
  2691 bewertet (mit Fix). Alte Kurse: NWE, ITGR (16.11.), BBBY, TCBI, ACT.DE, PCRX (18.11.) – beobachten. ANT: „Gewinn nicht positiv“
  (Schätzung 2027 −0,12 $), wie erwartet. runs zeigt noch stray_write vom 18.11. 16:55 (vor dem Fix, Seite seitdem nicht geöffnet).
- 19.11.2026 17:40 (Chat): Anthropic (ANT, Nasdaq, Börsengang 19.11.2026, Ausgabepreis 83 $) auf Levins Wunsch in tickers.txt und config/meine aufgenommen. Neu an der Börse: wenig Kursverlauf und evtl. noch keine Analystenschätzungen – kann anfangs „nicht bewertet“ sein.
- 18.11.2026 (Nachtschicht 21:41, Budget 7 %, 2 Agenten): **A10 Teil 3 erledigt** (Commit 2db5d80): vorhersagekraft.py misst den
  Information Coefficient (Rangkorrelation Punkte/Feinwert ↔ Kursänderung nach 1 und 5 Börsentagen) und die Rendite je Fünftel, getrennt
  „rückwirkend“ (bis 13.11.) und „echt“ (ab 15.11.); nur Standardbibliothek (schnappschuss.yml installiert keine Pakete), gegen alphalens
  0.5.1/scipy gegengeprüft. Läuft täglich in schnappschuss.py (Fehler brechen nicht ab). Sonntagsdatei 15.11. = Handelstag 13.11.
  Ergebnis Stand 17.11.: rückwirkend Punkte IC −0,033 (1 Tag, 11 Tage) / −0,061 (5 Tage, 8 Tage), Feinwert −0,023 / −0,020; echt: zu wenige
  Tage. Piotroski und Schätzungs-Trend stehen nicht im Verlauf → noch nicht messbar (Idee: in schnappschuss.py mit speichern).
  **A5.4** (Commit c7ac787): stray_write bei #alle-region – Länder-Optionen jetzt fest im HTML. Reiter „So wird gerechnet“: Tabelle
  „Vorhersagekraft“; trefferquote_zeilen.json hat dafür Zeilen mit art=vorhersagekraft. Datensatz „trefferquote“ neu hochgeladen (Version 3,
  Stand 17.11.). Seite Version 30, Kopie in dashboard/index.html. Prüf-Agent: Satz „Das ist keine Anlageberatung.“ stand noch in der Fußzeile
  der Seite → entfernt. Prüfung: Fehlercode 0, "pruefung" leer, 2437 bewertet, liste/alle unverändert. 164 Aktien ohne Grunddaten (v. a. die
  150 neuen vom Screener 18.11., Yahoo-Drosselung) → kuerzel_verdacht zeigt 166 Fälle; kein Kürzelfehler. Lauf 3:41: Morgenabruf 19.11. prüfen.
- 18.11.2026 18:20 (Chat): Satz „Das ist keine Anlageberatung.“ aus allen 6 geplanten Aufgaben gestrichen (Levin: „ja kannst du machen“). Gilt auch für neue Skills.
- 18.11.2026 (Chat): **Datenfehler behoben.** Der Morgenabruf 18.11. 5:29 bekam von Yahoo für ~1.500 Aktien leere Grunddaten
  (wohl gedrosselt, mit den neuen Piotroski-Abrufen) und überschrieb die guten Werte → nur 1.241 statt 2.437 bewertet; „Meine
  Aktien aktualisieren“ hat alle.json um 7:33/13:33 nicht hochgeladen. Repariert: Grunddaten vom Vortag für 1.343 Aktien zurück
  (Commit 9c24892), fetch.py behält bei leeren Antworten die Vortagswerte (Feld grunddaten_vom_vortag), Piotroski nur 300 je Lauf.
  Dashboard von Hand neu hochgeladen (alle 2.437, 649 mit Piotroski). Nachtschicht: prüfen, ob der Morgenabruf 19.11. vollständig ist.
- 18.11.2026 (Nachtschicht 3:41, strenger Sparmodus, 0 Agenten): **Zahlen-Check NVIDIA (Q3 GJ 2027, 17.11.)**: Umsatz 115,8 Mrd. $
  (+103 %, Erwartung 108,8), Gewinn je Aktie bereinigt 2,68 $ (Erwartung 2,47), Ausblick Q4 130 Mrd. $ ±3 % (Erwartung 125,3), Rückkauf
  +150 Mrd. $; nachbörslich +1,3 % bis über +4 % (nvidianews.nvidia.com, coindesk.com, fool.com). Programm: NVDA 3 Punkte, Feinwert 61,6,
  Abstand 64 % (Schätzungen noch vor den Zahlen). Prüfung: Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer, 315 ausgefallen
  (124 ohne Gewinn, 83 ohne Kursziel). Daten: Kurse Di 17.11. 21:19 UTC (US-Schluss da), 2748 von 2754 mit Stand 17.11.; BBBY, TCBI, NWE,
  ACT.DE, ITGR, PCRX nur Stand 16.11. (beobachten). Keine Code-Änderung.
- 17.11.2026 (Nachtschicht 21:41, strenger Sparmodus): **A8 erledigt** (Commit 6917ccf): data/verlauf/2026-11-17.json → 2026-11-16.json
  (Feld datum), schnappschuss.py nimmt den US-Handelstag aus "stand" in aktien.json statt der Uhr; Trefferquote neu (Stand 16.11.).
  **A9 erledigt, kein Datenfehler:** 0881.HK (Zhongsheng) fällt seit Monaten (4,67 HKD am 20.08. → 2,35 am 12.10., ohne Split laut
  stockanalysis.com/quote/hkg/0881/history/; Verlust 2025, Dividende gestoppt laut webull.com/news/14650939927446528), heute 1,82 HKD.
  Die Prüfung meldete heute 1816.HK (CGN Power): Fehlalarm durch Rundung bei Kursen unter 1 € (0,396 → 0,40 €, Mitte 0,436 → 0,43 €).
  pruefe_zeile rechnet die Rundung von Kurs UND fairer Mitte jetzt in die Toleranz ein. Test: Fehlercode 0, "pruefung" leer, 2438 statt
  2437 bewertet (1816.HK dazu), Punkte aller Aktien und Levins Aktien unverändert. **A7:** neuer Workflow kurse-wecker.yml – die letzte
  Abendrunde startet einen Wecker (ohne Gruppe "daten"), der bis zum nächsten Börsentag 4:30 UTC wartet (nach 5,5 h startet er sich
  selbst neu) und dann die Kurse-Schleife startet. Damit hängt der Morgen nicht mehr an GitHubs Zeitplänen (Mo/Di fielen alle aus,
  Screener lief 6,5 h zu spät). Wecker heute von Hand gestartet. .HK/.T stehen am Di-Abend auf 17.11. (A7-Test ok). Test: Mi 18.11. Kurse-Commit gegen 4:30–5:30 UTC?
- 17.11.2026 (Nachtschicht 3:41, strenger Sparmodus, 0 Agenten): **Fehler behoben: Nordea (NDA-SE.ST) mit KGV 121 statt 10,9.**
  Kurs in Kronen, aber auch Yahoos forwardEps in Euro (1,37) → Gewinn wurde nicht umgerechnet; Abstand −39 % statt +11 %. Die
  richtige Zeile aus Helsinki (NDA-FI.HE, KGV 10,9) fiel als „doppelt“ raus. schaetz_faktor prüft jetzt mit Kurs und Kursziel gegen
  (nur bei großem Wechselkurs-Faktor, KGV ohne Umrechnung > 60, mit Umrechnung 3–60). Test: nur NDA-SE.ST geändert (Feinwert bei
  94 Aktien ±0,1), Levins Aktien gleich, Fehlercode 0, "pruefung" leer, 2303 von 2604 bewertet. Daten: US-Schluss Mo 16.11. da,
  .HK/.T mit Stand 16.11. (Fix A7 wirkt). BBBY, TCBI, NWE, ACT.DE seit Fr 13.11. ohne neuen Kurs → beobachten (Übernahme?).
- 16.11.2026 (Nachtschicht 21:41, strenger Sparmodus, 0 Agenten): **Fehler behoben: Kurse aus Hongkong und Tokio fielen jeden
  Abend auf den Vortag zurück.** Nach Mitternacht Ortszeit (ab ca. 15–16 Uhr UTC) liefert Yahoo den letzten Handelstag dort nicht
  mehr; 0700.HK z. B. 12:18 UTC 390,40 HKD (Mo), ab 16:18 UTC wieder 386,60 (Fr). Am Abend standen alle 105 .HK und 69 .T auf Freitag.
  fetch.py überschreibt jetzt keinen Kurs mehr mit einem älteren (Test mit Ersatzdaten). **A7:** kurse-schleife.yml hat zusätzliche
  Starthilfen 4:43, 6:43, 8:43 UTC (Mo–Fr) und Mo 6:29 UTC. Prüfung: bewertung.py Fehlercode 0, "pruefung" leer, kuerzel_verdacht leer,
  2302 von 2604 bewertet. Auffällig, aber laut Quellen kein Datenfehler: Kioxia (285A.T) KGV 2,7 – Split 3:1 am 01.10.2026 und −39 %
  in 30 Tagen (boerse-express.com).
- 16.11.2026 (Chat, Levin: „mehr Aktien rein und weniger verbrauchen“): **screener.py + screener.yml** – jeden Abend 22:47
  fragt GitHub den Aktien-Filter von Yahoo ab (18 Börsen), nimmt Firmen über 1 Mrd. € Börsenwert und mind. 1 Mio. € Handel/Tag,
  ohne Zweitlistings (Firmenname, höchster Handelswert = Heimatbörse), die größten 150 pro Abend, danach Grunddaten.
  Kostet keine Tokens. Erster Lauf: +150 (2454 → 2604), es gibt noch rund 2.500 weitere Kandidaten (data/screener.json).
- 16.11.2026 (Chat): **ETFs wieder entfernt** auf Levins Wunsch („mach die ETF weg, das ist unnötig“): Reiter ETFs, Datensatz
  etfs, etf.py, etfs.txt, etf.yml, data/etfs.json gelöscht. Keine ETFs mehr aufnehmen. Seite: Quellen-Links vertragen jetzt auch Text
  statt Liste (Fehler „(urls || []).forEach is not a function“ in runs).
- 30.10.2026: Musterdepots A (Top-Treffer) und B (alle 50) gestartet.
- 01.11.2026: ~600 Aktien statt 187; Feinwert und Rang; neues Design; danach auf Levins Wunsch nur noch
  „Meine Aktien“, 50er-Liste läuft unsichtbar weiter, **Depots gestoppt** (Daten bleiben gespeichert).
- 01.11.2026: Fix Währung der Gewinnschätzungen (SAP, Sanofi, BAT, Petrobras, Qiagen, Prosus, SK Hynix).
- 10.11.2026: Zahlen-Check an Zahlentagen (config/zahlencheck).
- 11.11.2026: GitHub-Zeitpläne robuster; Kenvue entfernt; dritter Bewertungsweg (DCF); freier Cashflow in
  richtiger Währung; Kurs-Alarm; Spanne schmaler.
- 13.11.2026: Mehr Währungen (Pfund/Pence, Franken, Kronen); Favoriten von Morgan Stanley, Goldman Sachs,
  Deutscher Bank aufgenommen. Levin wünscht „die 10 besten Aktien, auch außerhalb der Liste“ (nur zum
  Beobachten, kein Kauf). Nachtschicht eingerichtet (21:41 und 3:41). Daten-Schleife statt Zeitplan.
- 14.11.2026: Plätze aus Dashboard und Nachrichten entfernt (Levins Wunsch).
- 14.11.2026: Nachtschicht jetzt jeden Tag (auch Wochenende). Aktien-Scout eingerichtet; bewertung.py schreibt
  dafür `alle.json`. Erste Analyse mit drei Agenten (NVIDIA vor den Zahlen am 17.11.).
- 14.11.2026: Levin will, dass Agenten News lesen und die News in die Bewertung einfließen → Nachrichten-Punkte
  (siehe „Wie gerechnet wird“), Aufgabe „News-Agenten“, Anzeige mit Links in der Detailansicht. Erster Eintrag:
  NVIDIA sehr negativ (Chefrücktritt, Ermittlungen). bewertung.py lädt news.json notfalls von GitHub.
- 14.11.2026: **Fehler behoben: freier Cashflow.** Yahoos info-Feld "freeCashflow" ist der „Levered FCF“
  (NVIDIA 41,8 statt ~127 Mrd. $). fetch.py nimmt jetzt die letzten 4 Quartale aus der Kapitalflussrechnung
  (Feld "fcf_quelle"; alter Wert in "fcf_levered"). Betrifft Cashflow-Punkte und DCF bei allen Aktien.
- 14.11.2026: Levin will mehr Aktien als 630. universum.py (+ universum.yml) liest Index-Listen von Wikipedia
  (S&P 500/400, DAX, MDAX, FTSE 100/250, CAC 40, AEX, AMX, IBEX, FTSE MIB, SMI, SMI MID, OMXS30, OMXC25, OBX,
  BEL 20, OMXH25), prüft Kürzel bei Yahoo: 635 → 1703 Aktien. Lücken: Nasdaq-100, SDAX, TecDAX, SBF 120 (keine
  Kürzel-Spalte auf Wikipedia). Die S&P-400-Tabelle enthielt auch frühere Mitglieder (noch gehandelt).
  Doppelte Firmen (Zweitlisting) wertet bewertung.py nur einmal. Ergebnis 14.11. abends: 1703 Aktien, 1452 bewertet (nach Nachtschicht: 1715 Aktien, 1496 bewertet).
  Datenabruf-Fehler: zwei gleichzeitige Abrufe → Konflikt in aktien.json, ein ganzer Abruf verworfen. Behoben:
  grunddaten.yml und kurse-schleife.yml legen die neue Datei jetzt immer auf den neuesten Stand von main.
- 14.11.2026: Levin will alle Aktien sehen und jede Nacht neue dazu: Dashboard-Reiter „Alle Aktien“
  (Datensatz `alle` aus alle.json, Feld "aufgenommen" für NEU), Nachtschicht nimmt jede Nacht bis zu 15 neue
  Aktien auf (zuerst Lücken: Nasdaq-100, SDAX, TecDAX, SBF 120, STOXX 600), sonntags universum.yml.
- 14.11.2026 (Nachtschicht 21:41): **Auftrag A1 erledigt** (Commit 03c9adf, 1d8011a): bewertung.py schreibt zu jeder
  Aktie "warum" (woher die Punkte kommen, faire Mitte) und "finanzen" (Kurs, Börsenwert, Umsatz, Marge, freier
  Cashflow, Nettoschulden, Dividende, nächste Zahlen) – nur aus den Zahlen der Zeile, Banken ohne Cashflow/Schulden.
  Neue Euro-Felder (marktwert_eur, umsatz_eur, nettoschulden_eur, fcf_eur, dividende_pct …). fetch.py holt Umsatz,
  Margen, Dividende (Prozent/Anteil vereinheitlicht). Dashboard: Detailansicht mit „Warum diese Bewertung“ und
  „Finanzielle Lage“, 5 neue Zahlen, Karten mit erstem Gegen-/Pro-Punkt. Punkte und Reihenfolge unverändert.
  alle.json ohne leere Felder und kompakt (2,2 MB mit Umsatz/Dividende). grunddaten.yml: Eingabe „voll“ erzwingt
  Vollabruf (lief 14.11. 20:58–21:42 UTC, Umsatz bei 1625, Dividende bei 1712 Aktien). Dashboard-Daten danach neu
  hochgeladen. Stichprobe Dividende: NVIDIA 0,6 % passt zur Erhöhung im Mai 2026 (fool.com); EchoStar (SATS) 15 % prüfen.
- 14.11.2026 (Nachtschicht): Fehler behoben (Commit a18e7e5): London-Aktien mit Dollar-Bericht (AstraZeneca, Shell,
  HSBC, Rio Tinto, BP, Glencore, Diageo …) fielen mit „Währung der Gewinnschätzung unklar“ raus, weil Yahoos
  forwardEps dort in Pfund steht (Kurs in Pence). Jetzt 1452 → 1487 bewertet, keine andere Aktie geändert.
- 14.11.2026 (Nachtschicht): 12 neue Aktien: ALAB, CCEP, TEAM, TRI, ALNY, TTD, GFS (Nasdaq-100-Lücke), TKMS.DE,
  R3NK.DE, IOS.DE, ELG.DE, SIX2.DE (TecDAX/SDAX/MDAX-Lücke). 10 bewertet; TEAM und ALNY: „Wachstum unplausibel“.
  Nasdaq-100 aktuell (seit 22.06.2026): ALAB, CRWV, NBIS, RKLB, TER neu; CHTR, CTSH, INSM, VRSK, ZS raus.
  CRWV, NBIS, RKLB ohne Gewinn → nicht aufgenommen. Noch offen: SDAX-Rest (z. B. 1U1, KWS, DUE, DRW3, WAC).
- 15.11.2026 (Nachtschicht 3:41): **15 neue Aktien** (SDAX-Lücke, Börsenwert laut boerse.de 13.11.): SPG, FIE, OHB, 1SXP,
  OBCK, SZU, DMP, TNIE, VH2, ACT, WAC, GYC, YSN, SFQ, S92 (.DE) – Commit 2d0f45a. Kürzel korrigiert: SATS → ECHO
  (EchoStar, neues Kürzel seit 24.06.2026; SATS zeigte ein Vorzugspapier mit 15 % „Dividende“), FAGR.AS → FAGR.BR.
  Entfernt: ROKU (von Fox übernommen, 06.11.2026), SIX/ULTI/TIME (ETFs), INCR (zu klein), INGA.BR (doppelt).
  SPY bleibt (Vergleichswert der Depots). universum.yml (sonntags) gestartet.
- 15.11.2026 (Nachtschicht, Arbeitsweise): **Kürzel-Verdacht** (Commit 6d7b98d): bericht.json hat "kuerzel_verdacht" –
  kein neuer Kurs seit mehr als 3 Börsentagen (Übernahme/neues Kürzel) oder weder Börsenwert noch Schätzungen (ETF,
  Vorzugspapier, falsche Börse). Test: findet alle 7 Fälle dieser Nacht (+ JCH.L und 2 Fonds aus London); Punkte und
  Listen byte-gleich. universum.py nimmt Kürzel aus `tickers_gesperrt.txt` nicht wieder auf (Kürzel + Datum + Grund).
- 15.11.2026 (Nachtschicht 21:41, Sparmodus, 6 Agenten): **A2 + A4.1 erledigt** (Commits a856429 + Korrektur): Seite am PC neu
  (Titel je Reiter, Detail rechts mitlaufend ab 1100 px, Detail ohne Doppelungen, „Mehr Spalten“, Tabelle einklappbar, ruhigere
  Karten), Reiter „ETFs“ (Datensatz etfs), Trefferquote im Reiter „So wird gerechnet“ (Datensatz trefferquote). stray_write-Ursache:
  dash.draw('alle_mehr') innerhalb eines anderen draw + 10 data-draw-Elemente mit „—“ im HTML → behoben, lokal 0 Funde.
  Seite Version 25, Kopie in dashboard/index.html. **A3.1 erledigt** (c86544e): rueckwirkend.py füllt data/verlauf für 11 Börsentage
  (30.10.–13.11., "rueckwirkend": true, nur Nachrichten des jeweiligen Tages), trefferquote.json + trefferquote_zeilen.json
  (Liste fürs Dashboard). Ausreißer-Grenze von ±80 % auf +150 %/−75 % (AppLovin +81 % war echt). **A5.1 erledigt** (ccc7c4c):
  BRWM.L, JCH.L, SDP.L, SOI.L, VAS.AX, NYR.BR, INDV (Fusion mit SUPN), LXP (Übernahme Brookfield/CPP) gesperrt; ECHO stand doppelt.
  **23 neue Aktien** (SDAX: 1U1, KWS, DUE, AOF, HBH, KTN, VBK, DEQ; SBF 120: ALO, AMUN, BOL, GET, LI, RXL, SW, EDEN, BIM, SCR, AKE,
  GFC, IPN, TE, DIM), **11 neue ETFs** (XEON, EUNH, EUN5, XCS6, ZPRR, XDEW, 2B7K, ZPRG, DFEN, IQQI, IQQ6; DFEN.DE = VanEck Defense,
  das richtige Kürzel statt DFNS.DE – erst nach etf.yml bestätigt). LI/RXL/SW/GFC.PA: Yahoo-Seite nicht gefunden → nach Grunddaten prüfen.
  Edenred: Übernahme-Spekulation (marketscreener) – beobachten. Aufgaben-Texte ändern (A3.3/A4.2/A5.2/A5.3) ging NICHT: update_trigger
  in der geplanten Aufgabe nicht erlaubt → Levin muss es im Chat freigeben.
  Nach dem Grunddaten-Abruf (21:10 UTC): alle 23 neuen Aktien mit Daten, 22 bewertet (2141 → 2163; ALO.PA „Wachstum 664 %
  unplausibel“), kuerzel_verdacht leer; alle 46 ETFs gültig, Datensatz etfs von Hand neu hochgeladen. "runs" zeigt noch den alten
  Stand (Seite seit dem Upload nicht geöffnet) → Aufpasser/nächster Lauf prüft, ob stray_write weg ist.
- 19.11.2026 (Nachtschicht 3:41, ohne Agenten): **Kioxia (285A.T) Datenfehler behoben**: Aktiensplit 3:1 (newsquawk), Yahoo-Kurs schon
  nach dem Split (8.025 ¥), Kursziel (35.850 ¥) und Gewinnschätzungen noch davor → KGV 1,6, Abstand +541 %, 6 Punkte (falsch).
  bewertung.py: Liste SPLIT_NOCH_ALT – Aktie fällt raus, solange Kursziel > 75 % des Split-Faktors über dem Kurs (kommt von selbst
  zurück, wenn Yahoo anpasst). Test: nur 285A.T fehlt (2437 → 2436), keine Punkte geändert, pruefung leer.
  Offen: 160 Kürzel ohne Grunddaten (150 vom Screener 18.11., 10 vom 17.11.) – Ursache: Morgenabruf 18.11. leer. Lauf 21:41: prüfen, ob
  der Morgenabruf 19.11. sie gefüllt hat; Fonds (PHYS.TO, TMPL.L, TRY.L, VEIL.L, WWH.L, TFIF.L) dann sperren. Idee: Split automatisch
  erkennen (yfinance-Splits im Grunddaten-Abruf, Kursziel/Kurs ≈ Faktor).
- 16.11.2026 19:15 Aufpasser: alles läuft (Kurse, Grunddaten, News, Dashboard 18:35, Programm ok). stray_write noch da → A5.4 offen.
- 17.11.2026 09:13 Aufpasser: Kurse, Grunddaten, Dashboard (07:34) ok. Schnappschuss-Datum falsch → A8; Prüfung 0881.HK → A9. News ohne neuen Stand (Sparmodus, nichts fällig).
- 17.11.2026 13:16 Aufpasser: Kurse-Schleife lief Di nicht (letzter Kurse-Commit Mo 21:18 UTC, alle Starthilfen ab 4:43 UTC fehlten). Von Hand gestartet (Lauf 44081738530). Dashboard 10:36, Grunddaten ok. A9 und stray_write (A5.4) weiter offen.
- 18.11.2026 23:14 Aufpasser: alles läuft (Kurse 22:19, Grunddaten, News, Dashboard 21:34, Programm ok). Abgelaufenen STRENGEN SPARMODUS (bis Mi 18.11. 21:00) gelöscht; es gilt das BUDGET Nachtschicht. stray_write in runs stammt von 17:55 (vor A5.4), Seite seitdem nicht geöffnet.
- 19.11.2026 (Scout 11:48): 1 neue Aktie: PTRN (Pattern Group, Hochstufung auf Kaufen durch Jefferies 12.11., Börsenwert ca. 3,6 Mrd. $,
  mit Gewinn; insidermonkey.com, stockanalysis.com). BABA ausgelassen (9988.HK schon drin). Hype-Liste: 10 Aktien (neu ANT, PANW, TJX, BRBR).
- 16.11.2026 (Scout 11:48): 2 neue Aktien: NU (Nu Holdings, Rekordquartal, +11,75 % am 13.11., bigmoves.substack.com), EWBC
  (East West Bancorp, neue Kaufempfehlung Hovde 10.11., behindthemarkets.com). Hype-Liste: 8 Aktien in data/hype.json.
- 16.11.2026 (Aufpasser 9:18): Kurse-Schleife lief Montag früh nicht (geplante Starts 5:11 und 7:11 UTC fehlten, letzter Lauf Fr 13.11.). Von Hand gestartet (Lauf 43830295701). Keine Code-Änderung.
- 13.11.2026 (Nachtschicht 21:41): Kurse-Schleife war nach dem Push (18:51 UTC) nie gelaufen – letzte
  Starthilfe 18:11 UTC lag davor, also keine Kurse nach 18:48 UTC. Von Hand gestartet (Lauf 43504676163),
  damit der US-Schluss vom Freitag noch kommt. Keine Code-Änderung.

## Alte Gegenprüfungen
- NVDA: 13.11.2026 – Gewinn FY2027 9,32 $ / FY2028 15,85 $ passt zu stockanalysis.com (9,31 / 15,91).
  Kursziel-Median Yahoo 282 $, stockanalysis 315 $ (Stand dort 06.11., vor dem Kursrutsch) → −10 %, Ursache
  vermutlich veralteter Vergleichswert.
- AVGO: 14.11.2026 – Gewinn FY2026 Yahoo 11,66 $ / vcpscanner.com 11,68 $ (passt). Kurs Yahoo 347 $ (13.11.),
  dort 364 $ (12.11.) → Tagesbewegung. Kursziel-Durchschnitt (Yahoo 529 $) noch ohne zweite Quelle.
- SAP: 15.11.2026 – Kursziel-Durchschnitt Yahoo 284,50 $ / stockanalysis.com 280,83 $ (passt). Gewinn 2026/2027 Yahoo
  8,06/9,53 $ (ADR, in Dollar) = 7,29/8,62 € / stockanalysis 7,16/8,44 € bereinigt (+2 %, passt).
- IFX.DE: 15.11.2026 – Kurs 49,875 € passt. Kursziel 80,79 € / marketscreener 86,08 € (−6 %, Quelle wohl vor den Zahlen).
  Gewinn GJ 2028 Yahoo 3,88 € / marketscreener 3,31 € (+17 %): Yahoo bereinigt, marketscreener nahe IFRS (Infineon GJ 2026:
  bereinigt 1,73 € gegen IFRS 1,15 €) und veraltet (02.10.). Bekannte Grenze „bereinigt“.
- NVDA: 18.11.2026 – Kurs 155,46 $ (Schluss 17.11.) passt zu fool.com. Kursziel-Median Yahoo jetzt 255 $ (Mittel 268 $, 54 Analysten),
  Gewinn FY2028 15,84 $ (noch vor den Zahlen). Nach den Zahlen neu prüfen.
- NVDA: 19.11.2026 – Yahoo nach den Zahlen: Gewinn FY2028 16,54 $ (vorher 15,84), Kursziel-Median 245 $ (55 Analysten), Kurs 147,51 $.
  Zweite Quelle nicht erreichbar (chartmill gesperrt, Twelve Data nur im teuren Tarif) → noch offen.

## Erledigte bzw. ältere Teile von Aufträgen
### A5 (Rest) – alter Wortlaut
- A5.2/A5.3 siehe A6. A5.4 (stray_write) behoben – nach dem nächsten Öffnen der Seite in data/users/me "runs" bestätigen.
- A5.4 noch offen (vom Aufpasser, 16.11.2026 19:15): Seite wurde am 16.11. um 17:45 Uhr geöffnet, data/users/me "runs" zeigt weiter
  drawings: stray_write (count 1). Ursache weiter suchen und beheben; Test: runs ohne Warnung nach dem nächsten Öffnen.
- Stand 20.11. 21:41: auch #alle-sektor fest im HTML (Seite Version 31). Offen nur noch der Test nach dem nächsten Öffnen.
- Stand 18.11. 21:41: behoben (Länder-Auswahl fest im HTML, Seite Version 30). Offen nur der Test: nach dem nächsten Öffnen
  data/users/me "runs"/"check" ohne stray_write? Dann A5 löschen. (Falls weiter gemeldet: Branchen-Auswahl #alle-sektor wird in
  dash.onData gefüllt – dann ebenfalls in eine draw-Funktion verschieben.)
### A7 – ältere Stände
- Stand 16.11. 21:41: zusätzliche Starthilfen eingebaut (siehe Protokoll). Offen nur noch der Test: Mo 23.11. Kurse-Commit vor 9 Uhr Berlin?
  Dann diesen Auftrag löschen. Zusätzlich prüfen: Di 17.11. abends .HK/.T mit Stand 17.11. (nicht 16.11.).
- Aufpasser 17.11. 13:16: auch Di 17.11. kein einziger Start (weder 4:43–12:11 UTC geplant). Starthilfen reichen nicht – Ursache suchen
  (evtl. concurrency "daten" mit Grunddaten-Lauf 4:16–5:26 UTC verwirft wartende Läufe; nach Grunddaten Kurse-Schleife anstoßen?).

### A11 (22.11.2026, vom Chef): NOTIZEN.md entschlacken – für So 22.11. 21:41
Ziel: weniger Tokens bei jedem Lauf. NOTIZEN.md hat 442 Zeilen (~27.000 Tokens) und wird von Nachtschicht (2×), Aufpasser (2×),
Scout und Chef komplett gelesen.
1. Neue Datei NOTIZEN_ARCHIV.md: das Protokoll vor dem 20.11.2026, die alten Gegenprüfungen (vor dem 19.11.), erledigte Teile von
   A5/A7 und den Chef-Plan 15.11. wörtlich dorthin verschieben (nichts löschen, nichts umschreiben).
2. In NOTIZEN.md bleiben: alle Regeln (TOKEN SPAREN, Levins Regeln, Wie gerechnet wird, Abläufe, Scout, Regeln für die Nachtschicht,
   BUDGET), offene Aufträge, Chef-Plan (nur der neueste), Bekannte Grenzen, Protokoll ab 20.11., je Aktie nur die letzte Gegenprüfung.
   Oben ein Satz: „Ältere Einträge: NOTIZEN_ARCHIV.md (nur bei Bedarf lesen)“.
3. Doppelte Sätze zusammenfassen (z. B. A5.4 steht dreimal, Wochenlimit-Absatz alt). Keine Regel abschwächen oder weglassen.
Test: wc -l NOTIZEN.md unter 230; `diff` zeigt nur verschobene Zeilen (Zeilen aus NOTIZEN.md alt = NOTIZEN.md neu + Archiv, bis auf
die zusammengefassten Doppelungen, im Commit genannt). Danach diesen Auftrag ins Protokoll.


## Alte Chef-Pläne
### 18.11.2026 (Mi) – kurz
Aufträge: A10 Teil 3 (erledigt), A5.4 (behoben, Test offen), Morgenabruf 19.11. prüfen (ok). Frage A6 an Levin – keine Antwort.

### 18.11.2026 (Mi) – alt, ausführlich (kann ins Archiv)
Lage: 2904 Aktien im Programm (alle mit Kurs), Dashboard 2437 bewertet (nach der Reparatur heute). Wecker (A7) wirkt: Mi erster Kurse-Commit
4:35 UTC. Trefferquote (Stand 17.11., rückwirkend, 2,5 Wochen): Aktien mit mehr Punkten lagen bisher eher schlechter (7–10 Punkte −9,5 %,
n=3; unter 3 Punkte +0,3 %) – sagt bei so wenigen Tagen fast nichts. "Chef wieder einschalten" lief nicht (Sitzung weg) → Sparmodus-Ende hier vermerkt.
1. A10 Teil 3 (alphalens / Vorhersagekraft) – geplanter Start heute; Teile 1–2 waren schon fertig. Erfolg: "vorhersagekraft" in trefferquote.json, im Reiter sichtbar.
2. A5.4 stray_write (Ort jetzt bekannt: #alle-region) + Kopie dashboard/index.html aktualisieren. Erfolg: runs ohne drawings.
3. Lauf 3:41: prüfen, ob der Morgenabruf 19.11. vollständig ist (Grunddaten nicht leer, ~2400+ bewertet) – steht schon im Protokoll.
An Levin gefragt: A6 (Aufgaben-Texte Nachtschicht + Meine Aktien) freigeben – Nachtschicht-Text sagt noch „drei Läufe“, „Hälfte der Tokens“,
„noch mehr Agenten“ und widerspricht dem 7-%-Budget.
Später (ab Do, je eine Nacht): A3.2 langer Rückblick-Test; Japan/Nikkei 225 (bitte prüfen, ob der Screener .T schon füllt, bevor recherchiert wird).
### 15.11.2026 (So, erster Chef-Lauf) – kurz
Plan: A6-Textänderungen, A2/A4.1 Seite, A3.1 Verlauf rückwirkend, Japan, NVIDIA-Zahlen-Check. Erledigt: A2, A4.1, A3.1, A5.1, NVIDIA-Check (18.11.),
ETFs (später auf Levins Wunsch wieder entfernt). Offen: A6 (Freigabe), A5.4. Vorschläge an Levin noch ohne Antwort: (a) Sondereffekt-Regel mit
Rückblick-Test, (b) Londoner Fonds ohne Kursziel sperren.

## Alte Zeilen aus „Bekannte Grenzen“
- SDAX noch offen (Börsenwert prüfen): 1U1, KWS, DUE, AOF, HBH, KTN, VBK, DEQ; danach SBF 120 und STOXX 600.
- 15.11.2026: Universum um S&P 600, TSX 60, ASX 50, Hang Seng erweitert (1724 → 2438); Nikkei 225 ohne
  Kürzel-Tabelle auf Wikipedia → Nachtschicht füllt aus anderer Quelle. Neue Währungen JPY, CAD, AUD, HKD.

## Alte Zeilen aus „Regeln für die Nachtschicht“ (ersetzt durch BUDGET NACHTSCHICHT)
- Seit 15.11.2026 (Levin: „noch mehr Agenten, damit es noch besser ist“): die Nachtschicht arbeitet als Team –
  Recherche je Region, Gegenprüfung, Code- und Seiten-Agenten mit eigener Arbeitskopie, Nachrichten; nur die
  Leitung pusht. Zum Schluss prüft ein frischer Prüf-Agent alle Änderungen des Laufs.
  Ausgebaut („noch mehr Agenten, das soll richtig gut sein“): 6 Recherche-Agenten nach Region, Kürzel-Prüfer,
  2–4 Daten-Qualitäts-Agenten, 2 Gegenprüfer (Levins Aktien, Top 10), je Verbesserung ein Code-Agent, Rückblick-
  Test, Seiten-Agent + Seiten-Tester, Nachrichten-Agenten, Skill-Agent, 2 unabhängige Prüf-Agenten am Schluss.
  News-Agenten: Levins Aktien + bis 60 weitere, ein Agent je ~10 Aktien, dazu ein Prüf-Agent.
- Seit 15.11.2026 (Levin: „du kannst die Hälfte meiner wöchentlichen Tokens in der Nachtschicht verbrauchen, damit
  es richtig gut ist“): gründlich und tief arbeiten (Lauf 0:41 am selben Abend wieder gestrichen). Richtwert: höchstens
  etwa die Hälfte von Levins Wochenlimit. Den echten Verbrauch sieht nur Levin in seinen Claude-Einstellungen. Sagt er,
  es wird zu viel: weniger Agenten, Lauf 0:41 nur bei offenen großen Aufträgen.
  Letzte Zahl: 42 % am So 15.11. 19:22; die Nacht 15./16.11. hat laut Levin etwa 20 % verbraucht → etwa 62 % (Mo 16.11.).
  Diese Zahl gilt für die Woche bis Mi 18.11.; seit Mi 18.11. neue Woche, noch keine neue Zahl von Levin.

## Alte Chef-Pläne (archiviert 06.12.2026)
### 02.12.2026 (Mi) – heute Nacht (alt)
Lage: 4840 Aktien, 4028 bewertet, Prüfung ok, Dashboard frisch (13:35), alle Aufgaben zuletzt SUCCEEDED. Chef-Aufträge A16–A18 erledigt.
Trefferquote echt (seit 25.11.): 7–10 Punkte +6,8 % (61), alle +3,7 %; IC Punkte ≈ 0 → noch ohne Aussage.
1. A19 Schnappschuss mit Reserve-Auslöser – erledigt 02.12. 21:41.
2. A20 Splits in der Trefferquote bereinigen – erledigt 02.12. 21:41.
3. Aufgeräumt (Chef): A3-Rest (= A13, erledigt) und A5 gelöscht. A5-Test war nie abschließbar: data/users/me "runs" gibt es nicht
   (geprüft 02.12.); stray_write wird künftig nur im lokalen Seitentest geprüft. Nachtschicht muss „runs fehlt“ nicht mehr melden.
Warten weiter auf Levin: Deckel faire Mitte (Zweig vorschlag/deckel), A14 (Zweig vorschlag/wachstum), A6 Aufgaben-Texte.
Nächste Zahlen von Levins Aktien: AVGO 09.12. abends → Zahlen-Check Do 10.12. 3:41.

### 29.11.2026 (So) – Plan für die nächsten 1–2 Wochen
Lage: 4547 Aktien im Programm (alle mit Kurs), 3833 bewertet, 713 ausgefallen (316 ohne Gewinn, 191 ohne Kursziel); Fehlercode 0, pruefung leer.
Woche: +1045 Kürzel (3502 → 4547), +776 bewertet (3057 → 3833). Screener: noch 689 Kandidaten (~5 Abende), dann ist die Liste über 1 Mrd. € durch.
Gut: Übernahmen/Delistings schnell gesperrt (UTZ, HWX.TO, REC.MI, BIPC u. a.), A13–A15 erledigt, Trefferquote im Dashboard täglich frisch.
Schwach: Seite seit 25.11. gleich, A6/A5-Test weiter offen, keine Antwort von Levin zu A14 und Londoner Fonds.
Trefferquote (echt, 1 Woche ab 20.11.): 7–10 Punkte +6,0 % (41 Aktien), alle +4,8 %; IC Punkte ≈ 0 (10 Tage) → noch ohne Aussage.
Alle Aufgaben zuletzt SUCCEEDED. Nächste Zahlen von Levins Aktien: AVGO 09.12.
1. A16 Hinweis extreme faire Mitte + Vorschlag Deckel (Zweig) – erledigt 29.11. (Zweig vorschlag/deckel wartet auf Levin).
2. A18 Stichprobe neue Märkte – erledigt 01.12. (~29 geprüft, 3 Währungsfehler HK, kein sicheres Merkmal für eine Code-Lösung).
3. A17 Überblick im Dashboard – erledigt 30.11. (Seite Version 40).
4. Laufend: A15 (3:41), Screener-Aktien prüfen; nach Ende des Screeners kein Ersatz nötig.
An Levin gefragt: (1) Deckel faire Mitte (nach A16-Zahlen), (2) A6 Aufgaben-Texte aufräumen (Chef darf nach Ja update_trigger).
Frühere Pläne kurz: 22.11. (A11 Notizen, A12 Splits, A13 Trend-Rückblick, A14 Wachstum, A7) – alle erledigt; A14 als Zweig vorschlag/wachstum, wartet
auf Levins Ja (+52 bewertet, keine bisherige Aktie ändert Punkte). 25.11.: A13 Rest + A15 erledigt. A13-Ergebnis: Trend-Punkte richtige Richtung,
aber schwach (IC 1 Monat +0,031, t 1,32) → so lassen.

