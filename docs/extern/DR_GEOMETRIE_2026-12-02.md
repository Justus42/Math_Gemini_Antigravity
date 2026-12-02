# Deep Research (Gemini): Ist das Färbungsproblem hinter LIN-2D in der endlichen Geometrie bekannt? (`docs/extern/DR_GEOMETRIE_2026-12-02.md`)

Quelle: Gemini Deep Research (Pro), 02.12.2026, Bericht „Extremal Blocking Colourings in AG(2,q)“ (14 S., PDF bei Justus, nicht im Repo). Auftrag: Problem ohne CA-Sprache (Multimenge in `AG(2, q)`, zwei Färbungen, jede Farbklasse trifft jede nichtwaagerechte Gerade, alle Farbpaare). Zusammenfassung und Einordnung: Claude Opus, 02.12.2026. Belegart: Recherche durch Gemini, Fundstellen nicht von uns nachgelesen.

## Befund

- **Urteil:** In begutachteter Literatur und arXiv nicht gefunden; „verwandt, aber verschieden“. Einzige direkte Überschneidung: unsere eigenen ca-tools-Einträge (von Gemini als fremd behandelt).
- **Nächste Stränge:** disjunkte Blocking Sets / Kriesell-Vermutung (Barát, Marcugini, Pambianco, Szőnyi 2006; Asgarli, Ghioca, Yip 2026); Baer-Partitionen von `PG(2, s^2)` (nur `q - s + 1` Klassen); obere chromatische Zahl, Regenbogen-Vermeidung (Bacsó, Héger, Szőnyi; Blázsik u. a.); Geometrie biaffiner Ebenen `BG(2, q)` (Bartoli, Héger, Kiss, Takáts 2018); Bai 2026 (linienpolychromatisch, einfache Punktmenge, alle affinen Geraden).
- **Werkzeuge**, die unsere Beweise nutzen: Bruen; Szőnyi `1 mod p`; Ball–Blokhuis 1996 (minimale Blocking Sets in Quadratordnung: Baer oder `>= q + 2√q + 1`) als mögliche Verschärfung; lineare Mengen (Lunardon, Polverino, Lavrauw).
- **Wichtige Einordnung:** Allgemeine Stärke-2-Werte liegen unter unserer Größe (`CAN(2, 11, 9) <= 98 < 105`, `CAN(2, 18, 16) <= 285 < 316`); der Überschuss `qs - s` ist ein reiner Effekt der `AG(2, q)`-Einbettung. Die Aussage hat also nur innerhalb des Modells Gewicht (deckt sich mit FELD §3).
- **Begriff:** In der Geometrie meint „Baer cone“ meist etwas anderes (Kegel mit Unterraumspitze in `PG(n, s^2)`, `n >= 3`). Für künftige Texte besser „`F_q^*`-Skalierung einer `F_s`-linearen Menge vom Rang 3 (projektiv eine Baer-Unterebene)“.
- **Ansprechpartner**, falls es je nach außen geht: Budapester Gruppe (Szőnyi, Weiner, Héger, Csajbók), Blokhuis, Ball, Polverino, Lavrauw.

## Grenzen

Fundstellen nicht nachgelesen; ein Teil der Zitate im PDF ist durch Formatfehler verstümmelt. Bai-Volltext für Gemini nicht lesbar (unsere eigene Prüfung über Gemini vom 02.12. steht in [`p8rest/LIN2D_VORPRUEFUNG.md`](../p8rest/LIN2D_VORPRUEFUNG.md) §4).
