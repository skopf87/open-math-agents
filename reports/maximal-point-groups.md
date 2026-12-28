# Klassifikation maximaler Punktgruppen (MathOverflow 392733)

Frage: Sind die maximalen endlichen Punktgruppen (ohne echte endliche Obergruppe gleicher Dimension) in einer Dimension über 4 vollständig klassifiziert?

## Lesart

In O(n) selbst gibt es keine maximalen endlichen Untergruppen (schon in O(2) gilt D_k ⊂ D_{2k} ⊂ …). Die Frage ergibt nur für kristallographische Gruppen Sinn, also für endliche Untergruppen von GL_n(Z) bzw. GL_n(Q).
Das ist meine Annahme; der Fragetext sagt es nicht.

## Antwort (Websuche, nicht an den Originalarbeiten geprüft)

- Die maximalen endlichen Untergruppen von GL_n(Q) sind für n ≤ 31 bestimmt (unter Benutzung der Klassifikation der endlichen einfachen Gruppen): Brown–Bülow–Neubüser–Wondratschek–Zassenhaus (1977), Plesken (1991),
  Nebe–Plesken (1995), Nebe (1995, 1996). So wiedergegeben in Kirschmers Arbeit zu endlichen symplektischen Matrixgruppen (https://arxiv.org/pdf/0909.3989).
- Z-Klassen: Die GAP-Bibliothek „imf“ (Plesken, Souvignier, Nebe) enthält Q-Klassenvertreter aller irreduziblen maximalen endlichen ganzzahligen Matrixgruppen bis Dimension 31, aber Z-Klassenvertreter nur für Dimension ≤ 11 sowie 13, 17, 19, 23
  (https://www.math.rwth-aachen.de/homes/GAP/WWW2/Datalib/imf.html).
- Frühere Arbeit zu GL(n,Z): Plesken–Pohst (u. a. eine vollständige Beschreibung für n < 9, Math. Comp. 34 (1980), https://www.ams.org/mcom/1980-34-149/S0025-5718-1980-0551305-0/S0025-5718-1980-0551305-0.pdf).
- Reduzible Fälle werden auf irreduzible zurückgeführt (laut Kirschmer für symplektische Gruppen; allgemein ist die Reduktion nicht trivial, ich habe sie nicht geprüft).

Kurz: über Q ist die Klassifikation bis Dimension 31 abgeschlossen, über Z nur für kleine bzw. ausgewählte Dimensionen (≤ 11, 13, 17, 19, 23, sofern die Angabe der Bibliothek stimmt).

## Was offen bleibt

- Die Aussagen stammen aus Suchergebnissen, nicht aus den Originalarbeiten; die genaue Abgrenzung (irreduzibel versus alle) und die Dimensionen 12, 14–16 usw. für Z-Klassen habe ich nicht nachgeprüft.
- Die vollständige Tabelle der Gruppen je Dimension habe ich nicht gefunden.
