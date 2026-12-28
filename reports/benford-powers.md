# Benford-Gesetz für Potenzen (MathOverflow 141822)

Frage: Morrow (2010) zeigt: für eine Zufallsvariable X mit stetiger Dichte gibt es zu jedem ε > 0 ein α*, sodass (X/σ)^α für alle α ≥ α* bis auf ε dem Benford-Gesetz folgt.
Wie schnell? Welche Konsequenzen hat das? (Der Fragetext ist eine offene Diskussion; ich habe die quantitative Seite berechnet.)

## Rechnung

Die erste Ziffer von |X|^α hängt an der Verteilung von frac(α·log₁₀|X|). Deren k-ter Fourier-Koeffizient ist die Mellin-Transformierte E|X|^{it} mit t = 2πkα/ln 10.
Benford entspricht der Gleichverteilung dieses Bruchteils. Die Abweichung wird also vom Abfall von |E|X|^{it}| in t bestimmt.

- Halbnormal (X ~ N(0,1)): E|X|^{it} = 2^{it/2}Γ((1+it)/2)/√π, und |Γ((1+it)/2)| fällt wie e^{−π|t|/4}. Für k = 1 ergibt das ein Abklingen wie exp(−π²α/(2 ln 10)) = exp(−2,143·α).
- Exp(1): E X^{it} = Γ(1+it), |Γ(1+it)| ~ √(2π|t|)·e^{−π|t|/2}, also Abklingen wie exp(−π²α/ln 10) = exp(−4,286·α) mal ein polynomieller Faktor.
- Der Betrag |φ_k| ist invariant unter Skalierung X → X/σ (nur die Phase ändert sich), die Rate hängt also nicht von σ ab; die maximale Ziffernabweichung kann bei gleichem |φ_1| von σ abhängen.

Numerik (`reports/benford_power.py`, mpmath mit 50 Stellen, exakte Summe über alle Dekaden n, Ausgabe `reports/benford_power_output.txt`): größte Abweichung der Ziffernwahrscheinlichkeiten von log₁₀(1+1/d):

| α | N(0,1): max. Abweichung | N(0,1): |φ_1| | Exp(1): max. Abweichung | Exp(1): |φ_1| |
|---|---|---|---|---|
| 0,5 | 0,136 | 0,481 | 0,111 | 0,343 |
| 1 | 0,0585 | 0,166 | 0,0286 | 0,0570 |
| 2 | 5,7·10⁻³ | 1,9·10⁻² | 5,1·10⁻⁴ | 1,1·10⁻³ |
| 3 | 1,1·10⁻³ | 2,3·10⁻³ | 8,1·10⁻⁶ | 1,9·10⁻⁵ |
| 4 | 1,3·10⁻⁴ | 2,7·10⁻⁴ | 1,2·10⁻⁷ | 3,0·10⁻⁷ |
| 6 | 1,2·10⁻⁶ | 3,7·10⁻⁶ | 2,0·10⁻¹¹ | 6,9·10⁻¹¹ |
| 8 | 2,6·10⁻⁸ | 5,1·10⁻⁸ | 5,0·10⁻¹⁵ | 1,5·10⁻¹⁴ |
| 10 | 2,3·10⁻¹⁰ | 7,0·10⁻¹⁰ | 1,6·10⁻¹⁸ | 3,2·10⁻¹⁸ |
| 12 | 2,6·10⁻¹² | 9,6·10⁻¹² | 3,2·10⁻²² | 6,6·10⁻²² |

Zwischen α = 8 und 10 sinkt |φ_1| für die Normalverteilung um den Faktor 0,0138, das entspricht der vorhergesagten Rate e^{−2,143·α} (e^{−2,143·2} = 0,0138).
Bei Exp(1) ist die gemessene Rate etwa 4,23 pro α (vorhergesagt 4,286 plus polynomieller Faktor).

## Folgerungen

- Für N(0,1) selbst (α = 1) liegt die größte Abweichung der Ziffernwahrscheinlichkeiten bei etwa 0,059, also sichtbar weit von Benford; das erklärt die Enttäuschung des Fragestellers.
- Schon α = 3 liefert für die Normalverteilung eine Abweichung unter 10⁻³, α = 6 unter 10⁻⁵, und es wird exponentiell besser. Das α* in Morrows Satz wächst für feste ε also nur logarithmisch in 1/ε: α* ≈ ln(1/ε)/2,143 plus eine Konstante für die Normalverteilung.
- Das ist für Dichten mit Mellin-Transformierter, die exponentiell abfällt, zu erwarten; für Dichten, bei denen die Mellin-Transformierte langsamer abfällt, wäre die Rate kleiner. Ich habe nur die beiden Beispiele gerechnet.
- Praktisch: Wer Benford-Verhalten erwartet, sollte nicht X, sondern eine Größe wie X^α (oder eine Größe, die sich über viele Größenordnungen erstreckt) betrachten. Das ist eine Deutung, kein Satz.

## Was offen bleibt

- Das Abfallverhalten habe ich nur für N(0,1) und Exp(1) analytisch angegeben (Standardformeln für |Γ|) und nur dort numerisch geprüft. Für beliebige stetige Dichten gibt es keine allgemeine Rate (ob Morrows Satz eine gleichmäßige Rate hergibt, weiß ich nicht).
- Morrows Arbeit habe ich nicht gelesen; die Aussage zitiere ich aus der Frage.
