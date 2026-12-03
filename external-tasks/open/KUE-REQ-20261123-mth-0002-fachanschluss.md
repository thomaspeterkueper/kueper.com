# KUE-REQ-20261123-001 – KUE-MTH-0002-2026-DE (Grundbegriffe – Kriterien ihrer Auswahl): fachlichen Anschluss und Marker prüfen

Status: open
Datum: 2026-11-23
Quelle: Begutachtung nach ECO-ARC-0037 (Claude)
Prüfbericht: `kueper-ecosystem/reviews/2026-11-23-KUE-MTH-0002-2026-DE.md`
Claude-Status: entschieden – Thomas-Entscheidung 02.12.2026 (Punkte 1 und 2)

## Anlass

Die Begutachtung vom 2026-11-23 fand keine sachlichen Fehler, keine kaputten Links und keine veralteten Aussagen. Das Dokument enthält keine empirischen Behauptungen und keine Quellen. Zwei Punkte sind Vorschläge, keine Korrekturen.

## Vorschläge

1. **Marker:** Das Frontmatter führt `marker: [R]`. Das Dokument legt methodische Kriterien fest und berichtet keinen empirischen Befund. Prüfen, ob ein anderer Marker (oder keiner) besser passt – Entscheidung Thomas.
2. **Fachlicher Anschluss (optional):** K1 (Nicht-Ableitbarkeit), K6 (Unabhängigkeit) und K9 („fehlender Beweis der Ableitbarkeit ist kein Beweis der Nicht-Ableitbarkeit“) entsprechen in der formalen Logik bekannten Prüfverfahren. Ein kurzer Abschnitt „Fachliche Anschlüsse“ könnte darauf verweisen, ohne die Kriterien zu ändern:
   - Padoas Methode (1900): Ein Begriff ist aus den übrigen nicht definierbar, wenn sich zwei Modelle angeben lassen, die in allen übrigen Grundbegriffen übereinstimmen, im fraglichen Begriff aber nicht.
   - Beths Definierbarkeitssatz (1953): In der Prädikatenlogik erster Stufe fallen implizite und explizite Definierbarkeit zusammen.
   - Unabhängigkeitsbeweise für Axiome durch Modelle (Hilbert, *Grundlagen der Geometrie*, 1899).
   Quellen nach Fachwissen, vor Übernahme an der Literatur prüfen.

## Erwartetes Ergebnis

Entscheidung von Thomas zu Punkt 1 und 2; bei Zustimmung Umsetzung mit Versionssprung und Revisionsvermerk.

## Ergänzung 2026-11-24 – KUE-MTH-0003 und KUE-MTH-0004

Prüfberichte: `kueper-ecosystem/reviews/2026-11-24-KUE-MTH-0003-2026-DE.md`, `kueper-ecosystem/reviews/2026-11-24-KUE-MTH-0004-2026-DE.md`
Claude-Status: Marker entschieden – Thomas-Entscheidung 02.12.2026; Fachanschluss wartet auf Thomas (berührt Thomas' methodisches Rahmenwerk)

3. **Marker:** Auch KUE-MTH-0003 und -0004 führen `marker: [R]`, obwohl sie methodische Prüfungen bzw. Entscheidungen festhalten. Gleiche Frage wie Punkt 1.
4. **Fachlicher Anschluss zu KUE-MTH-0003/0004 (optional):** Die Kandidaten und ihre Prüfspannungen sind in der Philosophie gut bearbeitet. Ein kurzer Abschnitt „Fachliche Anschlüsse“ könnte darauf verweisen, ohne Bewertungen zu ändern:
   - Unterscheidbarkeit als Grundoperation: G. Spencer-Brown, *Laws of Form* (1969) – Kalkül, der mit dem Akt „Draw a distinction“ beginnt; Kandidat A wird dort gerade als fundamental gesetzt.
   - Identität als Teil der Logik: In der Prädikatenlogik erster Stufe mit Gleichheit gehört `=` zur logischen Sprache (Stützt die Bewertung in KUE-MTH-0004 §4); dazu Quines Formel „no entity without identity“ und Leibniz' Prinzip der Identität des Ununterscheidbaren (Spannung Kandidat A/C).
   - Relation vor Relata: ontischer Strukturenrealismus (Ladyman, French) vertritt Relationen ohne vorgängige Relata – genau die Prüfspannung zu Kandidat D und die Frage nach dem Trägerbegriff in KUE-MTH-0004. Überblick: Stanford Encyclopedia of Philosophy, „Structural Realism“ und „Relations“.
   Quellen nach Fachwissen und den SEP-Einträgen; vor Übernahme an der Literatur prüfen.

## Ergänzung 2026-11-28 – KUE-MTH-0005

Prüfbericht: `kueper-ecosystem/reviews/2026-11-28-KUE-MTH-0005-2026-DE.md`
Claude-Status: Marker entschieden – Thomas-Entscheidung 02.12.2026; Fachanschluss wartet auf Thomas (berührt Thomas' methodisches Rahmenwerk)

5. **Marker:** KUE-MTH-0005 führt wie KUE-MTH-0002 bis -0004 `marker: [R]`, schließt aber nur eine methodische Begriffsprüfung (FG-1) ab. Gleiche Frage wie Punkt 1.
6. **Fachlicher Anschluss zu KUE-MTH-0005 (optional):** Die Entscheidung „Relata als nicht interpretierte Argumentstellen“ entspricht der Stelligkeit (Arität) von Relationszeichen in der Prädikatenlogik; die Behandlung der Identität als Metasprache knüpft an Punkt 4 an. Die in §7 offen gelassene Frage, ob Relation selbst ableitbar ist, und die Entscheidung gegen einen eigenen Relata-Begriff berühren dieselbe Debatte wie Punkt 4 (ontischer Strukturenrealismus; SEP „Relations“, Abschnitt zu Relationen und ihren Relata). Ein Satz unter „Fachliche Anschlüsse“ würde genügen; Bewertungen bleiben unverändert. Quellen nach Fachwissen und SEP, vor Übernahme prüfen.

Teilweise erledigt: 2026-12-02 (Claude, mit Thomas) – Punkte 1, 2, 3 und 5 umgesetzt. Offen: Punkte 4 und 6 (optionale Abschnitte „Fachliche Anschlüsse“ in KUE-MTH-0003/-0004 bzw. -0005: Spencer-Brown, Identität in der Prädikatenlogik, Quine/Leibniz, ontischer Strukturenrealismus, Stelligkeit) – Thomas hat am 02.12.2026 nur den Fachanschluss für KUE-MTH-0002 entschieden.

## Umgesetzt (Teil, 2026-12-02)

- Pkt. 1, 3, 5 (Marker): mit KUE-REQ-20261119-001 erledigt – neuer Marker `M` (methodische Setzung) in Schema und Markerdokumentation, KUE-MTH-0002 bis -0005 auf `marker: [M]` umgestellt.
- Pkt. 2: KUE-MTH-0002 v0.3, neuer Abschnitt „Fachliche Anschlüsse“ zu K1, K6 und K9: Padoas Methode (Padoa 1900, gedruckt 1901, Bibliothèque du Congrès International de Philosophie III, S. 309–365), Beths Definierbarkeitssatz (Beth 1953, KNAW Proc. A 56 = Indag. Math. 15, S. 330–339), Unabhängigkeitsbeweise durch Modelle (Hilbert 1899, Grundlagen der Geometrie, Kap. II). Bibliographie am 2026-12-02 geprüft; Kriterien unverändert.
