# Graph Report - aktien-daten  (2026-12-11)

## Corpus Check
- 9 files · ~17,277 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 2 file(s) not represented in the graph (top: (none) 2)

## Summary
- 187 nodes · 398 edges · 13 communities (11 shown, 2 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9e73aa7e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- rueckwirkend.py
- universum.py
- fetch.py
- main
- bewertung.py
- texte
- screener.py
- fx_von
- rueckblick_trend.py
- json
- vorhersagekraft.py
- main
- splits_laden

## God Nodes (most connected - your core abstractions)
1. `main()` - 21 edges
2. `bewerte()` - 19 edges
3. `grunddaten()` - 13 edges
4. `main()` - 11 edges
5. `texte()` - 9 edges
6. `main()` - 9 edges
7. `main()` - 9 edges
8. `trefferquote()` - 9 edges
9. `de()` - 8 edges
10. `num()` - 8 edges

## Surprising Connections (you probably didn't know these)
- `berechnen()` --calls--> `splits_laden()`  [EXTRACTED]
  vorhersagekraft.py → schnappschuss.py
- `berechnen()` --calls--> `kurs_vorher_bereinigt()`  [EXTRACTED]
  vorhersagekraft.py → schnappschuss.py

## Import Cycles
- None detected.

## Communities (13 total, 2 thin omitted)

### Community 0 - "rueckwirkend.py"
Cohesion: 0.33
Nodes (4): git(), letzte_je_tag(), main(), bewerten()

### Community 1 - "universum.py"
Cohesion: 0.20
Nodes (5): name_wahl(), hat_kurs(), lies(), main(), yahoo()

### Community 2 - "fetch.py"
Cohesion: 0.13
Nodes (16): basis(), dividende_anteil(), ex_datum(), fcf_aus_cashflow(), fcf_zeile(), grunddaten(), grunddaten_sicher(), insider_6m() (+8 more)

### Community 3 - "main"
Cohesion: 0.15
Nodes (9): boersentage_bis(), feinwertung(), kuerzel_verdacht(), kurzname(), lade(), main(), lade_daten(), pruefe_zeile() (+1 more)

### Community 4 - "bewertung.py"
Cohesion: 0.11
Nodes (12): bewerte(), branche(), dcf_wert(), eur_von(), hype(), insider_netto(), nachricht(), r2() (+4 more)

### Community 5 - "texte"
Cohesion: 0.24
Nodes (7): datum_de(), de(), geld(), kurs_text(), liste_text(), pz(), texte()

### Community 6 - "screener.py"
Cohesion: 0.23
Nodes (7): abfragen(), firma(), fx_tabelle(), heimat(), laender(), main(), zweitlisting()

### Community 8 - "rueckblick_trend.py"
Cohesion: 0.16
Nodes (10): auswerten(), fuenftel(), ic_reihe(), laden_test(), laden_yahoo(), main(), signale(), spearman() (+2 more)

### Community 9 - "json"
Cohesion: 0.29
Nodes (5): datenstand_datum(), gruppe(), kurs_vorher_bereinigt(), trefferquote(), wochen_reihe()

### Community 10 - "vorhersagekraft.py"
Cohesion: 0.23
Nodes (6): berechnen(), fuenftel(), handelstag(), raenge(), spearman(), tage_laden()

### Community 11 - "main"
Cohesion: 0.25
Nodes (5): handel_vorbei(), main(), schnappschuss(), stand_fertig(), _stand_ny_stunde()

## Knowledge Gaps
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `main()` connect `main` to `rueckwirkend.py`, `bewertung.py`, `texte`, `fx_von`, `rueckblick_trend.py`, `json`?**
  _High betweenness centrality (0.094) - this node is a cross-community bridge._
- **Should `fetch.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1310344827586207 - nodes in this community are weakly interconnected._
- **Why does `bewerte()` connect `bewertung.py` to `universum.py`, `main`, `texte`, `fx_von`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Should `bewertung.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11076923076923077 - nodes in this community are weakly interconnected._
- **Why does `main()` connect `main` to `rueckwirkend.py`, `json`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._