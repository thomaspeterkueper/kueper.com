---
id: KUE-REQ-20261029-001
title: KUE-SCI-0059 – Korrekturen und Ergänzungen aus der Begutachtung 2026-10-29
status: done
source: KUE
target: KUE
created: 2026-10-29
requested_by: Claude (Begutachtung nach ECO-ARC-0037)
priority: medium
affects: [KUE]
supersedes: []
---

Claude-Status: entschieden – Thomas-Entscheidung 02.12.2026

# KUE-REQ-20261029-001 – KUE-SCI-0059 „Meteoritisches Eisen“: Änderungsvorschlag

## Anlass

Begutachtung nach [ECO-ARC-0037-2026-DE](https://github.com/thomaspeterkueper/kueper-ecosystem/blob/main/decisions/ECO-ARC-0037-2026-DE.md). Das Dokument hat Status „Kanonisch“ und wird deshalb nicht direkt geändert. Prüfbericht: `kueper-ecosystem/reviews/2026-10-29-KUE-SCI-0059-2026-DE.md`.

## Gewünschte Änderung

1. **Abschnitt 2.3, Tabelle:** „IIAB … häufigste Gruppe“ ist falsch. Die größte chemische Gruppe der Eisenmeteorite ist IIIAB (rund ein Drittel der klassifizierten Eisen; IAB etwa 19 %, IIAB etwa 11 %, IVA etwa 8 %). Vorschlag: Vermerk „häufigste Gruppe“ zu IIIAB verschieben. – Quelle: Scott, E. R. D., „Parent Bodies of Iron Meteorites“, IAU Colloquium (ca. 1977), Tab. I. Evidenz: [R], Fachliteratur.
2. **Abstract und 2.1, Abkühlrate:** „1–100 °C pro Million Jahre“ ist zu eng. Metallographische Abkühlraten unterscheiden sich stark nach Gruppe; für IVA wurden 19–3400 K/Myr bestimmt (Rasmussen, Ulff-Møller & Haack 1995, GCA), die Tabelle des Dokuments nennt IVA selbst „rascher Abkühlpfad“. Vorschlag: „je nach Gruppe etwa 10 bis mehrere 1000 K pro Million Jahre“, mit Verweis auf Goldstein et al. (2009). Evidenz: [R].
3. **2.1/2.2, Ausschließlichkeit:** „Kein irdischer Herstellungsprozess erzeugt dieses Gefüge“ präzisieren: Mikroskopische Widmanstätten-Strukturen sind auch aus Stählen und Schweißnähten bekannt; diagnostisch ist das makroskopische Lamellenmuster oktaedritischer Eisenmeteorite. Evidenz: [R], Lehrbuchwissen Metallkunde.
4. **Tabelle 1.2, Mörigen:** Nachweis war nicht das Widmanstätten-Gefüge, sondern die Zusammensetzung (Ni, Ge u. a.; Zuordnung zur Gruppe IAB, Kaalijärv als mögliche Quelle). Datierung ca. 900–800 v. Chr. – Quelle: Hofmann, B. A. et al. (2023), *Journal of Archaeological Science* 157, 105827. Herkunftsebene: `forschung`.
5. **Ergänzung 1.2:** Schatz von Villena (Spanien): Halbkugel und Armreif, ca. 1400–1200 v. Chr., Nickelgehalte sprechen für meteoritisches Eisen; wegen Korrosion ausdrücklich vorläufig. – Quelle: Rovira-Llorens, S. et al., *Trabajos de Prehistoria* (2023/2024). Kennzeichnung: [H], `forschung`.
6. **Abschnitt III, magnetische Träger:** Die wichtigsten Remanenzträger in meteoritischem Metall sind Tetrataenit (geordnetes FeNi) und die „cloudy zone“, nicht primär Magnetit; Magnetit tritt in Eisenmeteoriten v. a. in Schmelzkruste und Verwitterungsprodukten auf. Vorschlag: Abschnitt III um Tetrataenit/Cloudy Zone ergänzen und die Magnetit-Aussagen auf ihren Beleg prüfen. – Quelle: Bryson, J. F. J. et al. (2015), *Nature* 517, 472–475 (Paläomagnetismus der Pallasit-Mutterkörper, langlebiger Kerndynamo). Evidenz: [R].
7. **Abschnitt IV, epistemologische Tabelle:** Die Zeilen zu ²⁶Al/⁶⁰Fe und zu Magnetfeldanomalien in Eisenerzformationen haben im Text keine Grundlage. Entweder im Text mit Quelle belegen oder streichen.
8. **ECO-ARC-0036:** Historische Aussagen (Fundtabelle, *an.bar*-Deutung) mit Herkunftsebene kennzeichnen; *an.bar* = `forschung`, Prüfstand `sekundaer`.

## Begründung

Das Dokument ist kanonische Realgrundlage; die Punkte 1, 2 und 4 sind sachliche Fehler, 5 und 6 wichtige Lücken.

## Betroffene Repositories

- `kueper.com` (Dokument selbst)
- `kueper-knowledge-graph`: falls dort Claims aus KUE-SCI-0059 gespiegelt sind (in dieser Begutachtung nicht prüfbar, kein Zugriff)

## Erwartetes Ergebnis

Thomas entscheidet; bei Annahme neue Version 1.1 mit Revisionsvermerk.

## Ergänzung 2026-11-30 – aus der Begutachtung von OTA-SCI-0059-2026-DE

Quelle: Begutachtung nach ECO-ARC-0037, Zuordnung nach ECO-ARC-0038 §2 (Claude) · Prüfbericht `kueper-ecosystem/reviews/2026-11-30-OTA-SCI-0059-2026-DE.md` · Ergänzt diesen Request (statt eines eigenen EXT-Requests), weil OTA-SCI-0059 und KUE-SCI-0059 weitgehend deckungsgleich sind.

### Anlass

Begutachtung von `OTA-SCI-0059-2026-DE` (Meteoritisches Eisen) am 2026-11-30, Prüfbericht `kueper-ecosystem/reviews/2026-11-30-OTA-SCI-0059-2026-DE.md`. Die Abschnitte I–III des OTA-Dokuments entsprechen weitgehend `KUE-SCI-0059-2026-DE` (v1.0, Kanonisch). Zuordnung: KUE-Gegenstück vorhanden. OTA soll nach dem Merge auf Verweise gekürzt werden (`overtime-archive.org/external-tasks/open/OTA-REQ-20261130-002-meteoritisches-eisen-korrektur.md`, Punkt B). Dafür braucht es eine korrigierte KUE-Fassung. Der offene `KUE-REQ-20261029-001` (Pkt. 1–8) gilt weiter. Dieser Request **ergänzt** ihn um Punkte, die dort fehlen, und sollte mit ihm zusammen in einer v1.1 umgesetzt werden. Da KUE-SCI-0059 kanonisch ist, entscheidet Thomas.

### Gewünschte Änderung

**KUE-SCI-0059-2026-DE (Fortsetzung der Nummerierung von KUE-REQ-20261029-001):**

9. **§2.1, Entstehung:** „Die Eisen-Nickel-Schmelze entmischt sich in zwei Phasen“ → „Das bereits feste Metall entmischt sich: Aus Taenit scheidet sich Kamacit in Lamellen aus“. Der zweite Absatz von §2.1 (Phasendiagramm) beschreibt das schon richtig; der erste widerspricht ihm. [R]
10. **Tabelle 1.2, Ugarit:** „Fe₃O₄-Einschlüsse, Ni-Anomalie“ → „Ni- und Co-Gehalt (pXRF)“. Es handelt sich um eine einzelne Axt, „Bronzezeitliche Äxte“ ist also falsch. Quelle: Jambon, A. (2017), *Journal of Archaeological Science*, DOI 10.1016/j.jas.2017.09.008 (Band/Seiten am DOI prüfen). Nach der CNRS-Mitteilung untersucht die Arbeit auch Umm el-Marra (Syrien, um 2300 v. Chr.) und Shang-zeitliche Objekte (China, um 1400 v. Chr.); eine Ergänzung der Tabelle ist möglich. `forschung`, Prüfstand `sekundaer` (CNRS-Mitteilung gelesen, Paper nicht).
11. **Tabelle 1.2, Tutanchamun:** Nachweisspalte ergänzen: „Widmanstätten-Muster an der Klinge, Schmieden unter ~950 °C (Matsui et al. 2022, *Meteoritics & Planetary Science*)“. `forschung`, Prüfstand `sekundaer` (Volltext und DOI prüfen).
12. **Neue Funde 2025/2026 (Ergänzung 1.2, als [R/H] mit Datum):**
    - Griechenland/Kreta, 2. Jt. v. Chr.: Von 91 Eisenobjekten aus 33 Fundorten enthalten 13 Nickel, davon sind wahrscheinlich 10 Ringe aus meteoritischem Eisen (XRF). Gounelle, M. & Mantzourani, E. (2026), „Iron in Greece in the second millennium B.C.E.“, *Journal of Archaeological Science*, DOI 10.1016/j.jas.2026.106622. Prüfstand `sekundaer` (Science News, 07.08.2026).
    - Polen, Lausitzer Kultur (um 750–600 v. Chr., frühe Eisenzeit): 4 von 26 Objekten aus Gräbern bei Częstochowa sind aus meteoritischem Eisen (XRF, SEM). Jambon, A. et al. (2025), *Journal of Archaeological Science: Reports*. Bibliographie am Paper prüfen; Prüfstand `sekundaer` (Archaeology, 28.02.2025). Der Fund zeigt, dass meteoritisches Eisen noch nach Beginn der Verhüttung genutzt wurde.
    - Sanxingdui (China, Grube 7): Fragmente einer axtartigen Waffe, nach Metallographie und SEM-EDS als frühestes meteoritisches Eisenartefakt der chinesischen Bronzezeit gedeutet (Team H. Li, Universität Sichuan, 2026). Journal (vermutlich *Archaeological Research in Asia*), Datierung und Ni-Gehalt fehlen noch; nur mit Primärbeleg übernehmen, sonst als [H] mit Vermerk.
13. **Neuer Unterabschnitt „Frühe Wärmequellen der Mutterkörper“ [R]:** Er gibt der Tabellenzeile in §IV „²⁶Al und ⁶⁰Fe als Wärmequellen früher Asteroiden“ eine Textgrundlage (KUE-REQ-20261029-001 Pkt. 7, Variante „belegen“). Inhalt:
    - ²⁶Al (t½ ≈ 0,72 Myr) als Hauptwärmequelle der frühen Aufschmelzung. ⁶⁰Fe (t½ ≈ 2,6 Myr) trägt weniger bei; seine Anfangshäufigkeit ist umstritten: niedrig nach Tang & Dauphas 2012 (*EPSL* 359, 248), höher nach Ni-Isotopen in IID/IVB-Eisen (Cook et al. 2021, *ApJ* 917, 59).
    - Nachweis über Tochterisotope: ²⁶Mg-Überschüsse in CAI und Chondren, nicht in Eisenmeteoriten.
    - Zeitrahmen nach Hf-W: Die Mutterkörper magmatischer Eisenmeteorite akkretierten etwa 0,1–0,3 Myr nach den CAI, die Kernbildung dauerte etwa 1 Myr (Kruijer, T. S. et al. 2014, *Science* 344, 1150, DOI 10.1126/science.1251766).
    - Herkunftsebene `forschung`.
14. **§III, Magnetit (Konkretisierung von KUE-REQ-20261029-001 Pkt. 6):**
    - Remanenzträger mit Beleg: Tetrataenit-Inseln der cloudy zone, Koerzitivität bis etwa 2 T; Ms von Tetrataenit etwa 1 390 kA/m, von ungeordnetem Taenit etwa 1 273 kA/m (Einsle, J. F. et al. 2018, *PNAS* 115(49), E11436–E11445, DOI 10.1073/pnas.1809378115).
    - Magnetit: Die Schmelzkruste von Eisenmeteoriten ist „weitgehend Magnetit“; die Verwitterung bildet Akaganeit, Goethit und Maghemit (Buchwald, V. F. & Clarke, R. S. 1989, *American Mineralogist* 74, 656–667). Abschnittsüberschrift und Tabellenzeile „Magnetit-Mikrodomänen in meteoritischem Eisen [R]“ danach ausrichten.
    - Für die Kamacit-Angabe „Ms = 1.715 kA/m“ eine Quelle nachtragen (etwa Dunlop & Özdemir 1997) oder schreiben „etwa wie reines Eisen (≈ 1,7 MA/m)“.
15. **Optional, Grenze für Anwendungen:** Uran, Thorium und Kalium sind lithophil und kommen im Metall von Eisenmeteoriten nur in Spuren vor, angereichert allenfalls in Silikat- und Phosphateinschlüssen. Ein Satz mit Primärbeleg (Analysen von U/Th in Eisenmeteoriten, z. B. aus Goldstein et al. 2009 oder einer Spurenelementstudie) wäre hilfreich, in diesem Lauf nicht gesucht. Ohne Beleg weglassen.

**KUE-SCI-0174-2026-DE (Radiogene Wärme):**

16. Satz zum Anteil radiogener Wärme ergänzen, z. B. in §I: „Nach Geoneutrino-Messungen stammt etwa die Hälfte (KamLAND: Gando et al. 2011, *Nature Geoscience* 4, 647, DOI 10.1038/ngeo1205; Gesamtwärmefluss 44,2 ± 1,0 TW) bis rund vier Fünftel (Borexino: Agostini et al. 2020, *Phys. Rev. D* 101, 012009, 38,2 +13,6/−12,7 TW einschließlich ⁴⁰K) des Wärmeflusses der Erde aus radioaktivem Zerfall; der Rest ist Ursprungswärme.“ [R], `forschung`, Prüfstand `original` (Abstracts gelesen).
17. Monazit-Gehalt: WNA (Information Library, aktualisiert 29.04.2024) nennt 5–12 % Thorium (typisch etwa 7 %). Bei einer Angabe in ThO₂ die Bezugsgröße kennzeichnen.

Versionssprung und Revisionsvermerk nach den Regeln von kueper.com. Bei KUE-SCI-0059 v1.1 im Revisionsvermerk beide Requests nennen (KUE-REQ-20261029-001, KUE-REQ-20261029-001 (Ergänzung 2026-11-30)). Herkunftsebene und Prüfstand je Quelle nachtragen (ECO-ARC-0036).

### Begründung

KUE-SCI-0059 ist die kanonische Realgrundlage, auf die OTA-SCI-0059 nach ECO-ARC-0038 §3a gekürzt werden soll. Solange KUE dieselben Fehler trägt (Entstehung aus der „Schmelze“, Ugarit-Nachweis, unbelegte Magnetit-Aussagen, fehlende Textgrundlage für ²⁶Al/⁶⁰Fe), kann OTA nicht darauf verweisen, ohne die Fehler weiterzugeben. Der Erdwärme-Anteil fehlt in KUE-SCI-0174, obwohl OTA ihn verwendet.

### Betroffene Repositories

- `kueper.com` (Ziel: KUE-SCI-0059, KUE-SCI-0174)
- `overtime-archive.org`: OTA-SCI-0059 wird nach dem Merge gekürzt (OTA-REQ-20261130-002 B); bei Magnetit hängen OTA-TEC-0035, OTA-SCI-0119 und OTA-TEC-0123 daran (Entscheidung Thomas, dort C.1).

### Erwartetes Ergebnis

KUE-SCI-0059 v1.1 in `main` mit den Punkten aus KUE-REQ-20261029-001 und diesem Request; KUE-SCI-0174 um den Erdwärme-Anteil ergänzt. Danach kann OTA-REQ-20261130-002 B (ohne B.3, die Entscheidung von Thomas abwarten) umgesetzt werden.

### Hinweise

Kurze Paraphrasen, keine langen Zitate. Funde aus 2025/2026 nur mit am Paper geprüfter Bibliographie übernehmen; bis dahin als [H] mit Prüfstand `sekundaer` kennzeichnen. Belege im Prüfbericht.

## Rückfrage

Claude-Status: entschieden – Thomas-Entscheidung 02.12.2026 (Ökosystem-Kreislauf, 30.11.2026). Das Dokument hat Status „Kanonisch“; nach ECO-ARC-0037 §4 ändert die Begutachtung es nicht selbst, und vergleichbare Requests (z. B. KUE-REQ-20261104-001) wurden erst nach deiner Freigabe umgesetzt. Frage: KUE-SCI-0059: Die Korrekturen aus „Gewünschte Änderung“ (u. a. IIIAB statt IIAB als häufigste Gruppe, Abkühlraten je nach Gruppe, Mörigen-Nachweis über die Zusammensetzung) so übernehmen? Ganz, teilweise (welche Punkte) oder nicht?

## Erledigt

Status: done
Erledigt: 2026-12-02 (Claude, mit Thomas)

## Umgesetzt

Thomas-Entscheidung 02.12.2026: Realkorrekturen in kanonischen KUE-Dokumenten setzt Claude selbst um (claude-laeufe.md, KUE-Grundsatzregeln). Quellen am 2026-12-02 selbst geprüft (Prüfstand je Quelle im Literaturverzeichnis).

- KUE-SCI-0059 v1.1 (`src/content/kue/sci/kue-sci-0059-2026-de.md`): Pkt. 1–14 umgesetzt – IIIAB häufigste Gruppe (Anteile nach Scott, Tab. I), Abkühlraten je Gruppe (IVA 19–3400 K/Myr, Rasmussen et al. 1995), makroskopisches Widmanstätten-Kriterium, Mörigen (Hofmann et al. 2023, Zusammensetzung, 900–800 v. Chr.), Villena [H] (Rovira-Llorens et al. 2023, TP 80(2) e19), Ugarit als einzelne Axt mit Ni/Co (Jambon 2017) samt Umm el-Marra und Shang, Tutanchamun (Matsui et al. 2022), Neufunde Griechenland, Polen, Sanxingdui [H], neuer §1.3 (²⁶Al/⁶⁰Fe, Tang & Dauphas 2012, Cook et al. 2021, Kruijer et al. 2014), Abschnitt III neu ausgerichtet (Tetrataenit nach Einsle et al. 2018 und Bryson et al. 2015, Magnetit nach Buchwald & Clarke 1989, Kamacit-Ms ≈ 1,7 MA/m), Tabelle IV bereinigt (Magnetfeldanomalien-Zeile gestrichen), Herkunftsebene/Prüfstand nach ECO-ARC-0036. Revisionsvermerk neu angelegt.
- Pkt. 15 (U/Th im Meteoritenmetall, optional): ohne Primärbeleg nicht aufgenommen.
- KUE-SCI-0174 v0.4 (`src/content/kue/sci/kue-sci-0174-2026-de.md`): Pkt. 16 (Anteil radiogener Erdwärme nach KamLAND/Borexino) und Pkt. 17 (Monazit nach WNA; die WNA-Seite vom 23.10.2026 nennt bis etwa 12 % Thoriumphosphat, im Mittel 6–7 % – Bezugsgröße so übernommen, nicht die im Request genannten „5–12 % Thorium“).
- Offene Prüfpunkte im Dokument: Sanxingdui-Primärbeleg, Band/Seiten zu Jambon 2017 und Matsui 2022.

Folge in OTA: Nach dem Merge kann `overtime-archive.org` OTA-REQ-20261130-002 Punkt B (ohne B.3) umgesetzt werden; der Request wartet ausdrücklich auf KUE-SCI-0059 v1.1 in `kueper.com/main`.
