# Literaturvermerk (RULES „Meldung nach außen“ 2c) für Paket A (`docs/m3einreichung/LITERATUR_2C.md`)

Stand 01.12.2026, Claude (Opus). Baut auf [`../phase9/LITERATURE_CHECK_M3.md`](../phase9/LITERATURE_CHECK_M3.md) (28./29.11.) auf und ergänzt, was seitdem gelesen wurde.

**Frage: Ist das Modell mit drei Zusatzspalten (`M_3`, `k = q + 3`) anderswo veröffentlicht?** In den gelesenen Quellen nicht gefunden. Gefunden wurden verwandte Bauarten mit **zwei** Zusatzspalten und der allgemeine Rahmen „Vereinigung von Nebenklassen eines linearen Codes“; die konkrete Wahl (Nebenklassen des Reed–Solomon-Teilcodes vom Grad `<= t - 4` über den `q` Auswertungsspalten, drei freie Spalten `(a, b, c)`, Bedingungen Typ 0–3 an die Liste) steht in keiner gelesenen Arbeit. Das ist keine Neuheitsaussage.

| Quelle | gelesen | Bezug zu `M_3` |
|---|---|---|
| Bush 1952 (`oa-bush1952`) | Standard | Grundlage der `q` Auswertungsspalten |
| CKRS 2010, Lemma 3.3 (`fuse-ckrs2010`) | Autoren-Preprint (siehe `LITERATURE_CHECK_PHASE7_VQ.md` §2.6) | Nebenklassen-Lift mit **zwei** Zusatzspalten (`k = q + 2`); `M_3` hat drei |
| Bai2026c (`polychrome-bai2026`), Thm. 6.2/Kor. 6.3, Tab. 3/4 | Sätze und Tabellen gelesen (alphaXiv, `v1`, 30.11.) | **zwei** neue Spalten über `q + 1` Bush-Spalten (`k = q + 3`) aus zwei linien-polychromatischen Färbungen; andere Bauart. Für `q = 7..13` größer als unsere Werte. Grundlage von `CA(7056; 4, 11, 8)` |
| Bai2026d (`twoblock-bai2026`) Tab. 3 | über [`BAI2026D_TAB3_ABGLEICH.md`](../BAI2026D_TAB3_ABGLEICH.md) | Zweiblock-Arrays, `2q^t - q^(t-1)`; andere Bauart, an allen 13 Zellen größer |
| Bai2026-Singer `v2` | Tab. 1 und §6 gelesen | CPHF mit zwei Zeilen, `k = 2q + 2`; andere Bauart |
| Sitjar v1.4, Lemma 1 | gelesen | allgemeiner Rahmen „Vereinigung von Nebenklassen“; keine `k = q + 3`-Bauart über dem Bush-Code |
| Özbudak–Potapov (Syndrom-Konstruktion `A(H, X)`) | Einreichungstexte in ca-tools gelesen; **Manuskript nicht zugänglich** | gleicher allgemeiner Rahmen (für Primzahl `q` ist `L_t(R)` ein `A(H, X)`, ANSAETZE `AHX`); ob das Manuskript eine `k = q + 3`-Bauart mit drei freien Spalten enthält, ist offen. Ihre eingereichten Arrays haben `t = 5, 6` nur bei `k <= 8` |
| Colbourn–Lanus 2018, Walker–Colbourn 2009, Nayeri–Colbourn–Konjevod 2013 | **nicht gelesen**, nur ihre Tabellenzeilen | CPHF-, SCPHF- und Nachoptimierungs-Werte; für `t = 4` durch das gegengelesene Argument in `M3_VORPRUEFUNG.md` (Nachtrag) und die Tabelle abgedeckt |

Wortwahl für die Meldung: „kleiner als die Tabelle am Commit X“; keine allgemeine Aussage über `M_3`; die Lemmata `P1`–`P11` werden nicht als bewiesen genannt.
