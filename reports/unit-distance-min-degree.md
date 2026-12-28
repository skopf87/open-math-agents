# Einheitsabstandsgraphen mit großem Mindestgrad (MathOverflow 428798)

Frage: Wie viele Punkte hat eine Punktmenge P der Ebene mindestens, in der kein Tripel kollinear ist und jeder Punkt mindestens k Punkte
im Abstand 1 hat? Bekannt aus der Frage: 6 Punkte für k = 3, 2^k Punkte (Summen von k Einheitsvektoren), etwa 3^{k/2} (Paare mit Winkel π/3).
Q1: gibt es subexponentiell viele Punkte? Q2: ändert sich die Antwort ohne die Kollinearitätsbedingung? Q3: Variante mit beliebigem Abstand d_p je Punkt.

## Was ich zeigen kann

**A. Untere Schranke (beide Varianten, mit und ohne Kollinearität).** Die Menge hat mindestens nk/2 Einheitsabstände. Nach Spencer–Szemerédi–Trotter (1984)
gibt es höchstens C·n^{4/3} Einheitsabstände unter n Punkten (die beste mir bekannte Konstante ist etwa C ≈ 1,94, Ágoston–Pálvölgyi 2020, aus dem Gedächtnis, nicht geprüft).
Also nk/2 ≤ C n^{4/3}, d. h. n ≥ (k/2C)³ = Ω(k³). Die Antwort auf Q1 und Q2 ist daher mindestens polynomiell groß, nie kleiner als k³/60 (für große k).

**B. Konstruktion OHNE Kollinearitätsbedingung (Antwort auf Q2-Variante, Q3 ohne Kollinearität): n = k^{O(log log k)}, also subexponentiell.**
Sei m ein Produkt von j verschiedenen Primzahlen ≡ 1 (mod 4). Dann ist r_2(m) = 4·2^j, und S = {v ∈ Z² : |v|² = m} hat 4·2^j Elemente.
Skaliert man Z² mit 1/√m, sind die Vektoren in S Einheitsvektoren. Setze L = ⌈2√m⌉ und P = {0..L}² (skaliert).
S ist unter der Drehung um 90° invariant, also enthält jeder der vier abgeschlossenen Quadranten gleich viele Vektoren von S, mindestens |S|/4 = 2^j.
Für p = (x,y) in der Box wähle den Quadranten so, dass er von p aus zur Boxmitte zeigt: dann bleibt p+v wegen |Koordinaten von v| ≤ √m ≤ L/2 in der Box.
Also hat jeder Punkt mindestens k = 2^j Einheitsnachbarn und n = (L+1)² ≈ 4m. Mit m = Produkt der ersten j Primzahlen ≡ 1 (mod 4) ist log m = O(j log j) = O(log k · log log k),
also n = k^{O(log log k)}.
Direkte Prüfung des Mindestgrads ≥ r_2(m)/4: m = 1, 5, 13, 25, 65, 85, 325 ohne Ausnahme (`reports/unit_dist_box.py`).

| j | m | k = 2^j | n (Box) | 3^{k/2} | 2^k |
|---|---|---|---|---|---|
| 1 | 5 | 2 | 36 | 3 | 4 |
| 2 | 65 | 4 | 324 | 9 | 16 |
| 3 | 1105 | 8 | 4 624 | 81 | 256 |
| 4 | 32 045 | 16 | 129 600 | 6,6·10³ | 6,6·10⁴ |
| 5 | 1 185 665 | 32 | 4 748 041 | 4,3·10⁷ | 4,3·10⁹ |
| 6 | 48 612 265 | 64 | 1,9·10⁸ | 1,8·10¹⁵ | 1,8·10¹⁹ |
| 7 | 2 576 450 045 | 128 | 1,0·10¹⁰ | 3,4·10³⁰ | 3,4·10³⁸ |

Die Box schlägt die Konstruktion mit 3^{k/2} also erst ab k = 32; für kleine k sind die Konstruktionen aus der Frage besser. Mit einem k-Kern der Gitterscheibe
(`reports/unit_dist_lattice.py`) liegt der Wechsel schon bei etwa k = 23 (n = 224 041 für k = 23, m = 5525), aber für kleine k ist auch das schlechter (k = 15: 19 729 gegenüber 3^{7,5} ≈ 3 790).
Diese Punktmengen enthalten viele kollineare Tripel; sie lösen deshalb nur die Variante ohne Kollinearitätsbedingung.

**C. Folgerung für Q2.** Ohne Kollinearität liegt die Mindestgröße zwischen Ω(k³) und k^{O(log log k)}, ist also subexponentiell. Ob sich mit der Kollinearitätsbedingung (Q1) etwas ändert,
bleibt offen: mein Gitterargument liefert zwangsläufig kollineare Tripel, und kleine Störungen zerstören die Einheitsabstände (die Konfiguration ist starr).

## Was offen bleibt (negatives Ergebnis)

- Q1 (mit "kein Tripel kollinear") habe ich nicht beantwortet: weder eine subexponentielle Konstruktion noch einen Beweis, dass es keine gibt.
- Den exakten Wert für kleine k (außer k = 3 laut Frage) habe ich nicht bestimmt.
- Q3 mit Kollinearitätsbedingung: offen. Ohne sie reicht schon die Box oben (sogar mit einem gemeinsamen Abstand).
- Die Konstante C und die Referenzen (Spencer–Szemerédi–Trotter, Ágoston–Pálvölgyi) stammen aus dem Gedächtnis.
