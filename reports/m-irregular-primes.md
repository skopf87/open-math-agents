# m-irreguläre Primzahlen (MathOverflow 415124)

Frage (der gespeicherte Text bricht mitten im Satz ab): Für quadratfreies m ≢ 3 mod 4 sei χ der Charakter von Q(√−m) (Führer 4m). Gibt es einen Grund, warum es nur endlich viele Primzahlen p
mit p | B_{1,χω_p^{−2}} geben sollte? (Dies wäre eine Bedingung dafür, dass p m-irregulär ist; der Fragesteller hält Endlichkeit für möglich.)

## Methode

Zwei Verfahren (`reports/mirreg.py`):

A. exakt für kleine p: nach Kummer-Kongruenz p | B_{1,χω^{−2}} ⟺ p | Zähler von B_{p−2,χ}/(p−2), mit B_{k,χ} = N^{k−1}·Σ_{a=1}^{N} χ(a) B_k(a/N), N = 4m (Brüche in Python).

B. schnell: S = Σ_{a ≤ Np, ggT(a,Np)=1} χ(a)·ω(a)^{−2}·a mit Teichmüller-Lift ω(a) ≡ a^p mod p²; B_{1,ψ} = S/(Np), also p | B_{1,ψ} ⟺ p² | S.

Gegenprobe: die beiden Verfahren stimmen für alle 323 Paare (m,p) mit p ≤ 150 und m ∈ {1,2,5,6,10,13,14,17,21,22} überein (`python3 mirreg.py check`).
In allen Rechnungen war S durch p teilbar, d. h. B_{1,ψ} ist p-ganz (Spalte „non-integral“ stets 0).

## Ergebnis

Scan aller Primzahlen 5 ≤ p ≤ 10⁴ für 19 Werte m (1, 2, 5, 6, 10, 13, 14, 17, 21, 22, 26, 29, 30, 33, 34, 37, 38, 41, 42), Rohdaten `reports/mirreg_scan_10000.txt`.
Beispiele: m = 1: p = 149, 241; m = 2: p = 1019; m = 5: p = 109, 733; m = 6: p = 1097; m = 10: p = 23, 89, 103; m = 13: p = 19, 521; m = 14: p = 1489; m = 26: p = 3041; m = 38: p = 67, 1523.
Größter Treffer p = 3041 (m = 26).

| Bereich | Treffer (19 m zusammen) | erwartet bei Wahrscheinlichkeit 1/p je Primzahl |
|---|---|---|
| 5 ≤ p ≤ 10⁴ | 22 | 29,7 |
| 100 < p ≤ 10⁴ | 11 | 12,9 |

Für m = 1, 2, 5, 6 bis p ≤ 5·10⁴ (`reports/mirreg_scan_50000.txt`): keine weiteren Treffer über 10⁴; erwartet wären etwa 0,16 pro m, also mit Wahrscheinlichkeit rund 85 % keiner.

## Einordnung

- Die Treffer folgen gut dem Modell „p teilt B_{1,χω^{−2}} mit Wahrscheinlichkeit etwa 1/p“, wie man es von den irregulären Primzahlen kennt (Siegel-Heuristik: Anteil e^{−1/2}).
  Da Σ 1/p divergiert (wie log log X), erwartet man damit unendlich viele solche Primzahlen, aber extrem langsam: etwa log log X − const Treffer bis X.
- Ein Grund für Endlichkeit ist in den Daten nicht zu erkennen. Dass es bis 5·10⁴ bei m = 1, 2, 5, 6 nach 10⁴ keine Treffer mehr gab, ist mit diesem langsamen Wachstum verträglich (Poisson).
- Einen Beweis der Unendlichkeit habe ich nicht, und ich weiß nicht, ob einer bekannt ist.

## Was offen bleibt

- Heuristik, kein Beweis in beide Richtungen; die Daten können eine endliche Menge nicht ausschließen.
- Der Text der Frage ist abgeschnitten; ich habe nur die Bedingung p | B_{1,χω_p^{−2}} getestet, nicht die Äquivalenz „m-irregulär ⟺ irregulär und …“, die der Fragesteller behauptet.
- Nur p ≥ 5 (für p = 3 ist ω² trivial) und p ∤ m.
