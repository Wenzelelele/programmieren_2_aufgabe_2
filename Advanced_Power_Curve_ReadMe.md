
Programmieren 2 – Aufgabe 2-4
Dieses Repository enthält die Abgabe zur Aufgabe „Interaktiver Plot" aus der Programmierübung II.
Ziel des Projekts ist es, Aktivitätsdaten mit pandas einzulesen und aufzubereiten. Anschließend wird eine Powerkurve berechnet und mit plotly visualisiert.

Um das Projekt auszuführen, werden folgende Programme benötigt:

Python 3.11 oder neuer
Git
uv

Ob Python installiert ist, kann mit folgendem Befehl geprüft werden:
bashpython -V
Ob uv installiert ist, kann mit folgendem Befehl geprüft werden:
bashuv --version
Falls uv noch nicht installiert ist, kann es über den offiziellen Installer installiert werden.

# Windows (PowerShell)
Projekt klonen
Das Repository kann mit Git heruntergeladen werden:
bashgit clone https://github.com/<Wenzelelele>/<programmieren_2_aufgabe_2>.git
Danach in den Projektordner wechseln.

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


Die Datei enthält alle Funktionen zur Datenverarbeitung und Visualisierung.
Darin befinden sich Funktionen zum:

Einlesen der Aktivitätsdaten und Berechnen der Zeitachse (read_data)
Berechnen der maximalen mittleren Leistung für ein gegebenes Zeitfenster (find_best_power)
Erzeugen einer Liste aller möglichen Fenstergrößen (window_list)
Berechnen der vollständigen Powerkurve über alle Fenstergrößen (find_all_windows)
Erstellen des interaktiven Plotly-Diagramms (make_power_plot)

Das Skript kann über VS Code ausgeführt werden.
Der Plot öffnet sich anschließend automatisch im Browser.


![alt text](data/pictures/Power_Curve.png)


