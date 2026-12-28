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

---

# Nachtrag: zweiter Beweis von Teil 1 und Antwort auf Teil 2

## Hintergrund: Kraśkiewicz–Weyman

Für μ ⊢ N und ω = e^{2πi/N} sei χ^r der Charakter der zyklischen Gruppe C_N = ⟨c⟩ (c ein N-Zykel) mit χ^r(c) = ω^r.
Satz (Kraśkiewicz–Weyman, "Algebra of coinvariants and the action of a Coxeter element", Bayreuth. Math. Schr. 63 (2001), Vorabdruck 1987;
Referenz aus dem Gedächtnis, Wortlaut nicht erneut geprüft):

  #{T ∈ SYT(μ) : maj(T) ≡ r (mod N)} = Vielfachheit von S^μ in Ind_{C_N}^{S_N} χ^r.

Das ist die Literaturstelle, die der Fragesteller sucht.

## Zweiter Beweis von Teil 1

Sei N = n+1. Nach Frobenius-Reziprozität und der Verzweigungsregel Ind_{S_n}^{S_N} S^λ = ⊕_a S^{λ∪a} ist

  Σ_a mult(S^{λ∪a}, Ind_{C_N}^{S_N} χ^r) = mult(S^λ, Res_{S_n} Ind_{C_N}^{S_N} χ^r).

C_N operiert frei und transitiv auf {1..N}, also ist S_n · C_N = S_N und S_n ∩ C_N = 1. Nach Mackey ist dann
Res_{S_n} Ind_{C_N}^{S_N} χ^r die reguläre Darstellung von S_n, und S^λ kommt darin f^λ-mal vor. Das ist Teil 1, für jedes r. ∎

## Teil 2: Verteilung für die neue Zeile

Mit AC_d(λ) = addierbare Zellen in Zeilen ≤ d ist f_{λ,ℓ(λ)+1}(r) = f^λ (Teil 1), und für d = ℓ(λ) bleibt nur die Zelle (ℓ+1,1) zu verstehen:

  f_{λ,ℓ}(r) = f^λ − g_μ(r), μ := λ ∪ (ℓ+1,1), g_μ(r) := #{T ∈ SYT(μ) : maj(T) ≡ r (mod N)}.

**Formel.** Für jedes μ ⊢ N und jedes r gilt

  g_μ(r) = (1/N) · Σ_{e | N} c_e(r) · χ^μ(e^{N/e}),

wobei c_e(r) = Σ_{d | gcd(e,r)} μ_Möbius(e/d) · d die Ramanujan-Summe ist und χ^μ(e^{N/e}) der Charakter von S^μ an der Klasse mit N/e Zyklen der Länge e
(per Murnaghan–Nakayama: Entfernen von e-Randhaken; nur nichtverschwindend, wenn μ leeren e-Kern hat).
Beweis: Kraśkiewicz–Weyman plus Frobenius-Reziprozität, d. h. g_μ(r) = (1/N) Σ_k ω^{−rk} χ^μ(c^k), und c^k hat Zyklentyp e^{N/e} mit e = N/gcd(N,k);
die Summe der ω^{−rk} über alle k dieser Ordnung e ist c_e(r).
Numerisch bestätigt (`reports/syt_kw_check.py`): alle 138 Partitionen mit N ≤ 10, alle r, ohne Ausnahme.

**Folgerungen.**
- g_μ(r), also auch f_{λ,ℓ}(r), hängt nur von gcd(r, N) ab (denn c_e(r) hängt nur von gcd(r,e) ab). Beispiel λ = (4,2,1), n = 7, N = 8:
  g = [11,12,10,12,11,12,10,12], also f_{λ,ℓ}(r) = 35 − g(r).
- Ist r teilerfremd zu N, so ist c_e(r) = μ_Möbius(e) und g_μ(r) = (1/N) Σ_{e|N} μ_Möbius(e) χ^μ(e^{N/e}), unabhängig von r ∈ (Z/N)^*.
- Fast gleichverteilt ist die Verteilung nicht immer: max−min ist 0, 1 oder (z. B. bei (4,2,1) in N=8) 2 unter den Formen mit n ≤ 7, die ich angeschaut habe.
  Eine allgemeine Schranke habe ich nicht bewiesen.

Das ist die vollständige Antwort in dem Sinne, dass sie das Problem auf Charakterwerte an Klassen e^{N/e} zurückführt; eine geschlossene Formel ohne Charaktere
für die Form λ ∪ (ℓ+1,1) habe ich nicht.
