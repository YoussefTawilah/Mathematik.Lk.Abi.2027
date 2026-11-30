# Mathe-LK Sachsen-Anhalt · Abitur 2027

## Analysis und Stochastik

Wähle in „Themengebiet oder Training“ das Fachgebiet, im nächsten Feld den Kompetenzschwerpunkt und darunter die Teilkompetenz. Grundlage für die Kurse ist der Fachlehrplan Mathematik Gymnasium Sachsen-Anhalt (2022), erhöhtes Anforderungsniveau, Seiten 65–67 und 69–70. Die Kapitel „Grundlagen“, „Geraden und Ebenen“ und „Kreise“ sowie das bisherige Prüfungstraining gehören zur analytischen Geometrie. Die Grafiken nutzen ganzzahlige Skalen. Wahrscheinlichkeiten werden im Histogramm in Prozent dargestellt.

## Start unter Windows

1. ZIP-Datei im Explorer rechts anklicken und **Alle extrahieren** wählen.
2. Den entpackten Ordner öffnen und **Starten.bat** doppelt anklicken. Voraussetzung ist eine aktuelle 64-Bit-Python-Installation (getestete Python-Reihe 3.12). Der erste Start lädt Pakete aus dem Internet. Lass das Fenster beim Lernen geöffnet.
3. Die lokale Seite öffnet sich im Browser. Falls sie sich nicht öffnet, kopiere die im Fenster angezeigte Local URL in die Adresszeile. Zum Beenden das Startfenster schließen.
4. **Testen.bat** prüft Rechenwege, Diagrammdaten und Bedienablauf.

## Lernen

Über die Seitenleiste Themengebiet und Unterpunkt anwählen. Die 42 einzeln wählbaren Teilkompetenzen öffnen Übungen, Grundlagenerklärungen und aus den Aufgabenparametern gezeichnete Diagramme. Im schmalen Browserfenster zuerst die Seitenleiste oben links öffnen. Den Rechenweg auf Papier bearbeiten, die Lösung aufdecken und die BE vergleichen. Beim Wechsel zwischen den beiden Übungsbereichen bleibt die jeweilige Aufgabe innerhalb der Sitzung erhalten. Eine neue Aufgabe blendet die Lösung wieder aus. Kein Login oder API-Schlüssel erforderlich. Offline-Betrieb nach Installation. Ein WebGL-fähiger Browser wird für die 3D-Ansicht benötigt.

## Lehrplan und Prüfungen

Grundlage: Fachlehrplan Gymnasium Mathematik des Landes Sachsen-Anhalt, 1. August 2022, Abschnitt Analytische Geometrie, Klasse 10 sowie 11/12 (eAN). Die Kompetenzpunkte auf S. 55 (Klasse 10) und S. 68 (11/12, erhöhtes Niveau) sind in curriculum.py in ihrer Reihenfolge kurz zusammengefasst. Unterpunkte trennen kombinierte Tätigkeiten. Die Hesse-Normalenform ist den Gleichungen als grundlegender Wissensbestand zugeordnet. [Quelle](https://www.bildung-lsa.de/files/b45de329c361a40a2f0a7211902d5815/FLP_Mathe_Gym_010822_swd.pdf).

Beispiele aus den bereitgestellten Prüfungsteilen zur Einordnung:

| Jahr | Teil 1 | Teil 2, Aufgabe 2 |
|---|---|---|
| 2023 | Geraden durch Spiegelung an einer Ebene aufeinander abbilden | Ebene aus drei Körperpunkten, Winkel zur xy-Ebene |
| 2024 | Kantenlänge eines Würfels aus einer Oktaederfigur herleiten | Gleichen Abstand von Pyramidenflächen geometrisch erläutern |
| 2025 | Körper mit Rechtecken in parallelen Ebenen | Normalenvektor über orthogonale Richtungen begründen und Ebenenwinkel berechnen |
| 2026 | Gerade senkrecht zur Ebene, Punkt mit vorgegebenem Abstand bestimmen | Wasserskischanze räumlich modellieren, Normalenrichtung und Neigung untersuchen |

Die App erzeugt eigene Aufgaben mit eigenem Bewertungsvorschlag. Im Prüfungstraining gibt es je vier Aufgabenfamilien pro Modus. Bei jeder neuen Prüfungsaufgabe wechselt die Aufgabenfamilie. Nach vier Familien beginnt die Folge mit neu gezogenen Parametern erneut. Hilfsmittelfrei trainierst du mit 5 BE, mit Hilfsmitteln mit fünf zusammenhängenden Teilaufgaben und 20 BE. Die Prüfung selbst kombiniert mehrere Themen.

### Ergebnis des Aufgabenchecks

Die Themenübungen trainieren einzelne lehrplanbezogene Fertigkeiten. Das Prüfungstraining kombiniert auch Rückwärtsaufgaben, eine Begründung, eine Bereichsbedingung oder ein Modellurteil. Die Transferaufgaben zu gleichen Ebenenabständen greifen eine Denkweise aus 2024 Teil 2, Aufgabe 2d auf. Beim Tetraeder mit beweglichem Schnittpunkt wird wie 2025 Teil 2, Aufgabe 2d/e eine Schnittfigur mit einer Extremwertfrage verknüpft. Beim Dachmodell wird wie 2026 Teil 2, Aufgabe 2 zwischen mathematischem Objekt und begrenzter Fläche unterschieden. Die Kreisaufgaben orientieren sich am Lehrplan. Aus diesen vier Prüfungsjahrgängen wird keine Häufigkeitsprognose abgeleitet.

Der Generator vergleicht im Themenmodus eine neue Aufgabe mit der unmittelbar vorherigen. Im Prüfungstraining wechseln die vier Grundmuster je Modus, Zahlen und Raumlagen werden neu gewählt. Langfristig können Varianten erneut auftreten. Punkteangaben sind Lernvorschläge. Die 20-BE-Aufgaben sind eigenständige Trainingsblöcke und beanspruchen keine einheitliche Originalpunktzahl oder offizielle Bewertung.

Grafik und Lösung nutzen dieselben Koordinaten. Beim Schnitt zweier Ebenen wird die gezeichnete Schnittgerade jetzt am gemeinsamen Zentrum der gezeigten Ebenenausschnitte verankert. Die Punkt–Gerade-Spiegelung zeigt nach dem Aufdecken auch den berechneten Bildpunkt. Die Tests prüfen u. a. die Orthogonalität der gezeichneten Lote, die tatsächliche Lage des Durchstoßpunkts relativ zum Dachdreieck und das Flächenminimum des Schnittdreiecks aus seinen Eckpunkten. Sie prüfen strukturierte Beispiele und viele Varianten. Die sprachliche Qualität und der Schwierigkeitsgrad werden anhand der Vorlagen eingeschätzt.

## Manueller Start (Windows, im entpackten Ordner)

```cmd
py -3 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m streamlit run app.py --server.address localhost
.venv\Scripts\python -m pytest -q
```

Zum Testen bei laufender App ein zweites Fenster verwenden. Unter Linux/macOS entsprechen die Aufrufe python3 und .venv/bin/python.


## Fehler-Tracker

Nach „Lösung anzeigen“ kannst du eine Fehlerart und eine eigene Notiz speichern. Wähle in der Seitenleiste unter „Themengebiet oder Training“ den **Fehler-Tracker**. „Aufgabe erneut lösen“ öffnet genau die gespeicherte Variante mit verdeckter Lösung. Nach erfolgreicher Wiederholung kannst du sie als erledigt markieren. Aufgaben werden durch Thema, Modus und Zufallsstartwert identifiziert. Beim Windows-Start mit Starten.bat erfolgt die Speicherung pro Windows-Benutzer im persönlichen Ordner unter `.matheabi/lernen.sqlite3`. Sie bleibt beim Schließen des Browsers und beim Wechsel des App-Ordners erhalten. Eine individuelle Punktevergabe erfolgt beim Vergleich mit der Musterlösung.

## Optionale KI-Erklärtexte

Die vollständige App funktioniert nach der Erstinstallation offline. Wenn du einen zusätzlichen Textdienst nutzen möchtest, setze vor dem Start die Umgebungsvariablen MATHEABI_AI_URL (vollständiger Chat-Completions-Endpunkt eines kompatiblen Anbieters) und MATHEABI_AI_MODEL (dessen Modellname), bei Bedarf MATHEABI_AI_KEY. Der Button erscheint nur nach Aufdecken der Lösung. Er übermittelt das Thema und eine allgemeine Grundidee. Aufgabenparameter, Fehlernotizen und Lernstand gehören nicht zur Anfrage. Der Dienst liefert einen optionalen qualitativen Hinweis. SymPy bestimmt weiterhin alle mathematischen Ergebnisse. Für den externen Dienst gelten dessen Preise. Die Anbindung kann mit einem lokalen kompatiblen Modell verwendet werden. Ohne Dienst entfällt nur dieser zusätzliche Button.

## 3D-Ansicht bedienen

Mit gedrückter linker Maustaste im Koordinatensystem ziehen, um die Ansicht frei zu drehen. Das Mausrad zoomt. Der Button „Startansicht“ in der Grafik setzt die Kamera zurück. Kreisaufgaben starten in der drehbaren xy-Ebene und lassen sich über „Draufsicht (2D)“ von oben betrachten.


## Veröffentlichung in Streamlit Community Cloud

Lade die entpackten Projektdateien einschließlich des Ordners `orbit` in ein GitHub-Repository. Öffne https://share.streamlit.io, wähle „Create app“, dein Repository und den Einstiegspunkt `app.py`. Wähle bei Bedarf eine freie Subdomain und klicke „Deploy“. Prüfe die öffentliche Freigabe mit dem Link in einem privaten Browserfenster.

Online verwaltet die App für jede Streamlit-Sitzung eine eigene Fehlerliste. Beim Neuladen der Seite startet eine neue Liste. Die Einstellung `MATHEABI_LOCAL_TRACKER=1` gehört ausschließlich zum lokalen Einzelplatzstart über Starten.bat.
