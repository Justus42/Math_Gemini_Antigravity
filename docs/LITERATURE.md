# Literaturregister (`docs/LITERATURE.md`)

Eine Zeile je Quelle, zusammengetragen am 29.11.2026 (Nachtrag Phase 9B am selben Tag: Bai2026-Singer, SMC2006) aus [`LITERATURE_CHECK_PHASE7_VQ.md`](LITERATURE_CHECK_PHASE7_VQ.md) (**L7**), [`LITERATURE_CHECK_PHASE8.md`](LITERATURE_CHECK_PHASE8.md) (**L8**), [`phase9/LITERATURE_CHECK_M3.md`](phase9/LITERATURE_CHECK_M3.md) (**L9**) und der Literaturliste von [`phase8/NOTIZ_4_UNTERGRENZEN_C1_C2.md`](phase8/NOTIZ_4_UNTERGRENZEN_C1_C2.md) §5 (**N4**). Dazu kommt [`phase8/NOTIZ_4_GEGENLESEN_FABLE.md`](phase8/NOTIZ_4_GEGENLESEN_FABLE.md) (**F4**), wo sie einen Lesestand ergänzt.

Regeln:
- Lesestand, Zugang und Urteil sind aus den Vermerken übernommen und weder hoch- noch herabgestuft. Bei Widerspruch gelten die Vermerke; die drei LITERATURE_CHECK-Dateien bleiben bestehen.
- DOI oder arXiv-Nummer nur, wenn sie im Repo steht; sonst „nicht im Repo“. Zugang „nicht ermittelt“ heißt: Die Vermerke sagen dazu nichts.
- Keine PDFs im Repo, nur Verweise.
- Die Spalte „Aussagen“ nennt Namen aus [`THEOREMS.md`](THEOREMS.md). „Herkunft“ heißt: Die Quelle wird in der Herkunftsangabe der Bauart genannt (L7 §4, L8 §4), trägt aber keine Zeile im Satzregister.

Abkürzungen der Leser: **PC** = Claude im Prüferchat, **AG** = Antigravity, **Fable** = Claude Fable 5.2, **Sol** = `openai/gpt-6.2-sol`.

## 1. Covering Arrays und Codes

| Kürzel | volle Angabe | DOI oder arXiv | Zugang | Lesestand | wer wann gelesen | Aussagen | Fundstelle im Repo |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bush1952 | Bush, Polynomauswertung, `OA(q^t; t, q+1, q)` (1952) | nicht im Repo | nicht ermittelt | ungelesen; als Standardvorarbeit geführt | — | Aussage A, M3 Satz 1 (Gerüst); Herkunft | L7 §4, L8 §4, L9 §1 |
| CKRS2010 | Colbourn, Kéri, Rivas Soriano, Schlage-Puchta (2010), Lemma 3.1, Satz 3.2, Lemma 3.3 (Nummerierung des Autoren-Preprints) | nicht im Repo | Autoren-Preprint frei (Server der Universität Rostock); Zeitschriftenfassung nicht ermittelt | Volltext (Preprint), S. 1–5, 7, 9, 23, 25–35; Zeitschriftenfassung ungelesen | PC 26.11.2026 (L7 §2.6) | Aussage A (Lemma 3.3 als direkte Vorarbeit); M3 Satz 1 (2D-Vorarbeit); Herkunft | L7 §2.3, §2.6; L8 §2.1; L9 §1 |
| Bai2026c | X. Bai, „Covering arrays from line-polychromatic colourings of affine planes“, Preprint 30.10.2026 (`polychrome-bai2026`) | `doi:10.5281/zenodo.23787051` | frei (Zenodo, Version 1.0) | Volltext in Teilen: L7 Zusammenfassung, §1–§2, §5, §8–§12, Tab. 2–4; L8 S. 1–9, 17–19; Thm. 6.2, Kor. 6.3, Thm. 7.2 | PC 26.11. (L7), PC 28.11. und 29.11. (S. 1–3, 8–9); AG aus PDF (L9) | keine Zeile (Herkunft; Abgrenzung zu M3) | L7 §2.1, §2.7; L8 §1, §2.2; L9 §1 |
| Bai2026-Ablage | X. Bai, Datenablage zu Bai2026c (`deposit-bai2026`): Arrays, Zertifikate, Prüfprogramme, Lean-Quellen; `records.csv` mit 301 Einträgen | `doi:10.5281/zenodo.23787055` | frei (Zenodo, Version 1.0) | Record-Seite abgerufen, `records.csv` gelesen (L7, T4); Dateien sonst nicht | PC 26.11. (L7 §2.7); Zuordnung „Datenablage“ laut Abschnitt „Data availability“ in Bai2026c selbst, von Fable am 29.11. im alphaXiv-Text `v1` gelesen (Angabe Justus; Bericht nicht im Repo) | keine | L7 §2.7; [`T4_MINUS3Q2_ANALYSIS.md`](T4_MINUS3Q2_ANALYSIS.md); [`LITERATURE_CHECK_T4_NEARBUSH.md`](LITERATURE_CHECK_T4_NEARBUSH.md) |
| Bai2026d | X. Bai, „Two-block covering arrays from elliptic curves and curves of genus two“, Preprint 08.11.2026 (`twoblock-bai2026`) | nicht belegt: L9 führt `doi:10.5281/zenodo.23787055`; ob die Zweiblock-Arbeit unter dieser DOI liegt, ist **ungeprüft** (die DOI ist nach Bai2026c die Datenablage, siehe Bai2026-Ablage) | laut `ca-tools` `references.csv @ 2be5ad6` (`twoblock-bai2026`): `doi:10.5281/zenodo.24055371`; sonst nicht ermittelt | L7: Volltext in Teilen (Zusammenfassung, §1–§2, §7–§10); L9: „Voll-PDF nicht vollständig gelesen“, sonst Sekundärangabe über den Tabellenstand; **30.11.: Fassung `v1` gelesen, S. 1–2, 7–13** (alphaXiv-Index `2611.two-block-covering-arrays-curves`; Zenodo-Seite nicht erreichbar): Thm. A, Thm. 5.2, Lemma 6.1–Kor. 6.5, Tab. 2, Tab. 3 | PC 26.11. (L7); L9 28.11.; Claude (Phase-9B-Chat) 30.11. | keine (Abgrenzung M3: hält 8 der 13 Vergleichszellen); **Phase 9:** Tab. 3 (Genus 2, Thm. 5.2) nennt `CA(3528481; 6, 24, 11)` und `CA(48191617; 6, 32, 17)`, die beide Phase-9B-Arrays dominieren; Phase 9B eingestellt, Suchlinie CPHF `t = 6` geparkt | L7 §1, §2.5; L9 §1, §3 Punkt 1 |; [CPHF_T6_EINREICHUNG §10.5](phase9/CPHF_T6_EINREICHUNG.md)
| Bai2026-Singer | X. Bai, „Two-row covering perfect hash families from Singer cycles, and upper bounds for their length“ (paper B), Fassung `v2` vom 08.11.2026 (`singer-cphf-bai2026`); Fassung 1 hieß „… and an improved table of covering arrays“ | `v1`: `doi:10.5281/zenodo.23787053` (Literaturliste von `v2`, Nr. [4]); `v2`: `doi:10.5281/zenodo.24054350` (laut `ca-tools` `table/references.csv @ 2be5ad6`) | `v2` frei im alphaXiv-Index; Zenodo nicht abgerufen | Volltext in Teilen, `v2`: L8 S. 1–5, 12, 14, 17, 19, 21; 29.11. S. 1–3, 11–12, 17–20 (Theorem A, §6 „Computer results: strength six“, §7, Tab. 3, §10–§12, Data availability, Literatur) | PC 28.11. (L8); Claude (Phase-9B-Chat) 29.11. | keine Zeile im Satzregister; Herkunft der Phase-9B-Familien `CPHF(2; 20, 11, 6)` und `CPHF(2; 27, 17, 6)` (Muster von Theorem 3.2, auf `t = 6` übertragen); Bais eigene `t = 6`-Familien (§6/§7.2, `k = 19` bzw. `26` bei gleichem `N`) sind nach dem Muster von Theorem 6.2 gebaut und in unserer Parametrisierung nicht darstellbar (gerechnet, [`phase9/CPHF_T6_EINREICHUNG.md`](phase9/CPHF_T6_EINREICHUNG.md) §4) | L8 §1, §2.3; [`phase9/submission_prep_cphf_t6/HOW.md`](phase9/submission_prep_cphf_t6/HOW.md); [`phase9/CPHF_T6_EINREICHUNG.md`](phase9/CPHF_T6_EINREICHUNG.md) |
| Bai2026-Begleit | X. Bai, Begleit-Preprint (Begleitpapier zu zwei Blöcken) | `doi:10.5281/zenodo.23787053`; laut Notiz 2 §7 auch `10.5281/zenodo.24054350` | nicht ermittelt; `24054350` in der Sitzung von L8 nicht abrufbar (Abruf begrenzt) | ungelesen | — | keine | L7 §2.7; L8 §1, §6; [`phase8/NOTIZ_2_FORMEL.md`](phase8/NOTIZ_2_FORMEL.md). **Widerspruch (29.11.):** Laut Literaturliste von Bai2026-Singer `v2` ist `23787053` Fassung 1 von paper B, laut `ca-tools` `references.csv` ist `24054350` Fassung 2 von paper B; ob es daneben ein eigenes Begleitpapier gibt, ist offen |
| SMC2006 | G. B. Sherwood, S. S. Martirosyan, C. J. Colbourn, „Covering arrays of higher strength from permutation vectors“, *J. Combin. Des.* 14 (2006), 202–213 (`cphf-smc2006`) | `doi:10.1002/jcd.20067` (laut `ca-tools` `tools/cphf/README.md`) | nicht ermittelt | ungelesen; Definition und Ausrollregel (auch affin) sekundär über `ca-tools` `submissions/README.md`, `tools/cphf/README.md`, `cphfcheck.c` und Bai2026-Singer §2 | — | keine Zeile; Grundlage der Phase-9B-Pakete (`builds_on`) | [`phase9/CPHF_T6_EINREICHUNG.md`](phase9/CPHF_T6_EINREICHUNG.md) |
| Sitjar2026 | T. N. Sitjar, „New upper bounds for covering arrays of strengths 3 to 6“, Version 1.4, 13.11.2026; Archiv `v1.10` | Archiv `doi:10.5281/zenodo.24205260` | frei (Zenodo, Archiv) | Volltext (9 Seiten); Archiv-Seite abgerufen | PC 26.11. (L7), PC 28.11. (L8) | Aussage A (Rahmen: Lemma 1, Vereinigung von Nebenklassen); Herkunft | L7 §2.2, §2.7; L8 §1, §2.3; L9 §1 |
| SMS2025 | Shokri, Moura, Stevens, Stärke 4, `(q^2+1)/2` Spalten | `arXiv:2510.13122` | frei (arXiv) | Treffer der Suche gesichtet | PC 26.11. (L7) | keine (anderer Bereich) | L7 §2.5, L8 §2.3 |
| CIJSSS2022 | Colbourn, Ingalls, Jedwab, Saaltink, Smith, Stevens, Stärke 3, `q^2 + 2` Spalten | `arXiv:2210.11961` | frei (arXiv) | Treffer der Suche gesichtet | PC 26.11. (L7) | keine (anderer Bereich) | L7 §2.5 |
| TJIM2024 | Torres-Jimenez, Izquierdo-Marquez (2024), *Mathematics* 12(12), 1908, Table 5 | nicht im Repo | nicht ermittelt | Sekundärangabe (Tabellenstand `ca-tools @ b689967`) | L9 28.11. | keine (hält 4 der 13 M3-Vergleichszellen) | L9 §1 |
| LJY2009 | Li, Ji, Yin, *Des. Codes Cryptogr.* 50 (2009) | nicht im Repo | laut Bericht Bezahlschranke | ungelesen (Quelle der `4375` bei `(5, 7, 5)` offen) | — | keine | L7 §2.6, §5; L8 §7.5 |
| JLY2012 | Ji, Li, Yin (2012) | nicht im Repo | laut Bericht Bezahlschranke | ungelesen | — | keine | L7 §2.6, §5; L8 §7.5 |
| JY2010 | Ji, Yin (2010) | nicht im Repo | laut Bericht Bezahlschranke | ungelesen | — | keine | L7 §5; L8 §7.5 |
| SLM2002 | Stevens, Ling, Mendelsohn (2002), Thm. 2.5 | nicht im Repo | nicht ermittelt | ungelesen; nur aus Bericht | — | keine | L8 §7.3, §7.5 |
| Colbourn2004 | Colbourn (2004) | nicht im Repo | nicht ermittelt | ungelesen | — | keine | L7 §5 |
| Colbourn2008 | Colbourn (2008) | nicht im Repo | nicht ermittelt | ungelesen | — | keine | L7 §5 |
| Colbourn2014 | Colbourn (2014) | nicht im Repo | nicht ermittelt | ungelesen | — | keine | L7 §5 |
| Colbourn2015 | Colbourn (2015) | nicht im Repo | nicht ermittelt | ungelesen | — | keine | L7 §5 |
| Hartman2005 | Hartman (2005) | nicht im Repo | nicht ermittelt | ungelesen | — | keine | L7 §5 |
| HSS | Hedayat, Sloane, Stufken | nicht im Repo | nicht ermittelt | ungelesen | — | keine | L7 §5 |
| CK2002 | Chateauneuf, Kreher (2002) | nicht im Repo | nicht ermittelt | ungelesen | — | keine | L7 §5 |
| CL2018 | Colbourn, Lanus (2018) | nicht im Repo | nicht ermittelt | ungelesen | — | keine | L7 §5 |
| NCK2013 | Nayeri, Colbourn, Konjevod (2013) | nicht im Repo | nicht ermittelt | ungelesen | — | keine | L7 §5 |

## 2. Endliche Geometrie und Kombinatorik

| Kürzel | volle Angabe | DOI oder arXiv | Zugang | Lesestand | wer wann gelesen | Aussagen | Fundstelle im Repo |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Jamison1977 | R. E. Jamison, „Covering finite fields with cosets of subspaces“, *J. Combin. Theory Ser. A* 22 (1977), 253–266 | nicht im Repo | in der Sitzung nicht abrufbar (ScienceDirect) | ungelesen; Aussage sekundär über Brouwer–Schrijver und Bai2026c Satz 2.2 | — | Lemma J, Satz U, Satz C.1, Satz C.2 | L8 §3, §6; N4 §1, §5 [2] |
| BS1978 | A. E. Brouwer, A. Schrijver, „The blocking number of an affine space“, *J. Combin. Theory Ser. A* 24 (1978), 251–253 | nicht im Repo | Original-PDF im CWI-Archiv (laut L8) | Auszug des Originals (Einleitung, Satz) | PC 27.11. (Gate-1-Prüfung) | Lemma J, Satz U, Satz C.1, Satz C.2 | L8 §1, §3; N4 §1, §5 [2] |
| BB1986 | A. Blokhuis, A. E. Brouwer, „Blocking sets in Desarguesian projective planes“, *Bull. London Math. Soc.* 18(2) (1986), 132–134 | nicht im Repo | nicht ermittelt | ungelesen; sekundär über BHKT2017 Result 3.11 | — | Lemma J (äquivalent), Satz C.1 (`e_5`), Satz C.2 (`c_2`) | L8 §3, §6; N4 §1, §5 [3]; F4 „Nicht geprüft“ |
| BHKT2017 | D. Bartoli, T. Héger, G. Kiss, M. Takáts, „On the metric dimension of affine planes, biaffine planes and generalized quadrangles“, *Australas. J. Combin.* 72 (2018), 226–248 | `arXiv:1706.06583` | frei (arXiv) | Volltext `v1`, S. 1–14, 17, 20–22; Wortlaut von Result 3.11 in `v1`; Nummerierung in der Zeitschriftenfassung nicht geprüft | PC 28.11. (L8); Fable 29.11. (F4) | Lemma J, Satz C.1, Satz C.2 | L8 §1, §3, §5; N4 §1, §5 [5]; F4 Punkt 1 |
| Blokhuis1994 | A. Blokhuis, „On the size of a blocking set in `PG(2, p)`“, *Combinatorica* 14(1) (1994), 111–114 | nicht im Repo | Abstract frei (Springer/Unpaywall); Volltext nicht ermittelt | nur Abstract | PC 28.11. (L8) | Satz C.1 (`bl(p) = (3p+1)/2`) | L8 §1, §3, §6; N4 §1, §5 [4] |
| Bruen1970 | A. A. Bruen, „Baer subplanes and blocking sets“, *Bull. Amer. Math. Soc.* 76 (1970), 342–344 | nicht im Repo | Volltext in der Sitzung nicht abrufbar (AMS); Auszug über Websuche | Auszug des Originals (Satz „Baer subplanes form blocking sets“, Lemma 2, Satz 1) | PC 28.11. (L8) | Satz C.2 (`\|A_s\| >= q + sqrt(q)`); Baer-Gitter (Notiz 3 §3); Herkunft | L8 §1, §3, §4; N4 §1, §5 [1] |
| Bruen1971 | A. A. Bruen, „Blocking sets in finite projective planes“, *SIAM J. Appl. Math.* 21 (1971), 380–392 | nicht im Repo | nicht ermittelt | ungelesen; Schranke sekundär über Bruen1980 | — | Satz C.2 | L8 §3, §6; N4 §5 [1] |
| Bruen1980 | A. A. Bruen, „Blocking sets and skew subspaces of projective space“, *Canad. J. Math.* 32 (1980) | nicht im Repo | Auszug über Websuche | Auszug, Satz 1 (Zitat von Bruen 1970/1971) | PC 28.11. (L8) | Satz C.2 (Sekundärbeleg) | L8 §1, §3 |
| Ebert1978 | Ebert (1978), Sekundärbeleg für die Bruen-Schranke | nicht im Repo | nicht ermittelt | in L8 als Sekundärbestätigung genannt; Lesestand nicht vermerkt | — | Satz C.2 (Sekundärbeleg) | L8 §3 |
| Bruck1960 | Bruck (1960), Zerlegung von `PG(2, q)` in Baer-Unterebenen | nicht im Repo | nicht ermittelt | ungelesen; sekundär über Kurz2021 und Brouwer (CWI-Bericht) | — | keine (Hintergrund Baer-Gitter); Herkunft | L8 §3, §4, §6 |
| Kurz2021 | Kurz, Sekundärquelle zu Bruck1960 | `arXiv:2112.11763` | frei (arXiv) | als Sekundärquelle benutzt; Lesestand nicht vermerkt | — | keine | L8 §3 |
| Koenig1916 | D. Kőnig, „Über Graphen und ihre Anwendung auf Determinantentheorie und Mengenlehre“, *Math. Ann.* 77 (1916), 453–465 | nicht im Repo | nicht ermittelt | ungelesen; sekundär über arXiv:2308.16808, Satz 2.7 | — | keine (`PHASE8_ARGUMENTE.md` 1.3) | L8 §3, §6 |
| Sek2308 | Sekundärquelle zu Kőnig (Satz 2.7) | `arXiv:2308.16808` | frei (arXiv) | Satz 2.7 als Beleg benutzt; Lesestand nicht vermerkt | — | keine | L8 §3 |
| Redei1970 | Rédei (1970), Funktionen mit wenigen Richtungen | nicht im Repo | nicht ermittelt | ungelesen; Aussage im Abstract von arXiv:2610.28002 zitiert | — | keine (Notiz 1 §4, Notiz 2 §7) | L8 §3, §6 |
| LS1981 | Lovász, Schrijver (1981) | nicht im Repo | nicht ermittelt | ungelesen | — | keine (Notiz 1 §4) | L8 §3, §6 |
| BBBSS1999 | Blokhuis, Ball, Brouwer, Storme, Szőnyi (1999) | nicht im Repo | nicht ermittelt | ungelesen | — | keine (Notiz 1 §4) | L8 §3, §6 |
| Ball2003 | Ball (2003) | nicht im Repo | nicht ermittelt | ungelesen | — | keine (Notiz 1 §4) | L8 §3, §6 |
| Abs2610 | Arbeit mit Abstract-Zitat der Rédei-Aussage | `arXiv:2610.28002` | frei (arXiv) | nur Abstract | PC 28.11. (L8) | keine | L8 §3 |
| diPaola1969 | di Paola (1969), projektives Dreieck als blockierende Menge | nicht im Repo | nicht ermittelt | ungelesen; Blokhuis1994 nennt im Abstract die „Vermutung von di Paola“ | — | keine (Hintergrund Rédei-Klassen) | L8 §3, §6 |
| BMPS2006 | Barát, Marcugini, Pambianco, Szőnyi (2006), Zerlegung von `PG(2, q)` in disjunkte blockierende Mengen | nicht im Repo | nicht ermittelt | ungelesen; bei Bai2026c §11 genannt | — | keine | L8 §2.2, §6 |
| AGY2026 | Asgarli, Ghioca, Yip (2026) | nicht im Repo | nicht ermittelt | ungelesen; bei Bai2026c §11 genannt | — | keine | L8 §2.2 |
| BMP2010 | A. A. Bruen, F. Mazzocca, O. Polverino, „Blocking sets, linear groups and transversal designs“, *Quaderni di Matematica* (2010) | `doi:10.4399/97888548357195` | nicht zugänglich (Suche ohne Treffer, DOI-Abruf nicht freigegeben) | ungelesen; bibliographische Daten sekundär | PC 29.11. (nur Bibliographie) | keine; Bezug zu den Klassen in `M(R)` laut L8 offen | L8 §6, §7.3, §7.5 |
| BallBlokhuis1996 | Ball, Blokhuis (1996), Thm. 3.1 (doppelt blockierende Mengen) | nicht im Repo | nicht ermittelt | ungelesen; nur aus Bericht | — | keine (in Phase 8 nicht benutzt) | L8 §7.2, §7.3, §7.5 |
| Ball1999 | Ball (1999), Thm. 4.1 (= Blokhuis–Ball 1999, Thm. 10.3) | nicht im Repo | nicht ermittelt | ungelesen; nur aus Bericht | — | keine (in Phase 8 nicht benutzt) | L8 §7.2 |

## 3. Sonstige

| Kürzel | volle Angabe | DOI oder arXiv | Zugang | Lesestand | wer wann gelesen | Aussagen | Fundstelle im Repo |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BHP2001 | Baker, Harman, Pintz (2001), Primzahllücken | nicht im Repo | nicht ermittelt | ungelesen; nur aus Bericht | — | keine (Grenze der Wortwahl: keine Asymptotik von `CAN(t, q+2, q)`) | L8 §4, §7.3 |
| DR-Berichte | fünf Deep-Research-Berichte (Gemini, 28.11.2026), Titel in L8 §7 | — | nicht im Repo | gelesen; Angaben als ungeprüfte Sekundärangaben geführt | PC 28.11. | keine | L8 §7 |

## 4. Nicht erfasst

- **Datenquellen:** `chrispbsmolen/ca-tools` (Tabellenstände je Commit), `aadwyer/CA_Database` (nicht durchgesehen), NIST- und Colbourn-Tabellen (nicht abgeglichen); siehe L8 §6 und L9 §3.
- **Weitere Vermerke:** [`LITERATURE_CHECK_PGL_CCL.md`](LITERATURE_CHECK_PGL_CCL.md) (PR `#88`) und [`LITERATURE_CHECK_T4_NEARBUSH.md`](LITERATURE_CHECK_T4_NEARBUSH.md) gehörten nicht zum Auftrag und sind hier noch nicht eingetragen.
- [`LITERATURE_CHECK_CAN_QPLUS2.md`](LITERATURE_CHECK_CAN_QPLUS2.md) (29.11.2026): Literaturkarte `CAN(t, q+2, q)`, `t >= 4`; Quellen dort, nicht im Register.
- [`LITERATURE_CHECK_OZBUDAK_POTAPOV.md`](LITERATURE_CHECK_OZBUDAK_POTAPOV.md) (29.11.2026): Özbudak–Potapov, `ca-tools` PRs `#102`–`#104`, Bauart gegen `L_t(R)`; Urteil (3), Manuskript nicht zugänglich; Quellen dort, nicht im Register.
- **Standardsätze ohne Literaturangabe im Repo**, z. B. der Heiratssatz von Hall (M3 Satz 3) oder Ruzsa–Szemerédi (Dok. A §4.2).
