# Beweis der SYT-Identität (MathOverflow 458679)

## Behauptung

Sei λ ⊢ n, N = n+1, und AC(λ) die Menge der addierbaren Zellen von λ. Für jedes r ∈ {0,…,n} gilt

  Σ_{a ∈ AC(λ)} #{ T ∈ SYT(λ ∪ a) : maj(T) ≡ r (mod N) } = f^λ := #SYT(λ).

Dabei ist maj(T) = Σ i über alle Abstiege i ∈ {1,…,N−1} (i ist Abstieg von T, wenn i+1 in T in einer streng tieferen Zeile steht als i).

## Beweis

Setze F_μ(q) := Σ_{T ∈ SYT(μ)} q^{maj(T)}.

**Schritt 1 (Stanley, EC2, Kor. 7.21.5).** Für jede Partition μ ⊢ m gilt in Q[[q]]

  s_μ(1, q, q², …) = F_μ(q) / ((1−q)(1−q²)⋯(1−q^m)).

**Schritt 2 (Pieri-Regel).** In Λ gilt s_λ · s_1 = Σ_{a ∈ AC(λ)} s_{λ∪a}. Die Hauptspezialisierung x_i ↦ q^{i−1} ist ein Ringhomomorphismus Λ → Q[[q]], und s_1(1,q,q²,…) = 1/(1−q). Also

  Σ_a s_{λ∪a}(1,q,…) = s_λ(1,q,…) / (1−q).

**Schritt 3.** Setzt man Schritt 1 links (mit m = N) und rechts (mit m = n) ein:

  Σ_a F_{λ∪a}(q) / (q;q)_N = F_λ(q) / ((q;q)_n (1−q)),

also, weil (q;q)_N / (q;q)_n = 1 − q^N,

  **Σ_a F_{λ∪a}(q) = [N]_q · F_λ(q)**, mit [N]_q = 1 + q + … + q^{N−1}.

**Schritt 4 (Einheitswurzeln).** Sei c_s := Σ_a #{T ∈ SYT(λ∪a) : maj(T) ≡ s (mod N)} und ζ eine N-te Einheitswurzel.
Dann ist Σ_s c_s ζ^s = Σ_a F_{λ∪a}(ζ) = [N]_ζ · F_λ(ζ). Für ζ ≠ 1 ist [N]_ζ = (ζ^N − 1)/(ζ − 1) = 0, also Σ_s c_s ζ^s = 0.
Für ζ = 1 ist Σ_s c_s = N · F_λ(1) = N · f^λ.

**Schritt 5 (inverse Fouriertransformation auf Z/N).** Für jedes r:

  c_r = (1/N) Σ_{ζ^N = 1} ζ^{−r} Σ_s c_s ζ^s = (1/N) · (N · f^λ) = f^λ,

denn alle Summanden mit ζ ≠ 1 verschwinden. ∎

## Prüfung

- Die Polynomidentität aus Schritt 3 wurde exakt (ohne Rundung) für alle 194 Partitionen mit n ≤ 11 nachgerechnet: `reports/syt_polynomial_check.py`.
- Die Aussage selbst wurde zusätzlich für alle 271 Partitionen mit n ≤ 12 und jeden Rest r geprüft: `reports/syt_maj_check.py`.

## Bemerkungen

- Das ist ein Papierbeweis, kein Lean-Beweis: Stanleys Satz (Schritt 1) steht nicht in Mathlib. Als Lean-Beweis wäre die Formalisierung von Schur-Funktionen und der Hauptspezialisierung nötig; das habe ich nicht versucht.
- Der Beweis zeigt mehr als gefragt: die Summe über die Zellen von λ gleicht die Summe über alle Reste r mod N gleichmäßig aus, und zwar schon als Identität [N]_q · F_λ(q) für Polynome.
- Ob der Beweis neu ist, habe ich nicht geprüft. Der Fragesteller sucht eine Literaturstelle; die Zutaten (Stanley, Pieri) sind klassisch, ich habe keine Quelle gefunden, die genau diese Folgerung nennt.
- Der zweite Teil der Frage (f_{λ,d}(r) für Zellen in Zeile d) ist nicht behandelt.
