import streamlit as st


def show():
    st.title("Lernplan bis zum Mathe-Abitur")
    st.write("Plane pro Woche vier Einheiten à 35–45 Minuten. In den letzten vier Wochen kommen längere Prüfungsblöcke dazu. Beginne bei Woche 1.")
    blocks = [
        ("Woche 1 · Standort bestimmen", "Bearbeite je eine unbekannte Aufgabe pro Fachgebiet ohne Hilfen. Notiere für jeden verlorenen Punkt, ob Ansatz, Rechnung oder Begründung gefehlt hat."),
        ("Woche 2 · Abstände", "Übe Punkt–Ebene, Punkt–Gerade und Gerade–Gerade an drei Tagen getrennt. Löse am vierten Tag „Kürzester Anschluss an eine Leitung“ und erkläre, wann der Lotfuß als Lösung ausscheidet."),
        ("Woche 3 · Integrale", "Wiederhole Stammfunktionen, bestimmtes Integral und Flächeninhalt. Berechne beim Thema „Rekonstruierter Bestand“ den Inhalt aus einer Rate und prüfe dein Vorzeichen anhand des Graphen."),
        ("Woche 4 · Stochastik", "Erstelle eine Vierfeldertafel und ein Baumdiagramm zu denselben Daten. Übe dann Binomialwahrscheinlichkeiten. Schließe mit „Ein Warnsignal beurteilen“ ab."),
        ("Woche 5 · Geraden, Ebenen und Kreise", "Bestimme Lagebeziehungen mit Punktprobe und Gleichungssystem. Übe Schnittwinkel und Kreistangenten. Bearbeite am vierten Tag eine Geometrieaufgabe mit unbekanntem Lagefall."),
        ("Woche 6 · Analysis verknüpfen", "Verbinde Ableitungsgraphen mit Extremstellen, untersuche eine Funktionenschar und übe ein Optimierungsproblem. Löse anschließend „Regenbecken dimensionieren“ ohne Hinweise."),
        ("Woche 7 · Prognose und Schätzung", "Übe Erwartungswert und Streuung. Vergleiche Prognose- und Konfidenzintervalle. Formuliere zu jedem Ergebnis einen vollständigen Satz im Sachkontext."),
        ("Woche 8 · Zwischenprüfung", "Bearbeite aus einer älteren Originalprüfung je eine unbekannte Aufgabe pro Gebiet. Nutze die vorgesehenen Hilfsmittel und den Erwartungshorizont. Vergleiche deine Fehler mit Woche 1."),
        ("Ab Woche 9 bis vier Wochen vor der Prüfung", "Wiederhole den Wochenrhythmus: eine Einheit zum größten Fehlergebiet, eine zu einem anderen Fachgebiet, eine Transferaufgabe und eine Originalaufgabe unter Zeitdruck. Wechsle zwischen hilfsmittelfrei und mit Hilfsmitteln."),
        ("Letzte vier Wochen", "Vier und drei Wochen vorher: Bearbeite je eine Originalprüfung unter ihren Zeit- und Hilfsmittelvorgaben. Zwei Wochen vorher: Rechne die drei Aufgaben mit den größten Punktverlusten erneut. In der letzten Woche: kurze gemischte Aufgaben, typische Fehler und sichere Standardverfahren."),
    ]
    for title, body in blocks:
        with st.expander(title, expanded=title.startswith("Woche 1")):
            st.write(body)
    st.markdown("**Kontrolle am Ende der Woche**")
    st.write("Kannst du bei zwei neuen Aufgaben den Ansatz selbst wählen, die Rechnung durchführen und das Ergebnis deuten? Wenn ein Schritt fehlt, merke die Aufgabe im Fehler-Tracker und rechne sie zwei Tage später erneut.")
