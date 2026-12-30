# Das Internet jenseits der Erde – Kommunikationsinfrastruktur für den Mond

Erstfassung/letzte Überarbeitung: 2026-12-30 · Version 0.1.0 · KUEPERCOM-Arbeitsentwurf, nicht veröffentlicht.

Ein Satellitennetz ist für eine dauerhafte Mondwirtschaft so wichtig wie Straßen und Stromleitungen. SpaceX beantragte laut [Reuters](https://www.reuters.com/business/media-telecom/spacex-seeks-us-approval-lunarlink-moon-network-2026-12-29/) Ende Dezember 2026 ein Netz aus 605 Satelliten. Das ist eine Planung; Finanzierung, Starts und Genehmigung bleiben offen. Europas [Moonlight](https://resilience.esa.int/moon-projects/moonlight) soll Kommunikation und Navigation vor allem am Südpol bereitstellen. [LunaNet](https://www.nasa.gov/directorates/somd/space-communications-navigation-program/lunanet-interoperability-specification/) beschreibt dafür gemeinsame Schnittstellen; China's Queqiao-2 ist der bereits missionsbezogen erprobte Relais-Ansatz.

![Schematische eigene Illustration](../../figures/cislunar-comms/communication-architecture.svg)

## Warum der Mond ein lokales Internet braucht

Bei mittleren 384.400 km und c = 299.792,458 km/s braucht die Information schon auf einem idealisierten direkten Pfad rund 1,28 s je Richtung. Zusätzliche Wege und Verarbeitung erhöhen die Latenz gegenüber dem jeweils konkreten direkten Pfad. Für lebenswichtige Steuerung einer Basis ist ein lokaler Rechner deshalb ein anderer Dienst als eine Erdanbindung. Ein Rover am Südpol kann zudem von Gelände und Sichtlinien abhängig sein. Lokale Netze, redundante Relais, PNT, Energie und Zwischenspeicherung bilden zusammen eine Infrastruktur.

## Forschungsfragen

Welche Abdeckung lässt sich mit welchen Kontaktfenstern erreichen? Wieviel lokale Steuerung und Datenspeicherung ist bei einem Ausfall nötig? Wie lassen sich konkurrierende Anbieter interoperabel verbinden und kritische Daten priorisieren? Wie misst man Verfügbarkeit, ohne geplante Dienste mit realen Leistungen zu verwechseln?

[Quellenregister und Evidenzgrenzen](https://github.com/thomaspeterkueper/kueper-knowledge-graph/blob/research/2026-12-30-cislunar-comms/docs/research/KG-CISLUNAR-COMMS-20261230.md). Vor Veröffentlichung FCC-Anlagen, KUE-Dokumentvertrag, Signatur und vorhandene Grundlagen abgleichen; keine neue kanonische Dokument-ID. Illustration eigens für diesen Entwurf erstellt, nicht maßstabsgetreu.
