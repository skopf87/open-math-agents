# Überdeckungsradius und tiefe Löcher des Tensorprodukts zweier Gitter (MathOverflow 375052)

Frage: Für λ_1 gilt λ_1(L_0⊗L_1) = λ_1(L_0)λ_1(L_1) (Kitaoka, wenn min(n_0,n_1) ≤ 43). Gibt es Analoges für den Überdeckungsradius ρ und die tiefen Löcher von L_0⊗L_1?

## Methode

Überdeckungsradius über die periodische Delaunay-Zerlegung (qhull, `scipy`): ρ = größter Umkugelradius einer Delaunay-Zelle, tiefe Löcher = Umkugelmittelpunkte der größten Zellen.
Gitterpunkte |z_i| ≤ R in Koordinaten (R = 2 oder 3, je nach Dimension). Das Tensorprodukt hat die Basis b_i⊗c_j (Kronecker-Produkt der Basisvektoren).
Code: `reports/lattice_cover.py`. Validierung (`reports/lattice_cover_validation.txt`): ρ(Z³) = 0,8660, ρ(Z⁴) = 1, ρ(A₂, Minimalnorm 1) = 0,5774, ρ(fcc, Minimalnorm √2) = 1, ρ(D₄, Minimalnorm √2) = 1, alle wie bekannt.

## Ergebnisse (Dimension 4, also Tensorprodukte zweier 2-dimensionaler Gitter)

Exakte Fälle (`reports/tensor_cover_exp1_output.txt`):

| L_0 ⊗ L_1 | ρ(L_0) | ρ(L_1) | ρ(L_0⊗L_1) | ρ/(ρ_0ρ_1) |
|---|---|---|---|---|
| Z² ⊗ Z² | 0,7071 | 0,7071 | 1,0000 | 2,000 |
| Z² ⊗ A₂ | 0,7071 | 0,5774 | 0,8165 | 2,000 |
| A₂ ⊗ A₂ | 0,5774 | 0,5774 | 0,7071 | 2,121 (= 3/√2) |

80 zufällige reduzierte 2D-Gitterpaare (`reports/tensor_cover_exp2.py`, Ausgabe `tensor_cover_exp2_output.txt`):

1. ρ(L_0⊗L_1)/(ρ_0ρ_1) lag stets zwischen 2,0002 und 2,1065 (Median 2,018); der größte Wert 2,1213 kommt bei A_2⊗A_2 vor.
2. λ_1(L_0⊗L_1) = λ_1(L_0)λ_1(L_1) in allen Paaren (konsistent mit Kitaoka).
3. Ein reiner Tensor h_0⊗h_1 tiefer Löcher der Faktoren ist in **keinem** Fall ein tiefes Loch des Produkts. Sein Abstand zum Gitter L_0⊗L_1 war aber in allen 83 Fällen **genau** ρ_0ρ_1
   (das ist immer ≤ ρ_0ρ_1, weil der Ursprung ein Gitterpunkt im Abstand ‖h_0‖‖h_1‖ = ρ_0ρ_1 ist; beobachtet wurde Gleichheit, es gibt also keinen näheren Gitterpunkt).

Bekannt/trivial: Z^a⊗L ≅ L^a hat ρ = √a·ρ(L), das ist 2·ρ(Z^a)ρ(L); das Verhältnis 2 wird also angenommen.

## Einordnung

- In Dimension 4 gilt in allen getesteten Fällen ρ(L_0⊗L_1) ≥ 2ρ(L_0)ρ(L_1), und das Verhältnis ist nach oben durch etwa 2,13 beschränkt. Das ist **kein** direktes Analogon zu λ_1:
  der Überdeckungsradius ist nicht multiplikativ, und die tiefen Löcher sind nicht die reinen Tensoren tiefer Löcher der Faktoren.
- Eine Aussage über die Form tiefer Löcher von L_0⊗L_1 (z. B. für L_1 = Leech oder Gosset) kann ich aus diesen niedrigen Dimensionen nicht ableiten.

## Was offen bleibt

- Nur Dimension 4 (Faktoren der Dimension 2) wurde berechnet. Der sechsdimensionale Fall A_2⊗A_3 (`reports/tensor_cover_exp3.py`) lief über 15 Minuten ohne Ergebnis (stark entartete Delaunay-Zerlegung) und wurde abgebrochen; ohne Ergebnis.
- Die Beobachtungen sind numerisch (Gleitkomma, qhull) an 83 Paaren, ohne Beweis. Die Schranke 2ρ_0ρ_1 ist nur eine Beobachtung; ob sie allgemein gilt, weiß ich nicht.
- Literatur habe ich nicht durchsucht.
