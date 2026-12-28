# Klassenzahl eins bei nicht-galoisschen kubischen Körpern (MathOverflow 513451)

Fragen: (1) Gibt es endlich oder unendlich viele nicht-galoissche kubische Körper mit Klassenzahl 1? (2) Gibt es eine obere Schranke für die Zahl der
verzweigten Primzahlen eines solchen Körpers?

## Methode

PARI/GP 2.15.4 (über `cypari`): `nflist("S3",[a,b],-1)` listet alle kubischen Körper mit S_3 als Galoisgruppe der Normalhülle (also genau die nicht-galoisschen) mit |D| ∈ [a,b];
`bnfinit` liefert die Klassenzahl h, ω(D) ist die Zahl der Primteiler der Körperdiskriminante D (= Zahl der verzweigten Primzahlen).
Alle 482 662 Körper mit |D| ≤ 2·10⁶ (112 218 total reelle, 370 444 komplexe). Skripte: `reports/cubic_h1_compute.py`, `reports/cubic_h1_analyze.py`, Ausgabe `reports/cubic_h1_output.txt`.

**Vertrauen in die Klassenzahlen:** `bnfinit` setzt GRH voraus. Für alle 21 794 Körper mit |D| ≤ 10⁵ habe ich die Ergebnisse mit `bnfcertify` unbedingt zertifiziert
(`reports/cubic_h1_certify.py`, 0 Fehlschläge, 40 s). Für 10⁵ < |D| ≤ 2·10⁶ gelten die Werte unter GRH.
Plausibilitätsprüfung: kleinste S_3-Diskriminanten sind wie erwartet −23 (komplex) und 148 (reell).

## Ergebnisse

**Anteil mit h = 1 (GRH außer |D| ≤ 10⁵):**

| |D| | reell: Körper | h=1 | Anteil | komplex: Körper | h=1 | Anteil |
|---|---|---|---|---|---|---|
| ≤ 10³ | 22 | 22 | 1,000 | 127 | 114 | 0,898 |
| 10³–10⁴ | 344 | 324 | 0,942 | 1 393 | 970 | 0,696 |
| 10⁴–10⁵ | 4 387 | 3 818 | 0,870 | 15 521 | 9 185 | 0,592 |
| 10⁵–5·10⁵ | 21 577 | 18 003 | 0,834 | 72 633 | 39 082 | 0,538 |
| 5·10⁵–10⁶ | 28 111 | 22 800 | 0,811 | 92 743 | 48 100 | 0,519 |
| 10⁶–2·10⁶ | 57 777 | 46 152 | 0,799 | 188 027 | 94 994 | 0,505 |

Der Anteil sinkt langsam, bleibt aber deutlich positiv: zum Vergleich der naive Wert ∏_{k≥r+1} 1/ζ(k) im Stil von Cohen–Lenstra/Cohen–Martinet (r = Einheitenrang) ist 0,436 (komplex)
bzw. 0,717 (reell). Ob und wohin die Anteile konvergieren, kann ich aus den Daten nicht ablesen (bekannte Verzerrung bei kleinen Diskriminanten, Primzahlen 2 und 3 sind bei S_3 gesondert zu behandeln;
das habe ich nicht berücksichtigt).

**Verzweigte Primzahlen:**

| ω(D) | reell: Körper | h=1 | komplex: Körper | h=1 |
|---|---|---|---|---|
| 1 | 10 511 | 8 622 | 33 903 | 18 386 |
| 2 | 34 342 | 27 975 | 112 752 | 59 510 |
| 3 | 41 619 | 33 492 | 137 240 | 69 888 |
| 4 | 21 394 | 17 279 | 71 280 | 36 337 |
| 5 | 4 134 | 3 549 | 14 440 | 7 813 |
| 6 | 216 | 200 | 826 | 508 |
| 7 | 2 | 2 | 3 | 3 |

Das Maximum ω = 7 kommt bis 2·10⁶ vor, in beiden Signaturen mit h = 1 (kleinstes |D|: reell 1 763 580, komplex 1 741 740). Der Anteil der Körper mit h = 1 sinkt nicht mit wachsendem ω
(reell ω=6: 0,926; komplex ω=6: 0,615).

## Einordnung

- **(1)** Bis 2·10⁶ gibt es 283564 Körper mit h = 1 (91119 reelle, 192445 komplexe), und der Anteil bleibt positiv. Das stützt die Erwartung, dass es unendlich viele gibt.
  Einen Beweis habe ich nicht, und ich weiß nicht, ob die Unendlichkeit bekannt ist; ich habe die Literatur nicht durchsucht.
- **(2)** Es ist keine Schranke sichtbar: Mit wachsender Diskriminante tauchen immer mehr verzweigte Primzahlen bei h = 1 auf, und deren Anteil sinkt nicht. Die Daten sind bei ω ≥ 7 dünn (2 bzw. 3 Körper).
  Das ist Evidenz gegen eine Schranke, kein Beweis. Ein Grund für eine Schranke ist mir nicht bekannt (Geschlechtertheorie greift bei kubischen Körpern nicht wie bei quadratischen).

## Was offen bleibt

- Kein Beweis zu (1) oder (2). Keine Literaturrecherche.
- Zertifizierung nur für |D| ≤ 10⁵; darüber GRH.
- Zyklische kubische Körper (galoissch) sind ausgeschlossen; sie waren nicht gefragt.
