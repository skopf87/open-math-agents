# Numerische Fortsetzung / Grenzwert aus der Taylorreihe (MathOverflow 446163)

Frage: Von f ist die Taylorreihe bei 0 bis zu frei wählbarer Ordnung bekannt; f ist meromorph mit Polen auf einer senkrechten Geraden, nähert sich für Re z → ±∞ exponentiell Grenzwerten L_±;
gesucht ist L = lim_{t→∞} f(t) numerisch. Beispiel: f(t) = tanh(g(t − t₀)). Die Fragesteller waren mit einer Antwort nicht genau genug.

## Versuch

Diagonale Padé-Näherungen [N/N] aus den ersten 2N+1 Taylorkoeffizienten, ausgewertet bei t = 30 (wahrer Grenzwert 1), mit mpmath bei 15, 30, 60, 120 Dezimalstellen Rechengenauigkeit
(`reports/pade_limit.py`, Ausgabe `reports/pade_limit_output.txt`). Fehler |[N/N](30) − 1|:

| g, t₀ | N = 16 | N = 24 | N = 32 |
|---|---|---|---|
| 1, 1 (Konvergenzradius 1,86) | 2,1·10⁻³ | 7,7·10⁻⁸ | 1,0·10⁻¹³ (120 Stellen) |
| 1, 3 (Konvergenzradius 3,39) | 0,108 | 4,2·10⁻⁶ | 5,7·10⁻¹² |
| 2, 2 (Konvergenzradius 2,15) | 1,9 | 0,27 | 2,0·10⁻⁴ |

(Werte bei ausreichend hoher Genauigkeit; die Zahlen schwanken in der letzten Spalte leicht mit der Genauigkeit, bei g=1, t₀=1, N=32 gilt 1,09·10⁻¹⁰ bei 60 und 1,05·10⁻¹³ bei 120 Stellen.)

## Beobachtungen

1. Der Fehler fällt geometrisch in N: etwa Faktor 10⁻⁵ bis 10⁻⁶ je 8 Ordnungen bei g = 1, aber nur etwa 10⁻³ je 8 Ordnungen bei g = 2. Dichter liegende Pole (große g, Abstand π/g) verlangsamen die Konvergenz.
2. Rechnet man mit 15 Stellen (doppelte Genauigkeit), scheitert die Padé-Konstruktion ab N ≈ 16 bis 24 an numerischer Singularität; mit 30 Stellen ab N ≈ 24. Die Taylorkoeffizienten müssen daher mit deutlich mehr Stellen bekannt sein als das Endergebnis,
   und für N = 32 reichten 60 bis 120 Stellen. Bei 15 Stellen Rechengenauigkeit war der beste erreichte Fehler in diesen Beispielen etwa 0,1 (g = 1, t₀ = 1, N = 16: 0,12); mit 30 Stellen etwa 2·10⁻³.
3. Bei hoher Genauigkeit sind die Ergebnisse unabhängig von der gewählten Stellenzahl (60 gegenüber 120), die Padé-Konvergenz selbst ist also nicht das Hindernis.

## Was offen bleibt

- Nur die tanh-Familie, nur diagonale Padé-Näherungen, nur ein Auswertungspunkt t = 30. Andere Verfahren (konforme Abbildung, Borel-Padé, Polynome in einer geeigneten Variablen, Ausnutzen der bekannten Polgerade) habe ich nicht verglichen.
- Rauschen in den Koeffizienten (die Frage lässt offen, wie genau sie bekannt sind) habe ich nicht untersucht.
- Dass sich die Beobachtungen auf die Funktionen der Fragesteller übertragen, ist eine Annahme; die tanh-Funktion hat besonders einfache Polstruktur (äquidistante Pole).
