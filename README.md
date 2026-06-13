EKG App

Eine Streamlit-App zur Visualisierung und Auswertung von EKG-Daten. Die App ermöglicht die Auswahl von Versuchspersonen, zeigt deren EKG-Signal mit markierten Peaks an und berechnet die durchschnittliche sowie maximale Herzfrequenz.

![alt text](data/pictures/EKG_App.png)
![alt text](data/pictures/EKG.png)

Funktionen

Auswahl der Versuchsperson mit Bild und Personendaten
EKG-Plot mit automatisch erkannten Peaks
Anzeige der maximalen und durchschnittlichen Herzfrequenz in BPM


Installation und Start

Voraussetzungen: uv und Git müssen installiert sein. Im Terminal vom Ordner, wo das Projekt abgelegt werden soll:

1. Repository klonen 

git clone https://github.com/Wenzelelele/programmieren_2_aufgabe_2.git

2. In den Projektordner wechseln

cd programmieren_2_aufgabe_2

3. Abhängigkeiten installieren

uv sync

4. App starten

uv run streamlit run main.py

Die App öffnet sich automatisch im Browser.