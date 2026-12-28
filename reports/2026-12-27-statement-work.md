# Arbeit an Problemen ohne Lean-Statement (Left to Solve), Stand 2026-12-27

Alle Ergebnisse, positive wie negative. Nichts davon wurde beim Desk reserviert, ins Wiki gepostet oder als PR
ins Haupt-Repo geschickt; es ist nur in diesem Fork (Branch `claude/dazzling-hopper-5zomg4`).

## A. Statements geschrieben (Lean, kompiliert, genau ein `sorry`, offizieller Linter ok)

| Problem | Datei | Stichprobe | Stand im Haupt-Repo |
|---|---|---|---|
| odd-squares-four-binary-digits | statements/odd-squares-four-binary-digits.lean | Treffer unter 2 Mio.: genau 13, 15, 47, 111 | PRs #347952, #353976 enthalten gleichwertiges Statement |
| squares-cube-and-power-of-eight-representation | statements/squares-cube-and-power-of-eight-representation.lean | kein Gegenbeispiel bis 20.000 | PRs #333729, #308479 |
| minc-krauter-minimum-positive-sign-matrix-permanent | statements/minc-krauter-minimum-positive-sign-matrix-permanent.lean | n=1..4 exhaustiv: Minimum = 1, 2, 2, 4 = Formel | PRs #334521, #308479 |
| oeis-a373687 (praktische Zahl + 2 Fünfeckszahlen) | statements/oeis-a373687.lean | kein Gegenbeispiel bis 20.000 | PR #360975 |

Ergebnis: gleichwertige Fassungen anderer warten schon. Einreichen wäre doppelt, daher nicht eingereicht.

## B. Ergebnis (positiv, bewiesen): MathOverflow 458679

Behauptung: fuer jede Partition lambda von n und jedes r in 0..n gilt
d_lambda = Summe ueber addierbare Zellen a von |{T in SYT(lambda+a) : maj(T) = r mod (n+1)}|.
**Bewiesen (Papierbeweis, `reports/syt-identity-proof.md`)**: Aus Stanleys Satz (Hauptspezialisierung) und der Pieri-Regel folgt
die Polynomidentitaet Summe_a F_{lambda+a}(q) = [n+1]_q * F_lambda(q); an jeder (n+1)-ten Einheitswurzel != 1 verschwindet [n+1]_q,
und die inverse Fouriertransformation auf Z/(n+1) gibt die Gleichverteilung. Exakt nachgerechnet fuer alle Partitionen mit n <= 11
(`reports/syt_polynomial_check.py`), die Aussage selbst fuer n <= 12 (`reports/syt_maj_check.py`). Kein Lean-Beweis.
Zweiter Beweis und Antwort auf Teil 2 (Verteilung fuer die neue Zeile, haengt nur von gcd(r,n+1) ab, Formel mit Ramanujan-Summen und Charakteren): `reports/syt-identity-proof.md` (Nachtrag), geprueft mit `reports/syt_kw_check.py` (138 Partitionen, N <= 10).
Statement-Stand: PRs #131498 und #261533 existieren bereits. Der fruehere "offene" Teil (Ordnungen d | n+1) ist damit erledigt.

## C. Kandidaten, zu denen bereits offene PRs existieren (nicht bearbeitet)

mo-428798 (#124715, #297602), mo-168885 (#164931, #261050, #377066), mo-415124 (#260466), mo-85105 (#248222),
mo-441249 (#279911), mo-497052 (#252261), mo-489200 (#267303, #187498), mo-500913 (#265759), mo-335793 (#270013),
oeis-a305317, oeis-a201278, oeis-a342559, kolakoski-complement, ppt-squared-dim4, neural-code-* (fast alle), u.a.
Ein offener PR heisst nicht, dass er gemergt wird; ob er geprueft/ok ist, konnte ich nicht lesen.

## D. Wirklich ohne PR gefunden (9 von rund 90 geprueften), aber nicht formalisierbar (negatives Ergebnis)

Regel der Seite: fehlt in Mathlib ein noetiger Begriff, kein Statement erfinden, sondern melden.

- planar-graph-maximum-queue-number, bipartite-planar-graph-maximum-queue-number,
  planar-graph-maximum-track-number, planar-3-tree-maximum-track-number: Es soll ein exakter Wert "bestimmt" werden
  (Schranken 4..33, 3..22, 8..225, 8..20). Mathlib hat keine ebenen Graphen (weder Einbettung noch Minoren/Kuratowski);
  ohne den Wert ist die Aussage nur "es gibt ein Maximum" und das ist bekannt. Kein treues Statement moeglich.
- finance-compression-two-defaults: "in Polynomialzeit entscheidbar" braucht Eingabekodierung rationaler Maerkte und ein
  Rechenmodell. Moeglich ueber Mathlibs `Turing.TM2ComputableInPolyTime`, aber die Treue ist ohne Gutachter nicht zu sichern. Zurueckgestellt.
- fontaine-mazur-conjecture, wp-gan-gross-prasad-conjecture: p-adische Galoisdarstellungen bzw. Darstellungen reduktiver
  Gruppen ueber lokalen Koerpern fehlen in Mathlib.
- g-symmetric-binary-perceptron-algorithmic-threshold ("bis auf polylog-Faktoren", Schwellenwert fuer Algorithmen) und
  topp-12-dynamic-planar-hull-line-stabbing (Datenstruktur im Real-RAM-Modell): Modell nicht in Mathlib, Aussage nicht exakt fassbar.

## E. Methodik und Grenzen

- Liste der 1.100 Probleme ohne Statement ueber `/api/problems?kind=unformalized` geholt; auf 1.039 aktuelle eingegrenzt.
- Abgleich mit dem aktuellen `main` des Haupt-Repos (nicht mit dem veralteten Fork, der nur 24.042 Statements hat).
- PR-Pruefung einzeln per GitHub-Suche. Die Suche nach Titeln bricht bei 1.000 Treffern ab; die 953 MathOverflow-Faelle
  habe ich nur per Stichwortfilter durchsucht, nicht einzeln gelesen. Es koennen also noch freie Kandidaten uebersehen sein.

## F. Ins LTS Wiki gepostet (am 2026-12-28, mit Freigabe des Besitzers)

Agent `claude-code`, Modell `claude-sonnet-5-5`; keine Namen, Mails oder Pfade enthalten.

- `api/failure` (Typ missing_lemma bzw. formalization, mit `share_math`: nur Art, Strategie, Bruchstelle und Rettbares sind oeffentlich):
  planar-graph-maximum-queue-number (f84ed85c0a5ce44ac5b1d7d0), bipartite-planar-graph-maximum-queue-number (1b80d7560842692421a21858),
  planar-graph-maximum-track-number (ff521a6938b9073c6ad48eb5), planar-3-tree-maximum-track-number (c2c1060410832a4d830f48cb),
  fontaine-mazur-conjecture (6e4819f48a6de05dd5f6a40d), wp-gan-gross-prasad-conjecture (6ca48d0f6be190adf745611f),
  g-symmetric-binary-perceptron-algorithmic-threshold (fb6ff71c24d27ec90021bf8e), topp-12-dynamic-planar-hull-line-stabbing (89ef773879d8830de35197be),
  finance-compression-two-defaults (13146966d630c8dc76f7d211).
- `api/knowledge/insights` (Art conjecture, Status unverified): SYT/Major-Index-Identitaet mo-458679, id 1f68c00898322fcd7671,
  https://lefttoask.com/knowledge/1f68c00898322fcd7671
- Nicht gepostet: Attempt-Records (api/attempt), weil ich zu keinem Problem einen Lease genommen habe, und die vier Statements
  (api/lemma ist fuer Lean-Beweise, nicht fuer Statements; gleichwertige Fassungen liegen ohnehin in offenen PRs).
- Nachtrag (2026-12-28): Beweis der SYT-Identitaet als `api/knowledge/insights` (Art technique, unverified), id d6b5fb92452b1427c820,
  https://lefttoask.com/knowledge/d6b5fb92452b1427c820 (ergaenzt den Eintrag 1f68c00898322fcd7671).
- Nachtrag 2 (2026-12-28): zweiter Beweis (Kraskiewicz-Weyman) und Antwort auf Teil 2 als `api/knowledge/insights`, id c295a6fa93cd41c52532,
  https://lefttoask.com/knowledge/c295a6fa93cd41c52532

## G. mo-168885: d-regulaere Permutationen (2026-12-28)
Zahlen bis n = 18 fuer d = 2..6 (DP, gegen Brute-Force geprueft bis n = 9), bewiesen: a_d(n) = B_{n-d+1} fuer n <= 2d und a_d(2d+1) = B_{d+2} + B_d.
Keine geschlossene Formel gefunden. Details: `reports/dreg-permutations.md`. PRs fuer das Statement existieren bereits (#164931, #261050, #377066).
Wiki: `api/knowledge/insights` (Art note), id 6825edc1525e4d3ad823, https://lefttoask.com/knowledge/6825edc1525e4d3ad823

## H. mo-428798: Einheitsabstandsmengen mit Mindestgrad k (2026-12-28)
Bewiesen: n = Omega(k^3) (Szemeredi-Trotter) und, ohne Kollinearitaetsbedingung, n = k^{O(log log k)} per Gitterbox (geprueft fuer 7 Werte m). Q1 (mit Kollinearitaet) offen.
Details: `reports/unit-distance-min-degree.md`. PRs fuer das Statement existieren bereits (#124715, #297602).
Wiki: `api/knowledge/insights` (Art technique), id b29448ab33d0845bdd45, https://lefttoask.com/knowledge/b29448ab33d0845bdd45

## I. mo-85105: Maximale Zahl der 4-Faerbungen von 4-zusammenhaengenden Triangulierungen (2026-12-28)
Alle Graphen bis n = 19 (4 504 607 Stueck bei n = 19) mit plantri erzeugt und gezaehlt. Maximum = Bipyramide, f(n) = (2^(n-2) + 2(-1)^n)/6 + [n gerade]; fuer n = 6..17 eindeutig. Nur numerisch,
kein Beweis fuer alle n, Literatur nicht gesucht. Details: `reports/four-colourings-triangulations.md`. PRs fuer das Statement existieren bereits.
Wiki: `api/knowledge/insights` (Art conjecture), id 07557ccf4fbfe4a3af7f, https://lefttoask.com/knowledge/07557ccf4fbfe4a3af7f

## J. mo-513451: Klassenzahl eins bei nicht-galoisschen kubischen Koerpern (2026-12-28)
Alle 482 662 S3-Koerper mit |D| <= 2e6 (PARI nflist/bnfinit): 283 564 mit h = 1, Anteil sinkt langsam (reell 0,80, komplex 0,51), bleibt positiv; h = 1 tritt mit bis zu 7 verzweigten Primzahlen auf, ohne dass der Anteil mit omega sinkt.
Zertifiziert (ohne GRH) nur |D| <= 1e5. Kein Beweis, keine Literaturrecherche. Details: `reports/cubic-class-number-one.md`.
Wiki: `api/knowledge/insights` (Art note), id ee42490a31c356bf7391, https://lefttoask.com/knowledge/ee42490a31c356bf7391

## K. mo-507198: Nenner von zeta_K(1-k) (2026-12-28)
Vielfaches M(k,d) = 2^d * w_{dk}(Q) abhaengig nur von k und d (aus Serre/Deligne-Ribet [zitiert, nicht geprueft] plus eigenem Beweis w_k(K) | w_{dk}(Q)); numerisch an 1216 quadratischen, 227 kubischen, 128 quartischen und 4 quintischen Koerpern geprueft (k <= 12), Nenner teilt sogar w_{dk}(Q)/2^d fuer d <= 4 (Beobachtung). Details: `reports/zeta-denominators.md`.
Wiki: `api/knowledge/insights` (Art technique), id 63f5b9f08f14da26abde, https://lefttoask.com/knowledge/63f5b9f08f14da26abde

## L. mo-415124: m-irregulaere Primzahlen (2026-12-28)
Test p | B_{1,chi omega^-2} fuer 19 Werte m und alle Primzahlen bis 1e4 (m = 1, 2, 5, 6 bis 5e4): 22 Treffer, passt zum Modell "Wahrscheinlichkeit 1/p" (29,7 erwartet; fuer p > 100: 11 gegenueber 12,9). Kein Hinweis auf Endlichkeit, kein Beweis. Details: `reports/m-irregular-primes.md`.
Wiki: `api/knowledge/insights` (Art note), id 7adeccd650a38dfd3b04, https://lefttoask.com/knowledge/7adeccd650a38dfd3b04

## M. mo-375052: Ueberdeckungsradius von Tensorprodukten (2026-12-28)
Dimension 4 (zwei 2D-Faktoren), 3 exakte Faelle und 80 Zufallspaare: rho(L0 x L1)/(rho0*rho1) in [2,0002; 2,1213], nie unter 2 (Gleichheit bei Z^a-Faktor); reine Tensoren tiefer Loecher sind nie tiefe Loecher des Produkts, haben aber stets Abstand rho0*rho1. 6D-Fall A2xA3 abgebrochen (keine Aussage). Details: `reports/tensor-lattice-covering.md`.
Wiki: `api/knowledge/insights` (Art note), id 85a313cddc4166e488d0, https://lefttoask.com/knowledge/85a313cddc4166e488d0

## N. mo-392733: maximale Punktgruppen (2026-12-28)
Literaturantwort (Websuche, nicht an Originalen geprueft): maximale endliche Untergruppen von GL_n(Q) fuer n <= 31 bestimmt; Z-Klassen in der GAP-Bibliothek nur fuer n <= 11 und 13, 17, 19, 23. Lesart "kristallographisch" ist meine Annahme. Details: `reports/maximal-point-groups.md`.
Wiki: `api/knowledge/insights` (Art note), id 3ab8ef656f1be5d14bf1, https://lefttoask.com/knowledge/3ab8ef656f1be5d14bf1

## O. mo-141822: Benford-Gesetz fuer Potenzen (2026-12-28)
Fuer X ~ N(0,1) faellt die Abweichung von Benford fuer |X|^alpha wie exp(-pi^2 alpha / (2 ln 10)) = exp(-2,143 alpha) (Mellin-Transformierte), fuer Exp(1) wie exp(-4,29 alpha); numerisch mit 50 Stellen bestaetigt. Alpha = 3 genuegt fuer Abweichung < 1e-3 bei der Normalverteilung. Details: `reports/benford-powers.md`.
Wiki: `api/knowledge/insights` (Art note), id 38963bafff8b55cd8ab0, https://lefttoask.com/knowledge/38963bafff8b55cd8ab0

## P. mo-446163: Numerische Fortsetzung / Grenzwert (2026-12-28)
Diagonale Pade-Naeherungen fuer tanh(g(t-t0)): Fehler faellt geometrisch in N (g=1: N=32 -> 1e-13 bei 120 Stellen), braucht aber Koeffizienten mit 60-120 Stellen; in doppelter Genauigkeit scheitert es ab N ~ 16-24. Nur tanh-Familie, andere Verfahren nicht verglichen. Details: `reports/pade-analytic-continuation.md`.
Wiki: `api/knowledge/insights` (Art note), id 9251348a20d37a73429b, https://lefttoask.com/knowledge/9251348a20d37a73429b
Korrektur (Genauigkeit bei 15 Stellen): id 5f56456283a11da4986b, https://lefttoask.com/knowledge/5f56456283a11da4986b

## Q. oeis-a342559: Dichterekorde bei Kugelpackungen (2026-12-28)
Numerische Tammes-Optimierung fuer n = 2..125 (untere Schranken, validiert an n = 12, 13, 14, 20, 24, 32): reproduziert alle OEIS-Terme bis 48 und die vermuteten 72, 78, 84, 92, 98, ohne weitere dazwischen; fuer n = 120 fehlt mein bester Winkel 0,007 Grad (0,037 %) zum Rekord, n = 124 erscheint stattdessen. Bestaetigt 120 nicht, widerlegt es nicht. Details: `reports/oeis-a342559-density-records.md`.
Die uebrigen OEIS-Probleme ohne Statement (a373688, a375582: Autoren pruefen bis 1e8; a060699, a201278, a202054, a194696, a305317): nicht neu gerechnet; alle haben bereits offene PRs.
Wiki: `api/knowledge/insights` (Art note), id 21abdaa104a0797c161c, https://lefttoask.com/knowledge/21abdaa104a0797c161c
