# Graph Report - aktien-daten  (2026-12-02)

## Corpus Check
- 9 files · ~15,978 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 2 file(s) not represented in the graph (top: (none) 2)

## Summary
- 174 nodes · 367 edges · 11 communities (9 shown, 2 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `acf85b67`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- json
- universum.py
- fetch.py
- main
- bewertung.py
- texte
- screener.py
- fx_von
- rueckblick_trend.py
- vorhersagekraft.py
- name_wahl

## God Nodes (most connected - your core abstractions)
1. `main()` - 20 edges
2. `bewerte()` - 18 edges
3. `grunddaten()` - 11 edges
4. `main()` - 11 edges
5. `texte()` - 9 edges
6. `main()` - 9 edges
7. `main()` - 9 edges
8. `de()` - 8 edges
9. `trefferquote()` - 8 edges
10. `main()` - 8 edges

## Surprising Connections (you probably didn't know these)
- `berechnen()` --calls--> `splits_laden()`  [EXTRACTED]
  vorhersagekraft.py → schnappschuss.py
- `berechnen()` --calls--> `kurs_vorher_bereinigt()`  [EXTRACTED]
  vorhersagekraft.py → schnappschuss.py

## Import Cycles
- None detected.

## Communities (11 total, 2 thin omitted)

### Community 0 - "json"
Cohesion: 0.14
Nodes (12): git(), letzte_je_tag(), main(), bewerten(), datenstand_datum(), gruppe(), handel_vorbei(), main() (+4 more)

### Community 1 - "universum.py"
Cohesion: 0.27
Nodes (4): hat_kurs(), lies(), main(), yahoo()

### Community 2 - "fetch.py"
Cohesion: 0.15
Nodes (14): basis(), dividende_anteil(), fcf_aus_cashflow(), fcf_zeile(), grunddaten(), grunddaten_sicher(), jetzt(), kurse_und_trends() (+6 more)

### Community 3 - "main"
Cohesion: 0.15
Nodes (9): boersentage_bis(), feinwertung(), kuerzel_verdacht(), kurzname(), lade(), main(), lade_daten(), pruefe_zeile() (+1 more)

### Community 4 - "bewertung.py"
Cohesion: 0.13
Nodes (11): bewerte(), branche(), dcf_wert(), eur_von(), hype(), nachricht(), r2(), rf() (+3 more)

### Community 5 - "texte"
Cohesion: 0.24
Nodes (7): datum_de(), de(), geld(), kurs_text(), liste_text(), pz(), texte()

### Community 6 - "screener.py"
Cohesion: 0.23
Nodes (7): abfragen(), firma(), fx_tabelle(), heimat(), laender(), main(), zweitlisting()

### Community 8 - "rueckblick_trend.py"
Cohesion: 0.20
Nodes (8): auswerten(), laden_test(), laden_yahoo(), main(), signale(), spearman(), stichprobe(), trend()

### Community 9 - "vorhersagekraft.py"
Cohesion: 0.16
Nodes (9): kurs_vorher_bereinigt(), _split_datum(), splits_laden(), berechnen(), fuenftel(), handelstag(), raenge(), spearman() (+1 more)

## Knowledge Gaps
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `main()` connect `main` to `json`, `bewertung.py`, `texte`, `fx_von`, `rueckblick_trend.py`?**
  _High betweenness centrality (0.098) - this node is a cross-community bridge._
- **Should `json` be split into smaller, more focused modules?**
  _Cohesion score 0.13763440860215054 - nodes in this community are weakly interconnected._
- **Why does `bewerte()` connect `bewertung.py` to `name_wahl`, `main`, `texte`, `fx_von`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Should `bewertung.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12648221343873517 - nodes in this community are weakly interconnected._