"""Tagesplan für den Prüfungsjahrgang 2027 in Sachsen-Anhalt."""
from datetime import date, timedelta
from zoneinfo import ZoneInfo
from datetime import datetime

import streamlit as st

START = date(2026, 12, 7)
EXAM = date(2027, 5, 5)
DAYS = ("Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag")
# Die vier Arbeitsaufträge gehören zu Montag, Dienstag, Donnerstag und Samstag.
WEEKS = [
    ("Standort bestimmen",
     "2.9 Abstand Punkt–Gerade. Löse eine unbekannte Aufgabe ohne Grafik. Skizziere P, g und F. Prüfe deinen Fußpunkt durch Punktprobe und Skalarprodukt.",
     "1.21 Bestimmtes Integral. Berechne zwei Integrale von Hand. Schreibe F(oben) − F(unten) vollständig hin und kontrolliere durch Ableiten.",
     "3.3 Bedingte Wahrscheinlichkeit. Beschrifte bei einer Aufgabe vor jeder Rechnung die Bezugsgruppe. Berechne auch die vertauschte Bedingung.",
     "Bearbeite drei neue Kurzaufgaben, je eine pro Gebiet. Nutze 30 Minuten ohne Lösungen und 15 Minuten für die Auswertung. Notiere Ansatz, verlorene BE und Zeit."),
    ("Abstände im Raum",
     "2.8 Punkt–Ebene. Berechne einen Abstand mit der Lotgeraden und mit der Abstandsformel. Prüfe, dass F die Ebene erfüllt.",
     "2.9 Punkt–Gerade. Bestimme Q(t), löse die Orthogonalitätsbedingung und berechne erst danach die Länge. Kontrolliere an der 3D-Skizze.",
     "2.10 Gerade–Gerade. Vergleiche einen windschiefen und einen parallelen Fall im Einzeltraining. Begründe jeweils die Wahl der Lotrichtung.",
     "Transfer „Kürzester Anschluss an eine Leitung“. Löse auch den Fall eines begrenzten Abschnitts. Erkläre, wann du einen Endpunkt brauchst."),
    ("Integrale auffrischen",
     "1.19 Stammfunktionen. Integriere drei Terme einschließlich eines mit negativem Vorfaktor. Prüfe jeden durch Ableiten.",
     "1.23 Flächeninhalte. Zeichne einen Graphen mit Vorzeichenwechsel. Bestimme Nullstelle, Integral und Flächeninhalt getrennt.",
     "Kurze Wiederholung. Zeichne aus dem Kopf zwei Flächenstücke, deren orientiertes Integral null ist. Beschrifte beide Vorzeichen.",
     "1.24 Bestand. Löse eine Aufgabe mit Anfangsbestand und Rate. Prüfe Einheit und Zeitpunkt des Maximums am Graphen."),
    ("Geraden und Ebenen",
     "2.2 Geraden. Stelle eine Gerade aus zwei Punkten auf. Zeige durch Umparametrisieren eine zweite Gleichung derselben Geraden.",
     "2.3 Ebenen. Stelle aus drei Punkten Parameter- und Koordinatenform auf. Setze alle drei Punkte zur Kontrolle ein.",
     "Kurzaufgabe. Erfinde zwei parallele Ebenen und erkläre anhand ihrer Gleichungen, warum sie verschieden sind.",
     "2.4 Lage Gerade–Gerade im Einzeltraining. Bearbeite zwei unbekannte Fälle. Prüfe Parallelität und gemeinsame Punkte getrennt."),
    ("Änderungsraten und Ableitungen",
     "1.3 und 1.4. Berechne Sekantensteigung und lineare Näherung. Zeichne in einer Skizze ein, welchen Quotienten du bildest.",
     "1.5 bis 1.8. Leite eine Summe, ein Produkt und eine verkettete Funktion ab. Markiere innere Funktion und innere Ableitung.",
     "1.9. Leite je einen Term mit Exponentialfunktion, Logarithmus und Trigonometrie ab. Notiere Definitionsbereiche.",
     "1.13 Vertiefung. Finde alle Tangenten durch den vorgegebenen Punkt. Prüfe Steigung und Punktlage für beide Lösungen."),
    ("Wahrscheinlichkeit und Bezugsgruppen",
     "3.1 und 3.2. Übersetze Schnitt, Vereinigung und Gegenereignis in eine Vierfeldertafel. Kontrolliere alle Randsummen.",
     "Zeichne zu denselben Daten zwei Bäume mit vertauschter Reihenfolge. Berechne einen gemeinsamen Pfad auf beiden Wegen.",
     "3.3. Prüfe an zwei Beispielen die Unabhängigkeit über P(A∩B)=P(A)P(B). Notiere die Entscheidung als Satz.",
     "Transfer „Ein Warnsignal beurteilen“. Verdecke die Lösung. Erkläre die geänderte Verlässlichkeit zuerst mit absoluten Häufigkeiten."),
    ("Kurvendiskussion und graphisches Ableiten",
     "1.10 und 1.11. Ermittle Extrem- und Wendestellen. Sichere jede Klassifikation durch Vorzeichenwechsel oder Ableitungskriterium.",
     "1.14. Skizziere f′ allein aus dem Verlauf von f. Kennzeichne Nullstellen, Vorzeichen und einen Extrempunkt von f′.",
     "1.12 und 1.15. Führe eine kurze Kurvendiskussion und einen Newton-Schritt durch. Prüfe das Ergebnis durch Einsetzen.",
     "Transfer „Entwurf eines Höhenprofils“. Entscheide, ob die mittlere Steigung als Nachweis genügt. Begründe deine Antwort mit der steilsten Stelle."),
    ("Schnittmengen und Winkel",
     "2.5 Gerade–Ebene. Löse je einen Fall mit eindeutigem Schnitt und einen ohne eindeutigen Schnitt. Deute das Einsetzergebnis.",
     "2.6 Ebene–Ebene. Stelle eine Schnittgerade auf. Prüfe Stützpunkt und Richtung in beiden Ebenengleichungen.",
     "2.7 Winkel. Vergleiche Gerade–Gerade, Ebene–Ebene und Gerade–Ebene. Zeichne die Vektoren ein, deren Winkel du berechnest.",
     "Transfer „Schatten auf einer begrenzten Wand“. Prüfe Strahlrichtung und Wandgrenzen. Wiederhole eine Variante mit anderen Daten."),
    ("Binomialmodell",
     "3.4 Zufallsgrößen. Stelle eine Verteilung auf und berechne Erwartungswert und Varianz. Deute beide im Kontext.",
     "3.5. Leite den Binomialterm für genau zwei Treffer her. Erkläre den Binomialkoeffizienten ohne Formel.",
     "3.6 und 3.7. Übersetze mindestens, höchstens und mehr als zuerst in Ungleichungen. Prüfe die Summengrenzen am Histogramm.",
     "Transfer „Zwei Prüfregeln für eine Lieferung“. Bestimme den kleinsten Stichprobenumfang. Prüfe auch den um eins kleineren Wert."),
    ("Funktionsscharen und Optimierung",
     "1.16. Bestimme unbekannte Koeffizienten aus Punkt und Steigung. Setze sie in alle ursprünglichen Bedingungen ein.",
     "1.17. Ermittle die Extrempunkte einer Schar. Eliminiere den Parameter und prüfe einen Punkt der Ortskurve.",
     "1.18. Zeichne ein Extremwertproblem, definiere Variable und zulässiges Intervall. Vergleiche innere Stelle und Randwerte.",
     "Transfer „Durchfahrt unter einem Torbogen“. Bestimme den maximalen seitlichen Versatz. Erkläre, welche Ecke zuerst den Bogen berührt."),
    ("Kreise und Tangenten",
     "2.11 und 2.12. Bestimme Mittelpunkt und Radius. Klassifiziere eine Gerade durch die Anzahl ihrer Schnittpunkte.",
     "2.13. Untersuche die Lage zweier Kreise mit Mittelpunktabstand und Radien. Zeichne auch einen Fall mit innerer Berührung.",
     "2.14. Berechne eine Kreistangente und kontrolliere die Orthogonalität zum Radius am Berührpunkt.",
     "Weitere Übungen: Bearbeite einen Kreisfall ohne vorgegebene Methode. Ändere einen Parameter, sodass aus zwei Schnittpunkten einer wird."),
    ("Integralverfahren und Anwendungen",
     "1.20. Integriere eine linear verkettete Funktion und prüfe den inneren Faktor durch Ableiten.",
     "1.22 und 1.23. Bestimme aus dem Integranden, wo die Integralfunktion steigt. Berechne separat den geometrischen Flächeninhalt.",
     "1.25. Skizziere einen Rotationskörper und einen Querschnitt. Erkläre, warum der Radius im Volumenintegral quadriert wird.",
     "Transfer „Regenbecken dimensionieren“. Berechne die Mindestkapazität. Begründe mit der Rate, warum Anfangs- und Endbestand allein täuschen können."),
    ("Normalverteilung und Statistik",
     "3.8 und 3.9. Zeichne Erwartungswert, Standardabweichung und Intervallgrenzen ein. Standardisiere beide Grenzen.",
     "3.10. Vergleiche zwei Stichprobenumfänge. Sage vor der Simulation voraus, wie sich die Streuung des Anteils verändert.",
     "3.11 und 3.12. Schreibe zu je einem Prognose- und Konfidenzintervall, welche Größe bekannt und welche gesucht ist.",
     "Löse eine Original-Teilaufgabe von 2023 zu Stochastik. Zeichne die Bezugsgruppe ein und bewerte die letzte Aussage mit Zahlen."),
    ("Diagnose unter Zeitdruck",
     "Bearbeite drei bisher ungesehene hilfsmittelfreie Analysis-Teilaufgaben aus 2023. Markiere die Stelle, an der du am längsten überlegt hast.",
     "Bearbeite zwei Geometrie-Teilaufgaben aus 2023. Decke die Themenüberschrift ab. Begründe deinen Ansatz vor der Rechnung.",
     "Bearbeite zwei Stochastik-Teilaufgaben aus 2023. Notiere vorab Ereignis, Modell und Annahmen.",
     "Rechne den schwächsten Aufgabenblock dieser Woche erneut. Vergleiche BE und Zeit mit Woche 1. Plane die zwei häufigsten Fehler für die nächsten Freitage ein."),
    ("Unbekannte Ansätze und Beweise",
     "1.17 Funktionsschar. Wähle eine Behauptung über alle Parameter. Notiere, warum ein einziges Zahlenbeispiel keinen allgemeinen Beweis liefert.",
     "Transfer „Eine Pyramide in zwei gleich große Volumina teilen“. Skizziere den Schnitt und leite den linearen und kubischen Skalierungsfaktor her.",
     "Transfer „Auszahlen oder weiterspielen?“. Berechne Erwartungswert und Varianz und formuliere eine Entscheidung unter einer genannten Zielsetzung.",
     "Bearbeite aus 2024 Teil 2 je eine Begründungsaufgabe aus zwei Gebieten. Schreibe vollständige Begründungen und prüfe sie am Erwartungshorizont."),
    ("Aufgaben aus mehreren Schritten",
     "Bearbeite einen zusammenhängenden Analysisblock aus 2024. Verwende ein Zwischenergebnis bewusst in der nächsten Teilaufgabe.",
     "Bearbeite die Ebenenschar aus 2024 Teil 2. Prüfe zuerst einen gemeinsamen Punkt und erkläre anschließend die Rolle des Parameters.",
     "Bearbeite die Aufgabe zu bedingten Wahrscheinlichkeiten aus 2024. Übersetze die Behauptung vor dem Rechnen in Symbole.",
     "Löse eine neue App-Transferaufgabe aus deinem schwächsten Gebiet ohne Hinweise. Vergleiche, welche Entscheidungen du in der Originalaufgabe selbst treffen musstest."),
    ("Eigene Schwachstellen schließen",
     "Wähle die beiden Analysisfehler mit den größten BE-Verlusten. Rechne dieselben Schritte an frischen Zahlen und prüfe durch Ableiten oder Einsetzen.",
     "Wähle zwei Geometriefehler. Zeichne je eine Skizze und löse dieselbe Frage mit einem zweiten Ansatz.",
     "Wähle zwei Stochastikfehler. Schreibe eine Gegenbehauptung und entscheide, welche Daten sie widerlegen.",
     "Stelle dir einen gemischten 45-Minuten-Test aus ungesehenen Restaufgaben von 2023/24 zusammen. Werte nach BE aus und notiere ausgelassene Begründungen."),
    ("Generalprobe 1",
     "Übe einen kurzen hilfsmittelfreien Block. Wechsle nach spätestens fünf Minuten ohne Ansatz die Aufgabe und kehre am Ende zurück.",
     "Wiederhole drei konkrete Bedienwege an deinem zugelassenen Rechner: Gleichung lösen, Binomialwahrscheinlichkeit und Normalverteilung.",
     "Bereite Originalprüfung 2025, Schreibzeug, Hilfsmittel und Uhr vor. Wiederhole je eine bekannte Methode pro Gebiet kurz aus dem Kopf.",
     "Schreibe die bisher zurückgelegte Originalprüfung 2025 in einer Sitzung. Übernimm Auswahl, Zeit und Hilfsmittelwechsel vom Prüfungsbogen. Protokolliere Abgabezeiten."),
    ("Auswertung und gezielte Reparatur",
     "Korrigiere Probe 2025 mit Bewertungshinweisen. Notiere je Teilaufgabe erreichte und mögliche BE und markiere den ersten fehlerhaften Schritt.",
     "Rechne die teuerste Geometrie- oder Analysisaufgabe der Probe ohne Lösung neu. Schreibe zu jeder Umformung den Grund.",
     "Rechne die teuerste Stochastikaufgabe neu. Begründe die Modellwahl und kontrolliere Rundung, Einheit und die Antwort im Kontext.",
     "Löse zwei unbekannte Varianten zu deinen Verluststellen. Prüfe beide mit derselben Strenge wie die Probe. Halte fest, welcher Fehler erneut auftrat."),
    ("Generalprobe 2",
     "Wiederhole zwei schwache Aufgabenarten ohne Themenhinweis. Brich nach 35 Minuten ab und notiere die nächste sinnvolle Rechenzeile.",
     "Bearbeite drei kurze Begründungen aus verschiedenen Gebieten. Markiere jeweils Voraussetzung, Rechnung und Folgerung.",
     "Lege die unbenutzte Originalprüfung 2026 bereit. Gehe deine persönliche Reihenfolge, Zeitkontrolle und die erlaubten Hilfsmittel durch.",
     "Schreibe die Originalprüfung 2026 unter ihren vollständigen Zeit- und Auswahlvorgaben. Schaue Lösungen erst nach der Abgabe an."),
    ("Letzte gezielte Wiederholung",
     "Werte Probe 2026 nach BE aus. Vergleiche beide Proben je Gebiet. Rechne die zwei größten vermeidbaren Punktverluste nach.",
     "Rechne einen Lotfuß, eine Integralbilanz und eine bedingte Wahrscheinlichkeit ohne Hilfe. Prüfe jeden Wert unabhängig.",
     "Wiederhole die zwei hartnäckigsten Fehlertypen mit neuen Aufgaben. Notiere pro Typ eine Prüffrage für die Klausur.",
     "Bearbeite 30 Minuten gemischte Kurzaufgaben. Gehe zum Schluss deine persönliche Fehlerliste und dein Material für die Prüfung durch."),
    ("Prüfungswoche",
     "Bearbeite je eine vertraute kurze Aufgabe zu Analysis, Geometrie und Stochastik. Kontrolliere nur Ansatz, Rechenweg und Einheiten.",
     "Gehe für 15 Minuten deine drei persönlichen Prüffragen durch. Lege Rechner, Schreibzeug und zugelassene Hilfsmittel bereit.", "", ""),
]


def day_entry(day):
    week, weekday = divmod((day-START).days,7)
    if day == EXAM:
        return "Prüfung", "Lies die Arbeitsaufträge vollständig. Markiere Operatoren und reserviere am Ende Zeit für Plausibilität, Einheiten und fehlende Antworten."
    if weekday in (0,1,3,5):
        slot = (0,1,3,5).index(weekday)
        duration = "45–60 min" if weekday==5 else "35–45 min"
        if week in (2,3) or week==21:
            duration = "15–25 min"
        if week in (17,19) and weekday==5:
            duration = "Prüfungsdauer laut Bogen"
        return duration,WEEKS[week][slot+1]
    if weekday==2:
        return "10 min", "Wiederhole den schwierigsten Schritt vom Montag aus dem Kopf. Schreibe die Gleichung oder Skizze auf und vergleiche erst danach."
    if weekday==4:
        return "10 min", "Öffne den Fehler-Tracker. Löse eine markierte Teilaufgabe der Woche ohne Musterlösung und notiere, woran du den Ansatz erkennst."
    return "Frei / Puffer", "Erholung. Falls eine Einheit ausgefallen ist, kannst du sie hier nachholen."


def show():
    st.title("Dein Tagesplan bis zum Mathe-Abitur")
    st.write("7. Dezember 2026 bis 5. Mai 2027 · vier Lerneinheiten pro Woche, zwei kurze Wiederholungen und ein freier Tag. Halte die Originalprüfungen 2025 und 2026 bis zu den beiden Generalproben ungesehen.")
    st.markdown("**So nutzt du eine normale Einheit:** 5 Minuten Vorwissen aus dem Kopf, 25 Minuten auf Papier ohne Lösung, 10 Minuten vergleichen. Trage den ersten falschen Schritt und die verlorenen BE ein.")
    today = datetime.now(ZoneInfo("Europe/Berlin")).date()
    selected = st.date_input("Lerntag auswählen",min_value=START,max_value=EXAM,value=max(START,min(today,EXAM)),format="DD.MM.YYYY")
    if selected:
        duration,work=day_entry(selected)
        st.subheader(f"{DAYS[selected.weekday()]}, {selected:%d.%m.%Y} · {duration}")
        st.write(work)
    for i, block in enumerate(WEEKS):
        monday=START+timedelta(weeks=i)
        with st.expander(f"Woche {i+1} · {monday:%d.%m.} · {block[0]}"):
            for offset in range(7):
                day=monday+timedelta(days=offset)
                if day>EXAM:
                    break
                duration,work=day_entry(day)
                st.markdown(f"**{DAYS[offset]}, {day:%d.%m.} · {duration}**  \n{work}")
    st.markdown("**Kontrolle nach den Generalproben:** Trage erreichte und mögliche BE pro Gebiet ein und verwende die Notentabelle des jeweiligen Jahrgangs. Wenn du das Ziel verfehlst, ersetze die nächste Wiederholung durch eine neue Aufgabe zum größten Punktverlust.")
