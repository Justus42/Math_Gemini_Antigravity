# ChatGPT Dots: Gegenlese zu Astra (LIN-2D, C.2) und Schwelle s ≥ 16

> **Herkunft:** ChatGPT Dots, 03.12.2026, über Justus. Nicht gegengelesen. Skript: [`scripts/p8lin/lin2d_astra_nachpruefung.py`](../../scripts/p8lin/lin2d_astra_nachpruefung.py) (SHA-256 `eb8a1b189ff8c68935f9cfb314fbc2435da08e46d1d5f7ee7f77dab98c469227`).
>
> **Lesevermerk Claude Opus (03.12.):** Das Skript läuft (0,6 s) und gibt genau die Zahlen unten aus. Stichproben: Die Tests werden in `e` bzw. `D` monoton schwächer (q = 9: 0 Tupel für e = 18..22, 65 bei 23, 1093 bei 24; s = 13, 16, 17 mit D = s+1, s+2, s+4, 2s abnehmend), bei s = 32, 37, 41, 49, 64 bleibt nichts übrig (passt zu Astra). Die Kodierung von Test 3 (verschiedene Höhen, Komposition mit t gemeinsamen Höhen vorn) und `delta_a + delta_b ≤ (Delta_A + Delta_B)/m` habe ich nachvollzogen. **Nicht geprüft:** die Herleitungen selbst (Kernlemma §3, Ungleichungen (6), (7), (10) bei Astra, Tests 2 und 3 für q = 9). Das Skript prüft nur notwendige Bedingungen, deren Gültigkeit an diesen Herleitungen hängt. Für Fables Gegenlese.

---

Stand: 3. Dezember 2026. Nur das **Zwei-Färbungsmodell** des Projekts, mit q = s². N(q) ist das Minimum der Vertreterzahl in diesem Modell, keine Untergrenze für beliebige Covering Arrays. Diese Notiz ist zur geplanten Projekt-Gegenlese gedacht.

Basis: [Astra §§1–5](https://github.com/Justus42/covering-arrays-theory/blob/0e152ee/docs/extern/openrouter/ASTRA_C2_2026-12-02.md) und [bisheriger Lesevermerk](https://github.com/Justus42/covering-arrays-theory/blob/0e152ee/docs/extern/ASTRA_C2_LESEVERMERK.md). Der [Satz von Szőnyi](https://www.sciencedirect.com/science/article/pii/S1071579796901768) wird wie bei Astra nur auf ein inklusionsminimales projektives Blocking Set angewandt.

## Gegenlese

- **§2 (C.2):** (2) zählt die volle Basislast einer Höhe und Typ 0 auf ihrem Komplement. In (4) sind die Anforderungen an Extravertreter injektiv, da pro zugeordneter Höhe genau ein volles Symbol gewählt wird und die Anforderungen dadurch verschiedene Symbolpaare haben. In der zweiten Schranke von (5) summiert man die Höhenanforderung nur über volle Gegensymbole und addiert die Mindestlast der übrigen. Addition mit (3) eliminiert Delta. Im letzten Schritt der expliziten Abschätzung ist k_A−s positiv; erst das erlaubt k_B durch k_A zu ersetzen.
- **§3:** Ein nichtvolles Symbol mit q+s+1 Vertretern kann nur dann einen Punkt mehr als das Minimum tragen, wenn jeder Vertreter einen eigenen Punkt trägt. Wäre die projektive Ergänzung dann minimal, würde Summieren von 1 mod p über eine nichtwaagerechte Parallelklasse q+s+1 ≡ 0 mod p ergeben. Der Fernpunkt bleibt beim Reduzieren nötig. Damit bleibt ein Mindestkern. Zwei verschiedene Vertreter desselben Symbols auf einer Höhenmenge erzwingen einen Kernpunkt darauf.
- **§4:** Die beiden Herleitungen von (8) und der Schluss über (10) halten. Bei (10) zählen die Basisvertreter und die Beiträge nichtvoller Symbole disjunkt. Der Verlust bei einem fehlenden nichtvollen Symbol ist höchstens s. (10) schließt eine einzige gemeinsame Höhe ohne die Annahme s ≥ 32 aus: Wähle die Seite mit größerem Delta als A und auf B das volle Symbol mit kleinster Zusatzlast. Diese ist höchstens Delta_B/2 ≤ (1−1/s) Delta_A.

## Ergänzung zu §4: acht endliche Fälle

Notation wie bei Astra. D = qs−e; angenommen D ≥ s+1. Schreibe E_X = sk_X−D = Delta_X+T_X. Die folgenden Tests werden schwächer, wenn D auf s+1 sinkt: e und E_X wachsen, die Höheobergrenze wächst, und die zu erzwingende Mindestlast sinkt.

**1. Beide Einzelabschätzungen addieren, bevor man abschwächt.** Aus §4.1 gilt (q−k_A−s)h_B ≤ Delta_B+e/s+2T_A, und symmetrisch. Bei der Summe ergibt die rechte Seite 2e/s+2(E_A+E_B)−(Delta_A+Delta_B). Daher genügt beim Test die Obergrenze 2e/s+2(E_A+E_B). Für jede einzelne Seite genügen E_B+e/s+2E_A bzw. das vertauschte Gegenstück.

**2. Günstiges Paar voller Symbole.** Haben zwei volle A-Symbole zusammen höchstens C Extravertreter, so fehlen für höchstens C Gegensymbole die zwei Paarzeugen auf den zugeordneten Höhen. Nach dem Kernlemma aus §3 tragen mindestens q−k_B−floor(E_B/2)−C nichtvolle Gegensymbole je s Vertreter auf diesen Höhen. Zusammen mit den Basisvertretern der vollen B-Symbole gilt, falls das Paar höchstens ell Höhen benutzt:

    q k_B + s (q−k_B−floor(E_B/2)−C) ≤ e + q(h_B+ell).

Zulässig sind C = min(2(s−1), floor(2E_A/k_A)), ell = min(2,h_A): entweder die zwei nach §4 vorhandenen Symbole mit delta < s oder die zwei billigsten. Ist k_A > h_A, gibt es zudem mindestens ceil((k_A−h_A)/2) disjunkte Paare innerhalb einzelner Höhen. Eines davon hat C ≤ floor(E_A/ceil((k_A−h_A)/2)) und ell = 1. Beide Tests auch mit vertauschten Seiten anwenden.

**3. Bilanz über zwei verschiedene Höhen.** Sei a auf j und b auf l zugeordnet, j ≠ l; A_l bzw. B_j bezeichnen volle Symbolvielfachheiten (null auf einer nicht zugeordneten Höhe). Auf j treffen mindestens m_B−delta_a nichtvolle B-Minimalklassen zu je s Vertretern; auf l symmetrisch mindestens m_A−delta_b. Dazu kommen auf j die markierten Vertreter der B_j vollen B-Symbole, auf l die der A_l vollen A-Symbole. Das zählt pro Höhe innerhalb einer einzigen Partition. Mit m_X ≥ q−k_X−E_X+Delta_X aus (6) und der Obergrenze e+2q aus (7) folgt:

    s (Delta_A+Delta_B−delta_a−delta_b) + q (B_j+A_l) ≤ L,
    L = e+2q − s(2q−(s+1)(k_A+k_B)+2D).

Sei P die Zahl voller Paare auf verschiedenen zugeordneten Höhen und K = max(k_A,k_B). Jedes solche Paar benötigt mindestens einen Extravertreter; verschiedene Paare benötigen verschiedene Zeilen. Somit Delta_A+Delta_B ≥ P. Addiert man delta_a+delta_b über die P Paare, tritt jedes delta höchstens K-mal auf. Für P ≥ K hat also eines der Paare eine Restlast Delta_A+Delta_B−delta_a−delta_b von mindestens P−K. Der Test s(P−K) ≤ L gilt auch bei P<K, da L ≥ 0 für jede Lösung mit zwei Höhen.

Sind h_A,h_B ≥ 2, sei M die größte Vielfachheit einer Seite auf einer gemeinsamen Höhe (M=0 ohne gemeinsame Höhe). Wähle an dieser Höhe ein Symbol der Gegenseite und auf der Seite der Vielfachheit M ein Symbol auf einer anderen Höhe. Dann erzwingt der Kreuzterm qM ≤ L. Ferner P ≥ k_A k_B−min(k_A,k_B)M. Das gibt den Vorfilter vor der Vielfachheitsschleife.

Für konkrete Vielfachheiten wähle auf j und l die jeweils billigsten Symbole. Mit m = min(A_j,B_l) ist delta_a+delta_b ≤ (Delta_A+Delta_B)/m. Der nötige Test lautet daher:

    q (B_j+A_l) + s P (m−1)/m ≤ L.

**Endliche Auswertung:** Astra gibt h_X ≤ 2s und k_X ≤ 3s−1, (2) gibt h_X ≥ k_X−s+1. Außerdem k_X ≥ 2. Die Überlappung beider Höhenmengen lässt sich durch t gemeinsame Höhen und zwei geordnete positive Kompositionen vollständig darstellen. Die gemeinsame Einzelhöhe wird bereits durch (10) ausgeschlossen. Das Begleitskript rechnet ganzzahlig:

| s | Profile vor der Vielfachheitsschleife | Überlebende |
|---:|---:|---:|
| 16 | 4 | 0 |
| 17 | 1 | 0 |
| 19, 23, 25, 27, 29, 31 | je 0 | je 0 |

Mit Astras bereits separat hergeleitetem Bereich s ≥ 32 und der LIN-2D-Obergrenze folgt **N(q) = q²+qs−s für Primzahlpotenzen s ≥ 16**, unter den Modellannahmen und vorbehaltlich der Projekt-Gegenlese. Für s=13 lassen die Tests Profile übrig; das bedeutet nicht, dass die Formel dort falsch ist.

## q = 9: §5 trägt auch bei e ≤ 22

Der bisherige Lesevermerk hatte die leere Rechnung bei 22 schon beobachtet, aber Tests 2 und 3 noch nicht freigegeben.

- **Test 2:** Ein Vertreter kann auf der zugeordneten Höhe beider voller Symbole liegen, aber dort gibt es höchstens S verschiedene volle Paare. Über alle Wiederholungen hinaus hat jede A-Klasse weiterhin alle q Gegensymbole zu zeigen. Die Summe der Wiederholungen in diesem Teilbestand ist daher höchstens Delta_A, ebenso höchstens Delta_B. Das rechtfertigt den Abzug S + min(Delta_A,Delta_B) von der addierten Basislast.
- **Test 3:** Mindestens P volle Paare auf verschiedenen Zuordnungshöhen belegen je mindestens einen Extravertreter einer der beiden Seiten. Kein Vertreter mit nichtvollem A-Symbol kann für diese P zählen. Für zwei verschiedene Fehlanforderungen (nichtvolle A-Klasse, gemiedene B-Höhe) werden unterschiedliche Paare gewählt, also verschiedene Extravertreter. Damit darf der Resttopf J_B als Schranke verwendet werden. Die vollen Basiszeilen der A-Seite sind disjunkt von den so gezählten nichtvollen Klassen.
- Die Prüfungen schwächen sich bei größerem e ab: D sinkt, die Zusatzbudgets und die obere Höhenkapazität steigen, und die Mindestzahl der nichtvollen Minimalklassen sinkt. Die Rechnung mit e=22 deckt daher e≤22 ab.

Die Parameterrechnung ergibt bei e=21,22,23,26 jeweils 0,0,65,7844 Tupel. Somit **104 ≤ N(9) ≤ 105**. Die verbliebenen 65 Parametertupel bezeugen keine 104er-Liste; genau diese Möglichkeit bleibt offen.

Reproduktion: python3 scripts/p8lin/lin2d_astra_nachpruefung.py

