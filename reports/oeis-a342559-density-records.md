# OEIS A342559: Dichterekorde für Kugeln in der Randschicht (Problem `oeis-a342559`)

Frage: Folgen auf 48 genau die Terme 72, 78, 84, 92, 98, 120 (in dieser Reihenfolge, ohne weitere dazwischen)? ρ(n) = n r³/(R³ − (R−2r)³), r maximal bei bester Packung von n Punkten auf der Kugel (Tammes-Problem).
Für das Problem existiert bereits ein offener PR im Haupt-Repo (es braucht kein neues Statement).

## Methode

`reports/tammes_density.py`: Softmin-Optimierung (L-BFGS mit Exponenten 4 bis 4096) von zufälligen Startkonfigurationen, danach SLSQP-Politur der besten Kandidaten; r = s/(1+s) mit s = sin(θ/2), θ = Winkelabstand der Punkte.
n = 2 bis 125; 600 Starts für n ≤ 30, 300 für n ≤ 60, 150 darüber (`tammes_run.py`, Rohdaten `tammes_results.jsonl`, Auswertung `tammes_records.py` / `tammes_records_output.txt`).
Alle gefundenen Konfigurationen sind gültige Packungen, d. h. jedes ρ_found(n) ist eine **untere Schranke** für das wahre bestmögliche ρ(n).

**Validierung:** Für n = 12, 13, 14, 20, 24, 32 stimmen die gefundenen Winkel mit den bekannten Optima überein (63,4349°; 57,1367°; 55,6706°; 47,4310°; 43,6908°; 37,4752°).
(Bei n = 13 und 14 brauchte es 600 Starts; mit 12 bis 200 Starts blieb die Suche in lokalen Optima hängen.)

## Ergebnis

Rekorde nach meiner Rechnung (ρ(n) größer als alle früheren): 2, 3, 4, 6, 8, 9, 10, 11, 12, 20, 24, 32, 38, 42, 44, 48, **72, 78, 84, 92, 98**, 124.

- Alle 16 in OEIS gelisteten Terme bis 48 werden reproduziert, keine zusätzlichen.
- Die vermuteten Terme 72, 78, 84, 92, 98 werden reproduziert, mit Abständen zum bisherigen Maximum von +0,08 %, +0,10 %, +0,13 %, +0,24 %, +0,41 %. Zwischen 48 und 98 findet meine Suche keinen weiteren Rekord;
  die nächstbesten Nicht-Rekorde liegen mindestens etwa 0,3 % unter dem laufenden Maximum.
- **n = 120:** gefunden θ = 19,26474°, ρ = 0,554781. Das liegt 0,07 % unter ρ(98) = 0,555178; für einen Rekord bräuchte n = 120 den Winkel θ ≥ 19,27176°, also 0,007° mehr (0,037 %).
  Dasselbe Ergebnis lieferten drei unabhängige Zufallsläufe (150 + 2×300 Starts) und vier unabhängige Basin-Hopping-Läufe (`tammes_focus.jsonl`, `tammes_hop120.jsonl`). Eine ikosaedersymmetrische Orbit-Packung (Ordnung 120) ist mit θ = 15,11° viel schlechter.
- **n = 124:** gefunden ρ = 0,555254, knapp über ρ(98) (+0,014 %). Wäre ρ(120) wirklich ≥ 0,555254, wäre 124 kein Rekord. Die Reihenfolge ab 98 hängt also an Differenzen von etwa 0,01 % bis 0,04 %.

## Einordnung

- Meine Rechnung stützt die vermutete Fortsetzung 72, 78, 84, 92, 98 und das Fehlen weiterer Rekorde dazwischen (soweit meine Packungen die besten bekannten sind; zu gering gefundene Werte bei Zwischen-n könnten Rekorde verdecken, bei einigen n mit nur 150 Starts ist das nicht auszuschließen).
- Der Term 120 wird **nicht** bestätigt: mit dem besten von mir gefundenen Wert fehlen 0,037 % im Winkel. Das kann daran liegen, dass die bekannte beste Packung für n = 120 besser ist als meine (symmetrische Strukturen sind für Zufallssuchen schwer zu finden) oder daran, dass 120 kein Rekord ist. Ich kann es nicht entscheiden.
- Ein Beweis ist das alles nicht: Optimalität von Tammes-Packungen ist nur für n ≤ 14 und n = 24 bewiesen.

## Was offen bleibt

- Ich kenne die besten bekannten Winkel für n > 32 nicht aus der Literatur und habe sie nicht verglichen (keine Tabelle verfügbar).
- Die Dichte hängt nur über den Winkel an der Packung; ein kleiner Fehler im Winkel (< 0,01°) kann Rekordstatus kippen, siehe n = 120.
- n > 125 nicht berechnet.
