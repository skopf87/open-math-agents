# Maximale Anzahl der 4-Färbungen von Triangulierungen ohne trennende Dreiecke (MathOverflow 85105)

Frage: f(n) = maximale Zahl der Kanten-3-Färbungen (äquivalent: 4-Färbungen der Knoten, modulo S_4, also P(G,4)/24) unter ebenen
einfachen Triangulierungen mit n Knoten, in denen jeder 3-Kreis eine Fläche berandet (kein trennendes Dreieck, für n ≥ 6 gleich 4-zusammenhängend).
Gesucht sind Literatur und exakte Werte der Folge f(n).

## Methode

1. Alle Graphen erzeugt mit `plantri -c4 -a n` (plantri 5.5). Die Anzahlen 1, 1, 2, 4, 10, 25, 87, 313, 1357, 6244, 30926, 158428, 836749, 4504607
   (n = 6 bis 19) stimmen mit der Tabelle in plantri-guide.txt überein.
2. P(G,4) durch Backtracking (`reports/count4col.c`), f = P/24. Kontrolle: Oktaeder (n = 6) hat P = 96, f = 4.
3. Für n = 6..17 zusätzlich: wie viele Graphen erreichen das Maximum, und welches ist der zweitgrößte Wert.
Rohwerte: `reports/f_values.txt`.

## Ergebnis

| n | Graphen | f(n) = Maximum | erreicht von | zweitgrößter Wert |
|---|---|---|---|---|
| 6 | 1 | 4 | 1 | – |
| 7 | 1 | 5 | 1 | – |
| 8 | 2 | 12 | 1 | 3 |
| 9 | 4 | 21 | 1 | 9 |
| 10 | 10 | 44 | 1 | 28 |
| 11 | 25 | 85 | 1 | 41 |
| 12 | 87 | 172 | 1 | 92 |
| 13 | 313 | 341 | 1 | 169 |
| 14 | 1357 | 684 | 1 | 348 |
| 15 | 6244 | 1365 | 1 | 681 |
| 16 | 30926 | 2732 | 1 | 1372 |
| 17 | 158428 | 5461 | 1 | 2729 |
| 18 | 836749 | 10924 | (nicht gezählt) | – |
| 19 | 4504607 | 21845 | (nicht gezählt) | – |

Der Maximierer ist für n = 6..17 jeweils die Bipyramide über dem (n−2)-Kreis (Gradfolge 4,…,4,n−2,n−2), eindeutig. Für n = 18, 19 stimmt der Maximalwert mit der Bipyramide überein,
Eindeutigkeit habe ich dort nicht geprüft.

**Beobachtung (Vermutung, geprüft für n = 6..19; bewiesen nur der Wert der Bipyramide selbst):**

    f(n) = (2^{n−2} + 2·(−1)^n)/6 + [n gerade]

Folge: 4, 5, 12, 21, 44, 85, 172, 341, 684, 1365, 2732, 5461, 10924, 21845.

**Wert der Bipyramide.** Pole u, v über dem Kreis C_m, m = n−2. Haben u und v dieselbe Farbe, bleiben 3 Farben für C_m: 2^m + 2(−1)^m Färbungen.
Haben sie verschiedene Farben (4·3 = 12 Möglichkeiten), bleiben 2 Farben für C_m: 2 Färbungen bei geradem m, 0 bei ungeradem m. Also
P = 4(2^m + 2(−1)^m) + 24·[m gerade] und f = P/24, das ist die Formel oben. Asymptotisch f(n) ≈ (2/3)·2^{n−4}, passend zur Größenordnung 2^{n−4} in der Frage.

## Was offen bleibt (negatives Ergebnis)

- Dass die Bipyramide für alle n das Maximum liefert, ist NICHT bewiesen, nur bis n = 19 geprüft (bis n = 17 eindeutig).
- Literatur: Ich habe nach Referenzen nicht gesucht, obwohl die Frage genau darum bittet. Ob die Vermutung bekannt ist, weiß ich nicht.
- Die dualen kubischen Graphen sind die Prismen. Ein Beweis ginge vermutlich über Induktion mit den Reduktionen für 4-zusammenhängende Triangulierungen (nicht versucht).
- Nur das Maximum ist untersucht. Die ebenfalls berechneten Minima habe ich nicht ausgewertet.
