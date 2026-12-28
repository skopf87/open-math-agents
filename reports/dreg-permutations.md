# d-reguläre Permutationen (MathOverflow 168885)

Frage: Wie viele d-reguläre Permutationen von [n] gibt es? Eine Permutation heißt d-regulär, wenn kein Zykel zwei verschiedene
Elemente x, y mit |x−y| < d enthält. Bezeichnung hier: a_d(n). Für d-reguläre *Mengenpartitionen* ist bekannt (Kasraoui): B_{n−d+1}.

## Was ich gefunden habe

**Zusammenhang.** a_d(n) = Σ_π Π_{B∈π} (|B|−1)!, Summe über d-reguläre Mengenpartitionen π von [n] ((|B|−1)! zyklische Anordnungen je Block).

**Satz 1.** Für n ≤ 2d ist a_d(n) = B_{n−d+1} (für n ≥ d; und a_d(n) = 1 für n ≤ d).
Beweis: Drei Elemente x<y<z eines Blocks haben z−x ≥ 2d, also n ≥ 2d+1. Für n ≤ 2d haben alle Blöcke höchstens 2 Elemente, das Gewicht (|B|−1)! ist stets 1,
und a_d(n) zählt die d-regulären Partitionen, das sind B_{n−d+1} (Kasraoui, zitiert, nicht neu bewiesen). ∎

**Satz 2.** a_d(2d+1) = B_{d+2} + B_d.
Beweis: Für n = 2d+1 kann nur der Block {1, d+1, 2d+1} Größe 3 haben (ein größerer Block hat z−x ≥ 2d, nur x=1, z=2d+1, und y−1 ≥ d, 2d+1−y ≥ d erzwingt y = d+1);
sein Gewicht ist 2, alle anderen Partitionen haben Gewicht 1. Also a_d(2d+1) = B_{d+2} + #(d-reguläre Partitionen mit diesem Block).
Die übrigen Elemente 2..d und d+2..2d liegen je innerhalb einer Hälfte näher als d, sind also nie im selben Block; Paare (x,y) mit x in 2..d, y in d+2..2d sind erlaubt
genau dann, wenn y−x ≥ d. Mit x = i+1, y = d+1+j (1 ≤ i,j ≤ d−1) heißt das j ≥ i. Gezählt werden also beliebige Mengen nichtschlagender Türme auf dem Treppenbrett
der Größe d−1, und deren Anzahl ist B_d (Rook-Zahlen des Treppenbretts sind S(d, d−k)). ∎

Beide Sätze stimmen mit der Rechnung für d = 2..8 überein (`reports/dreg_explore.py`).

## Zahlen

Berechnet mit `reports/dreg_perm.py` (Dynamische Programmierung über das Einfügen von 1..n; Zustand = Zyklengrößen im Fenster der letzten d−1 Elemente und
die Größen der übrigen Zykel). Das DP stimmt mit Brute-Force überein für d = 1..4, n ≤ 7 und d = 2..5, n = 8, 9. Werte n = 0..18 in `reports/dreg_table_output.txt`:

    d=2: 1, 1, 1, 2, 5, 17, 69, 338, 1907, 12321, 89289, 720042, 6388717, 61940357, ...
    d=3: 1, 1, 1, 1, 2, 5, 15, 57, 255, 1304, 7624, 50094, 364709, 2923181, ...
    d=4: 1, 1, 1, 1, 1, 2, 5, 15, 52, 218, 1060, 5829, 35623, 241644, ...

Eine Suche in OEIS nach Anfangsstücken (17,69,338,1907,12321 / 57,255,1304,7624 / 218,1060,5829,35623 / 1,1,2,5,17,69,338) ergab keinen Treffer.
(Ich habe den Suchdienst nicht mit einer bekannten Folge getestet; "kein Treffer" ist also nicht ganz abgesichert.)

## Was offen bleibt (negatives Ergebnis)

- Eine geschlossene Formel oder Rekursion für a_d(n) habe ich nicht gefunden. Satz 1 und 2 geben nur die ersten beiden Stufen.
- Der Überschuss a_d(2d+2) − B_{d+3} ist für d = 2..7: 17, 52, 183, 723, 3154, 15009. Ein Muster habe ich dort nicht erkannt.
- Aussagen wie Differenzierbarkeit der Erzeugendenfunktion oder Asymptotik habe ich nicht untersucht.
