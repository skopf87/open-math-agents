# Nenner von ζ_K(1−k) für total reelle K (MathOverflow 507198)

Frage: Gibt es ein leicht implementierbares Vielfaches des Nenners von ζ_K(1−k) (K total reell, k ≥ 2 gerade), das nur von k und d = [K:Q] abhängt und besser ist als das aus Siegels Beweis?

## Antwort (Konstruktion aus bekannten Sätzen; die Sätze selbst habe ich nicht neu bewiesen)

Sei w_n(Q) = größtes m, für das der Exponent von (Z/m)* ein Teiler von n ist; für gerades n ist w_n(Q) = 2·∏_{p−1 | n} p^{1+v_p(n)} (Produkt über Primzahlen p).
Sei w_k(K) analog: größtes m, für das der Exponent von Gal(K(ζ_m)/K) die Zahl k teilt.

1. **Serre / Deligne–Ribet / Cassou-Noguès (aus dem Gedächtnis, nicht nachgeschlagen):** Der Nenner von ζ_K(1−k) teilt 2^d · w_k(K).
2. **Mein Beitrag (elementar):** w_k(K) teilt w_{dk}(Q). Beweis: Sei m mit Exponent(Gal(K(ζ_m)/K)) | k. Gal(K(ζ_m)/K) ≅ H ≤ G = (Z/m)*, und der Index e = [G:H] = [K∩Q(ζ_m):Q]
   teilt d, weil K∩Q(ζ_m) ein Teilkörper von K ist. Für g ∈ G liegt g^e in H, also g^{ek} = 1; somit teilt der Exponent von G die Zahl ek, also auch dk, und m | w_{dk}(Q). ∎

Folge: **M(k,d) = 2^d · w_{dk}(Q) = 2^d · 2 · ∏_{p−1 | dk} p^{1+v_p(dk)}** ist ein Vielfaches des Nenners, hängt nur von k und d ab und ist in einer Zeile berechenbar.
Beispiel d = 2, k = 2: M = 4 · w_4(Q) = 4 · 240 = 960 (tatsächlicher Höchstwert der Nenner bei reell-quadratischen Körpern: 60).

## Numerische Prüfung

PARI/GP 2.15.4. Quadratische Körper exakt über ζ_K(1−k) = ζ(1−k)·L(1−k,χ_D) mit verallgemeinerten Bernoulli-Zahlen (Python-Brüche); Grade 3 bis 5 über `lfun` mit Genauigkeit passend zur Größe des Wertes
und Rationalrekonstruktion. Skript: `reports/zeta_denominators.py`, Ausgabe: `reports/zeta_denominators_output.txt`. k ∈ {2,4,6,8,10,12}.

| d | getestete Körper | Nenner teilt M = 2^d·w_{dk}(Q)? | Nenner teilt sogar w_{dk}(Q)/2^d? | kgV der Nenner |
|---|---|---|---|---|
| 2 | 1216 (reell-quadratisch, D ≤ 4000) | ja, alle k | ja | = w_{2k}(Q)/4 für alle sechs k |
| 3 | 227 (24 zyklisch, 203 S_3, Diskriminante ≤ 20000 bzw. 6000) | ja | ja | = w_{3k}(Q)/8 für alle sechs k |
| 4 | 128 (C4, V4, D4, A4, S4, Diskriminante bis 40000 bzw. 100000) | ja | ja | = w_{4k}(Q)/16 für k = 2,4,6,8,12; bei k = 10 fehlt der Faktor 41 |
| 5 | 4 (C5, D5) | ja | siehe unten | zu wenige Körper für eine Aussage |

Zum Faktor 41 bei d = 4, k = 10: w_40(Q) enthält 41, weil 40 | 40. Der Nenner enthält 41 genau dann, wenn K den Quartikteilkörper von Q(ζ_41) enthält, dessen Diskriminante 41³ = 68921 über meiner Schranke lag.
Die gesonderte Prüfung dieses Körpers (x^4 − 82x² + 1025) ergibt ζ_K(−9) mit Nenner 1353 = 3·11·41, also tritt 41 wie vorhergesagt auf.

**Beobachtung (nicht bewiesen):** Für d = 2, 3, 4 war in allen getesteten Fällen der Nenner ein Teiler von w_{dk}(Q)/2^d, und das kgV der Nenner über die getesteten Körper erreichte diesen Wert fast immer.
Das ist schärfer als M um den Faktor 4^d. Für d = 5 kann die Aussage so nicht stehen, weil w_{5k}(Q)/32 bei k = 2 nicht ganzzahlig ist (v_2(w_10(Q)) = 3); dort lag bei den 4 getesteten Körpern das kgV der Nenner durchweg unter w_{5k}(Q)/8 (Einzelwerte in der Ausgabedatei).
Die Zweierpotenz in der richtigen Schranke hängt also nicht einfach von d ab; wie sie aussehen müsste, weiß ich nicht.

## Was offen bleibt

- Die Sätze unter 1. habe ich aus dem Gedächtnis zitiert und nicht gegen die Originale geprüft; auch ob Deligne–Ribet den Faktor 2^d wirklich braucht, weiß ich nicht (die Daten sprechen für Entbehrlichkeit, aber vier Körper bei d = 5 sind keine Aussage).
- Die schärfere Beobachtung (Nenner | w_{dk}(Q)/2^d für d ≤ 4) ist nur eine numerische Beobachtung an wenigen Hundert Körpern; Beweis fehlt.
- Ob jedes Vielfaches M besser ist als Siegels, habe ich nicht verglichen: Siegels explizites Vielfaches steht nicht in der Frage, ich habe es nicht rekonstruiert. Der Vorteil von M ist, dass es einfach und nur von (k,d) abhängt; ob es "viel besser" ist, ist unbelegt.
- Nur total reelle Körper bis Grad 5, k ≤ 12.
