
Programmieren 2 – Aufgabe 2-4
Dieses Repository enthält die Abgabe zur Aufgabe „Interaktiver Plot" aus der Programmierübung II.
Ziel des Projekts ist es, Aktivitätsdaten mit pandas einzulesen und aufzubereiten. Anschließend wird eine Powerkurve berechnet und mit plotly interaktiv visualisiert.
In der App wird aktuell folgender Datensatz verwendet:

Aktivitätsdaten aus einer CSV-Datei (activity.csv)

**"Ziel der Aufgabe"**
Die Aufgabe besteht darin, eine Powerkurve aus Aktivitätsdaten zu berechnen und interaktiv darzustellen.
Das Skript soll:

Aktivitätsdaten aus activity.csv einlesen
eine Zeitachse in Sekunden und Minuten berechnen
für jede mögliche Fenstergröße die maximale mittlere Leistung berechnen
die Powerkurve als interaktiven Plot darstellen

Voraussetzungen
Um das Projekt auszuführen, werden folgende Programme benötigt:

Python 3.11 oder neuer
Git
uv

Ob Python installiert ist, kann mit folgendem Befehl geprüft werden:
bashpython -V
Ob uv installiert ist, kann mit folgendem Befehl geprüft werden:
bashuv --version
Falls uv noch nicht installiert ist, kann es über den offiziellen Installer installiert werden:
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
Projekt klonen
Das Repository kann mit Git heruntergeladen werden:
bashgit clone https://github.com/<nutzername>/<reponame>.git
Danach in den Projektordner wechseln:
bashcd <reponame>
Projekt mit uv installieren
Das Projekt wird mit uv verwaltet.
Alle benötigten Pakete stehen in der Projektkonfiguration pyproject.toml und werden mit folgendem Befehl installiert:
bashuv init
Dabei wird automatisch eine virtuelle Umgebung erstellt und alle Abhängigkeiten werden installiert.
Wichtig ist, dass die Datei uv.lock im Repository vorhanden ist. Dadurch können andere Personen das Projekt mit denselben Paketversionen installieren.
Benötigte Python-Pakete
Für das Projekt werden folgende Pakete verwendet:

pandas zum Einlesen und Verarbeiten der Daten
numpy für numerische Berechnungen
plotly zum Erstellen interaktiver Grafiken

Projektstruktur
text<reponame>/
├── data/
│   └── activities/
│       └── activity.csv
├── read_data.py
├── pyproject.toml
├── uv.lock
├── README.md
└── screenshot.png
Wichtige Dateien
data/activities/activity.csv
Diese Datei enthält die Aktivitätsdaten.
Für die Aufgabe ist vor allem folgende Spalte relevant:

PowerOriginal – enthält die Leistungswerte in Watt

Aus der Zeilenanzahl wird eine fortlaufende Zeitachse in Sekunden berechnet.
read_data.py
Diese Datei enthält alle Funktionen zur Datenverarbeitung und Visualisierung.
Darin befinden sich Funktionen zum:

Einlesen der Aktivitätsdaten und Berechnen der Zeitachse (read_data)
Berechnen der maximalen mittleren Leistung für ein gegebenes Zeitfenster (find_best_power)
Erzeugen einer Liste aller möglichen Fenstergrößen (window_list)
Berechnen der vollständigen Powerkurve über alle Fenstergrößen (find_all_windows)
Erstellen des interaktiven Plotly-Diagramms (make_power_plot)

Skript ausführen
Das Skript kann über VS Code ausgeführt werden.
Der Plot öffnet sich anschließend automatisch im Browser.
**"Aktuelle Funktionen"**
Das Skript kann aktuell:

Aktivitätsdaten einlesen
eine Zeitachse in Sekunden und Minuten berechnen
für jede Fenstergröße (1 Sekunde bis zur Gesamtlänge der Aktivität) die maximale mittlere Leistung berechnen
die Powerkurve als interaktives Plotly-Diagramm darstellen

Screenshot
Die Datei screenshot.png zeigt einen Screenshot des erzeugten Plots.
Bild anzeigen![alt text](data/pictures/Power_Curve.png)
Ergebnis
Das Ergebnis ist eine interaktive Powerkurve, die für jede Dauer das beste erreichbare mittlere Leistungsniveau aus den Aktivitätsdaten anzeigt.
Die Kurve gibt einen Überblick über die Leistungsfähigkeit während der Aktivität – kurze Spitzenleistungen sind für kleine Zeitfenster sichtbar, während längere Fenster die Ausdauerleistung widerspiegeln.
Abgabe
Für die Abgabe wird das öffentliche GitHub-Repository in Sakai verlinkt.
Vor der Abgabe sollten folgende Punkte geprüft werden:

Das Skript startet ohne Fehlermeldung.
Die Datei activity.csv liegt im richtigen Ordner.
pyproject.toml enthält keine Merge-Konflikt-Markierungen.
uv.lock ist vorhanden.
.gitignore ist vorhanden.
README.md ist vollständig.
screenshot.png ist vorhanden.
Der finale Commit liegt im main-Branch.

Der finale Commit soll mit folgender Nachricht erstellt werden:
bashgit commit -m "Abgabe: Interaktiver Plot"