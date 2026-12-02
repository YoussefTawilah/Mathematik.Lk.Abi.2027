### 1.1 Grenzwerte im Unendlichen
1.1.1 1.1.2 1.1.4 1.1.5

- Betrachte den linken und rechten Ast getrennt. Tabellen und Graphen helfen dir, einen Grenzwert zu vermuten.
- Begründe die Vermutung am Term. Bei Brüchen hilft es, durch die höchste Nennerpotenz zu teilen.

**Kleines Rechenbeispiel**

Für $f(x)=(2x^2+3)/x^2$ gilt $f(x)=2+3/x^2$. Für $x\to\pm\infty$ geht $3/x^2$ gegen 0. Beide Grenzwerte sind 2.

### 1.2 Grenzwerte an einer Stelle und Stetigkeit
1.1.3 1.1.6 1.1.7

- Untersuche, welchem Wert sich die Funktion von links und von rechts nähert.
- Für Stetigkeit müssen beide Grenzwerte mit dem Funktionswert übereinstimmen.

**Kleines Rechenbeispiel**

Für $x\ne2$ ist $(x^2-4)/(x-2)=x+2$. Beide Seiten nähern sich 4. Setzt du $f(2)=4$, schließt du die Lücke stetig.

### 1.3 Lineare Approximation
1.1.8

- Ersetze den Graphen nahe einer bekannten Stelle a durch seine Tangente.
- Multipliziere die kleine Änderung h mit der Steigung und addiere den Startwert.

**Kleines Rechenbeispiel**

Für $f(x)=\sqrt{x}$ gilt $f(4)=2$ und $f'(4)=1/4$. Also $\sqrt{4{,}08}\approx2+0{,}08/4=2{,}02$.

### 1.4 Änderungsraten
1.2.1 1.2.2 1.2.5

- Die mittlere Rate ist die Änderung des Bestands geteilt durch die Länge des Zeitintervalls.
- Die momentane Rate ist die Tangentensteigung zu einem Zeitpunkt. Gib jeweils die Einheit an.

**Kleines Rechenbeispiel**

Bei $B(t)=t^2$ Litern beträgt die mittlere Rate von Minute 1 bis 3 genau $(9-1)/(3-1)=4$ L/min. Bei Minute 3 sind es $B'(3)=2\cdot3=6$ L/min.

### 1.5 Ableitung an einer Stelle und Ableitungsfunktion
1.2.3 1.2.4 1.2.6 1.2.7

- Die Ableitungsfunktion ordnet jedem x die dortige Steigung zu. Setze die gesuchte Stelle erst nach dem Ableiten ein.
- An einem Knick unterscheiden sich die einseitigen Steigungen. Dort existiert keine eindeutige Ableitung.

**Kleines Rechenbeispiel**

Für $f(x)=x^3$ gilt $f'(x)=3x^2$. Bei $x=-2$ ist die Steigung $3\cdot(-2)^2=12$.

### 1.6 Grundregeln des Ableitens
1.3.1 1.3.2 1.3.3 1.3.4

- Leite Summanden einzeln ab. Konstante Faktoren bleiben erhalten, konstante Summanden fallen weg.
- Bei Potenzen wandert der Exponent als Faktor nach vorn und sinkt um eins.

**Kleines Rechenbeispiel**

Aus $f(x)=4x^3-2x+7$ folgt $f'(x)=4\cdot3x^2-2+0=12x^2-2$.

### 1.7 Produktregel
1.3.5

- Bei einem Produkt können sich beide Faktoren ändern. Leite jeden einmal ab und lasse den jeweils anderen stehen.
- Addiere beide Beiträge gemäß $(uv)'=u'v+uv'$.

**Kleines Rechenbeispiel**

Für $f(x)=x^2e^x$ erhältst du $f'(x)=2xe^x+x^2e^x=e^x(2x+x^2)$.

### 1.8 Kettenregel
1.3.6

- Identifiziere die äußere Funktion und ihren inneren Term.
- Leite außen ab, behalte das Innere und multipliziere mit der inneren Ableitung.

**Kleines Rechenbeispiel**

Bei $f(x)=(3x+1)^2$ ist außen die Quadratfunktion. Daher $f'(x)=2(3x+1)\cdot3=18x+6$.

### 1.9 Ableitung von sin, cos, e-Funktion und ln
1.3.7 1.3.8 1.3.9 1.3.10

- Die Ableitungen von Sinus, Kosinus, Exponentialfunktion zur Basis e und natürlichem Logarithmus sind jeweils Kosinus, negativer Sinus, dieselbe Exponentialfunktion und der Kehrwert des Arguments.
- Beachte bei Verkettungen den inneren Faktor und bei ln den positiven Definitionsbereich.

**Kleines Rechenbeispiel**

Für $f(x)=\sin(2x)+\ln x$ mit $x>0$ gilt $f'(x)=2\cos(2x)+1/x$.

### 1.10 Monotonie und Extrema
1.4.1 1.4.3 1.4.4

- Prüfe das Vorzeichen von f′ zwischen seinen Nullstellen. Positiv bedeutet steigend, negativ fallend.
- Ein Wechsel von Minus zu Plus zeigt einen Tiefpunkt. Für globale Extrema prüfst du auch die Intervallränder.

**Kleines Rechenbeispiel**

Für $f(x)=x^2$ auf $[-1,2]$ ist $f'(x)=2x$. Bei 0 liegt das Minimum 0. Der Randvergleich $f(-1)=1$, $f(2)=4$ liefert das Maximum 4.

### 1.11 Krümmung und Wendepunkte
1.4.2 1.4.5

- Die zweite Ableitung zeigt, wie die Steigung zunimmt oder abnimmt. Positives f″ bedeutet Linkskrümmung.
- Ein Wendepunkt verlangt einen Krümmungswechsel. Prüfe das Vorzeichen beiderseits einer vermuteten Wendestelle.

**Kleines Rechenbeispiel**

Für $f(x)=x^3+1$ ist $f''(x)=6x$. Bei 0 wechselt f″ von Minus zu Plus. Mit $f(0)=1$ folgt $W(0\mid1)$.

### 1.12 Kurvendiskussion komplett
1.4.6

- Bestimme Definitionsbereich, Achsenschnitte und Randverhalten. Untersuche dann Extrema und Wendepunkte mit den Ableitungen.
- Trage die Punkte ein und verbinde sie passend zu Monotonie und Krümmung.

**Kleines Rechenbeispiel**

Für $f=x^3-3x$ liegen die Nullstellen bei $0,\pm\sqrt3$. Aus $f'=3x^2-3$ und $f''=6x$ folgen $H(-1\mid2)$, $T(1\mid-2)$ und $W(0\mid0)$. Der Graph verläuft von links unten nach rechts oben.

### 1.13 Tangenten und Normalen
1.4.7 1.4.8 1.4.9

- Tangente und Normale gehen durch denselben Berührpunkt. Die Tangentensteigung ist f′ an dieser Stelle.
- Die Normalensteigung ist der negative Kehrwert. Bei waagerechter Tangente ist die Normale senkrecht. Für den Steigungswinkel nutze den Arkustangens.

**Kleines Rechenbeispiel**

Bei $f=x^2$, $a=1$ gilt $P(1\mid1)$, $m_T=2$. Daher $y_T=1+2(x-1)$ und $y_N=1-(x-1)/2$. Die Tangente steigt unter rund $63{,}4°$.

### 1.14 Graphen von f, f' und F zuordnen
1.4.10 1.4.11

- Die Höhe von f′ ist die Steigung von f. Die Höhe von f ist wiederum die Steigung einer Stammfunktion F.
- Suche passende Vorzeichenwechsel und waagerechte Tangenten. Ein bekannter Punkt legt die Höhe einer Stammfunktion fest.

**Kleines Rechenbeispiel**

Für $f(x)=2x$ ist $f'=2$ eine waagerechte Gerade. Aus $F(0)=1$ folgt $F=x^2+1$. Weil f bei 0 von Minus zu Plus wechselt, hat F dort einen Tiefpunkt.

### 1.15 Newtonverfahren
1.4.12

- Nähere eine Nullstelle durch den Schnittpunkt der aktuellen Tangente mit der x-Achse an.
- Wiederhole $x_{n+1}=x_n-f(x_n)/f'(x_n)$ und prüfe das Residuum. Die Ableitung im verwendeten Punkt darf nicht null sein.

**Kleines Rechenbeispiel**

Für $f=x^2-2$ und $x_0=1$ gilt $x_1=1-(-1)/2=1{,}5$. Der zweite Schritt liefert $x_2=1{,}5-0{,}25/3\approx1{,}4167$.

### 1.16 Funktionsgleichungen aus Eigenschaften
1.5.1

- Übersetze jeden Punkt in eine Bedingung für f und jede Steigung in eine Bedingung für f′.
- Setze die Bedingungen in einen Ansatz mit unbekannten Koeffizienten ein und löse das Gleichungssystem.

**Kleines Rechenbeispiel**

Für $f=ax^2+bx+c$ seien $f(0)=1$, $f'(0)=0$, $f(2)=9$. Dann $c=1$, $b=0$, $4a+1=9$. Also $f=2x^2+1$.

### 1.17 Funktionsscharen und Ortskurven
1.5.2 1.5.3

- Behandle den Scharparameter beim Ableiten nach x als feste Zahl.
- Schreibe die Koordinaten eines besonderen Punkts in Abhängigkeit vom Parameter. Eliminiere ihn für die Ortskurve.

**Kleines Rechenbeispiel**

Bei $f_t(x)=(x-t)^2+2t$ ist $f'_t=2(x-t)$. Der Tiefpunkt ist $(t\mid2t)$. Mit $x=t$ erhältst du die Ortsgerade $y=2x$.

### 1.18 Extremwertaufgaben
1.5.4 1.5.5

- Lege Zielgröße und Nebenbedingung fest. Drücke die Zielgröße mit einer einzigen Variablen aus.
- Prüfe Extremstellen und zulässige Randwerte. Deute das Optimum im Kontext.

**Kleines Rechenbeispiel**

Ein Rechteck hat Umfang 20 m. Mit $y=10-x$ gilt $A=x(10-x)$. Aus $A'=10-2x=0$ folgt $x=y=5$. Wegen $A''=-2$ ist die maximale Fläche 25 m².

### 1.19 Stammfunktionen und unbestimmtes Integral
1.6.1 1.6.2 1.6.3 1.6.5

- Eine Stammfunktion ergibt beim Ableiten den Integranden. Das unbestimmte Integral umfasst alle Stammfunktionen mit einer additiven Konstanten.
- Integriere Summanden einzeln. Für den Exponenten −1 verwendest du den natürlichen Logarithmus.

**Kleines Rechenbeispiel**

Für $x>0$ gilt $\int(6x+1/x)\,dx=3x^2+\ln x+C$. Beim Ableiten erhältst du wieder $6x+1/x$.

### 1.20 Integration durch lineare Substitution
1.6.4

- Ist der innere Term linear, liefert die innere Ableitung einen konstanten Faktor a.
- Bilde die äußere Stammfunktion und teile durch a. Prüfe das Ergebnis durch Ableiten.

**Kleines Rechenbeispiel**

$\int e^{3x+1}\,dx=e^{3x+1}/3+C$. Die Ableitung ist $(1/3)\cdot3e^{3x+1}=e^{3x+1}$.

### 1.21 Bestimmtes Integral und Hauptsatz
1.6.6 1.6.9 1.6.10

- Die Integralfunktion sammelt orientierte Fläche. Bei stetigem f ist ihre Änderung je kleiner Breite im Grenzwert gleich f.
- Darum kannst du eine Stammfunktion an den Grenzen auswerten. Rechne oberer Wert minus unterer Wert.

**Kleines Rechenbeispiel**

$\int_1^3 2x\,dx=[x^2]_1^3=9-1=8$.

### 1.22 Integralfunktion
1.6.11

- Die obere Grenze einer Integralfunktion ist variabel. An der unteren Grenze ist ihr Wert null.
- Wo der Integrand positiv ist, steigt die Integralfunktion. Ihre Ableitung ist dort der ursprüngliche Integrand, sofern er stetig ist.

**Kleines Rechenbeispiel**

$I(x)=\int_1^x2t\,dt=x^2-1$. Damit gilt $I(1)=0$, $I(3)=8$ und $I'(x)=2x$.

### 1.23 Flächeninhalte
1.6.8 1.6.12 1.6.13

- Ein Integral zählt Beiträge unter der x-Achse negativ. Für den geometrischen Flächeninhalt zählen alle Teilflächen positiv.
- Teile bei Vorzeichenwechseln. Zwischen zwei Graphen integrierst du abschnittsweise obere minus untere Funktion.

**Kleines Rechenbeispiel**

Für $f(x)=x$ auf $[-1,1]$ beträgt die Bilanz 0. Der Flächeninhalt ist $1/2+1/2=1$, weil beide Dreiecke zählen.

### 1.24 Rekonstruierter Bestand
1.6.7 1.6.14 1.6.16

- Endbestand ist Anfangsbestand plus Integral der Änderungsrate. Achte auf die Einheiten.
- Bei Geschwindigkeit liefert die Bilanz die Ortsänderung. Für die Weglänge addierst du die Beträge der Teilstrecken.

**Kleines Rechenbeispiel**

Start bei Meter 10, dann 2 s mit 3 m/s und 1 s mit −2 m/s. Endposition $10+6-2=14$ m, Ortsänderung 4 m, Weg $6+2=8$ m.

### 1.25 Rotationsvolumen
1.6.15

- Bei Rotation um die x-Achse entstehen Kreisscheiben mit Radius gleich dem Betrag der Funktionshöhe.
- Integriere die Scheibenfläche $\pi f(x)^2$ über das Intervall.

**Kleines Rechenbeispiel**

Rotiert die Fläche unter $f(x)=x$ auf $[0,2]$, gilt $V=\pi\int_0^2x^2\,dx=\pi[ x^3/3 ]_0^2=8\pi/3$ Volumeneinheiten.

### 2.1 Vektoren in Geraden und Ebenen
2.1.1

- Der Stützvektor führt vom Ursprung zu einem Punkt. Richtungs- und Spannvektoren beschreiben Bewegungen innerhalb des Objekts.
- Die Normale steht senkrecht auf der Ebene. Prüfe mit dem Skalarprodukt, ob sie auf beiden Spannvektoren senkrecht steht.

**Kleines Rechenbeispiel**

Für $u=(1,0,1)$ und $v=(0,1,0)$ ist $n=(-1,0,1)$ eine Normale. Denn $u\cdot n=-1+1=0$ und $v\cdot n=0$.

### 2.2 Geraden
2.1.2 2.1.7 2.5.1

- Nutze einen Punkt als Start und die Differenz zweier Punkte als Richtung.
- Setze zwei Parameterwerte ein, trage die Punkte ein und verlängere die Verbindung für die ganze Gerade.

**Kleines Rechenbeispiel**

Aus $A=(1,0,2)$ und $B=(3,1,2)$ folgt $B-A=(2,1,0)$. Daher $g(t)=(1,0,2)+t(2,1,0)$. Bei $t=2$ liegt der Punkt $(5,2,2)$ auf g.

### 2.3 Ebenen
2.1.3 2.1.4 2.1.5 2.1.6 2.1.7

- Eine Ebene wird durch einen Stützpunkt und zwei unabhängige Spannvektoren bestimmt. Zeichne sie als Parallelogramm.
- Das Kreuzprodukt der Spannvektoren liefert eine Normale. Setze den Stützpunkt ein, um die Koordinatengleichung zu erhalten.

**Kleines Rechenbeispiel**

Bei $X=(1,0,2)+r(1,0,0)+s(0,1,0)$ ist die Normale $(0,0,1)$. Die Normalenform $(0,0,1)\cdot(X-(1,0,2))=0$ ergibt $z=2$.

### 2.4 Lage Gerade-Gerade
2.2.1

- Bei parallelen Richtungen entscheidet eine Punktprobe, ob die Geraden identisch oder getrennt sind.
- Bei unabhängigen Richtungen setzt du beide Geraden mit getrennten Parametern gleich. Ein Widerspruch bedeutet windschief.

**Kleines Rechenbeispiel**

Setze $(t,0,0)=(1,s,0)$. Es folgt $t=1$, $s=0$, die dritte Gleichung stimmt. Der Schnittpunkt ist $(1,0,0)$.

### 2.5 Lage Gerade-Ebene
2.2.2 2.2.4

- Setze die Geradenkoordinaten in die Ebenengleichung ein. Genau ein Parameterwert liefert einen Durchstoßpunkt.
- Eine Identität für alle Parameter bedeutet, dass die Gerade in der Ebene liegt. Ein Widerspruch bedeutet echte Parallelität.

**Kleines Rechenbeispiel**

Für $g(t)=(t,1,2t)$ und $E:z=6$ folgt $2t=6$, also $t=3$. Einsetzen in g ergibt $S=(3,1,6)$.

### 2.6 Lage Ebene-Ebene
2.2.3 2.2.5

- Vergleiche zuerst die Normalen. Bei parallelen Normalen unterscheidet eine Punktprobe identische und echt parallele Ebenen.
- Bei unabhängigen Normalen löst du die Ebenengleichungen gemeinsam und lässt eine Koordinate frei.

**Kleines Rechenbeispiel**

Aus $E:x+y=3$ und $F:z=2$ folgt für $y=t$ die Gleichung $x=3-t$. Die Schnittgerade ist $X=(3,0,2)+t(-1,1,0)$.

### 2.7 Schnittwinkel
2.2.6 2.2.7 2.2.8

- Bei zwei Geraden verwende die Richtungen, bei zwei Ebenen die Normalen. Der Kosinus des kleineren Winkels folgt aus dem Betrag des normierten Skalarprodukts.
- Bei Gerade und Ebene benutzt du Richtung und Normale mit dem Sinus, weil der Winkel zur Ebene der Ergänzungswinkel zum spitzen Normalenwinkel ist.

**Kleines Rechenbeispiel**

Für $u=(1,0,1)$ und $E:z=0$ gilt $n=(0,0,1)$. Daher $\sin\alpha=1/\sqrt2$ und $\alpha=45°$.

### 2.8 Hesse-Normalenform und Abstand Punkt-Ebene
2.3.2 2.3.1 2.3.5

- Der kürzeste Weg zur Ebene führt senkrecht zu ihr. Die Koeffizienten von x, y und z bilden eine Normale.
- Teile die ganze auf null gebrachte Ebenengleichung durch die Länge der Normalen. Der Betrag nach Einsetzen von P ist der Abstand.

**Kleines Rechenbeispiel**

Für $E:3x+4y-10=0$ ist die Normalenlänge 5. Für $P=(2,2,1)$ ergibt sich $d(P,E)=\lvert6+8-10\rvert/5=4/5$.

### 2.9 Abstand Punkt-Gerade
2.3.3 2.3.5

- Der Lotfuß F liegt auf der Geraden und PF steht senkrecht zu ihrer Richtung u.
- Setze den Geradenpunkt F(t) in $(F(t)-P)\cdot u=0$ ein. Bestimme anschließend die Länge von PF.

**Kleines Rechenbeispiel**

Für $P=(2,3,4)$ und die x-Achse ist $F(t)=(t,0,0)$. Die Lotbedingung ergibt $t-2=0$, also $F=(2,0,0)$ und $d(P,g)=\sqrt{3^2+4^2}=5$.

### 2.10 Abstand Gerade-Gerade
2.3.4

- Bei schneidenden oder identischen Geraden ist der Abstand null. Bei parallelen genügt der Abstand eines Stützpunkts zur anderen Geraden.
- Bei windschiefen Geraden projizierst du den Verbindungsvektor zweier Stützpunkte auf die gemeinsame Einheitsnormale.

**Kleines Rechenbeispiel**

Für $g(t)=(t,0,0)$ und $h(s)=(0,s,3)$ ist $(0,0,1)$ die gemeinsame Einheitsnormale. Das Skalarprodukt mit $(0,0,3)$ ist 3. Der Abstand beträgt 3.

### 2.11 Kreisgleichung
2.4.1 2.4.2

- Ein Kreis enthält alle Punkte im Abstand r vom Mittelpunkt M. Im Quadrat ergibt das $(x-m_x)^2+(y-m_y)^2=r^2$.
- Lies den Mittelpunkt mit den passenden Vorzeichen ab. Ziehe für den Radius die Wurzel der rechten Seite.

**Kleines Rechenbeispiel**

$(x+2)^2+(y-1)^2=9$ liefert $M=(-2,1)$ und $r=3$. Für $P=(1,1)$ ergibt die Probe $3^2+0^2=9$.

### 2.12 Lage Punkt-Kreis und Gerade-Kreis
2.4.3 2.4.4 2.4.6

- Vergleiche für einen Punkt den quadrierten Mittelpunktabstand mit dem Radiusquadrat.
- Für eine Gerade setze ihre Koordinaten in die Kreisgleichung ein. Zwei, eine oder keine Lösung entsprechen Sekante, Tangente oder Passante.

**Kleines Rechenbeispiel**

Für $x^2+y^2=25$ liegt $(0,3)$ innen, denn $9<25$. Auf der Geraden $y=3$ muss $x^2=16$ gelten. Schnittpunkte sind $(-4,3)$ und $(4,3)$.

### 2.13 Lage Kreis-Kreis
2.4.5

- Vergleiche den Mittelpunktabstand d mit der Summe und der absoluten Differenz der Radien. Liegt d strikt dazwischen, gibt es zwei Schnittpunkte.
- Zum Berechnen subtrahierst du beide Kreisgleichungen. Prüfe konzentrische Kreise separat.

**Kleines Rechenbeispiel**

Aus $x^2+y^2=5$ und $(x-2)^2+y^2=5$ folgt durch Subtraktion $4x-4=0$. Mit $x=1$ erhältst du $y=\pm2$, also zwei Schnittpunkte.

### 2.14 Kreistangenten
2.4.7 2.4.8

- Die Tangente im Berührpunkt T steht senkrecht auf dem Radius MT.
- Liegt nur ein äußerer Punkt P vor, bestimme T aus Kreisgleichung und der Lotbedingung $(T-M)\cdot(P-T)=0$.

**Kleines Rechenbeispiel**

Beim Einheitskreis und $P=(2,0)$ folgt für $T=(u,v)$ aus der Lotbedingung $2u-u^2-v^2=0$. Mit $u^2+v^2=1$ ergibt das $u=1/2$, $v=\pm\sqrt3/2$. Verbinde P mit jedem Berührpunkt.

### 3.1 Ereignisse und Mengenschreibweise
3.1.1 3.1.2

- Schnitt bedeutet beide Ereignisse, Vereinigung mindestens eines, Differenz das erste ohne das zweite.
- Bei der Vereinigung ziehst du den doppelt gezählten Schnitt einmal ab. Unvereinbare Ereignisse haben keinen gemeinsamen Ausgang.

**Kleines Rechenbeispiel**

Beim fairen Würfel seien A „gerade“ und B „größer als 4“. Nur die 6 liegt in beiden. Daher $P(A\cup B)=(3+2-1)/6=2/3$.

### 3.2 Baumdiagramm und Vierfeldertafel
3.1.3 3.1.4

- Multipliziere im Baum entlang eines Pfads. Addiere passende Pfade für ein zusammengesetztes Ereignis.
- Trage gemeinsame Häufigkeiten innen in die Vierfeldertafel ein und bilde am Rand die Summen.

**Kleines Rechenbeispiel**

Von 100 Personen fahren 40 Bus. Von diesen fahren 10 auch Bahn. Das gemeinsame Feld enthält 10. Der Baumpfad liefert $(40/100)\cdot(10/40)=10/100$.

### 3.3 Bedingte Wahrscheinlichkeit und Unabhängigkeit
3.1.5 3.1.6

- Bei $P(A\mid B)$ bildet B die Bezugsgruppe. Teile die gemeinsame Wahrscheinlichkeit durch $P(B)>0$.
- Sind die Ereignisse unabhängig, bleibt $P(A)$ unter dieser Bedingung gleich.

**Kleines Rechenbeispiel**

Von 100 Personen spielen 30 Fußball. In einer Gruppe von 20 spielen 10. Damit sind $P(F)=0{,}30$ und $P(F\mid G)=10/20=0{,}50$ verschieden. Die Ereignisse sind abhängig.

### 3.4 Zufallsgrößen
3.2.1 3.2.2 3.2.3

- Diskrete Größen haben einzelne mögliche Werte, stetige Größen werden über Intervalle beschrieben.
- Gewichte jeden Wert mit seiner Wahrscheinlichkeit für den Erwartungswert. Gewichte die quadrierten Abstände vom Mittelwert für die Varianz.

**Kleines Rechenbeispiel**

Eine faire Münze zahlt 0 oder 2 Euro. Der Mittelwert ist $(0+2)/2=1$ Euro. Beide Abstände haben Betrag 1, also gilt $\sigma=\sqrt{(1+1)/2}=1$ Euro.

### 3.5 Bernoulli-Kette und Bernoulli-Formel
3.3.1 3.3.2 3.3.3 3.3.5

- Prüfe feste Versuchszahl, Unabhängigkeit und konstante Trefferchance p.
- Für genau k Treffer multiplizierst du die Pfadwahrscheinlichkeit mit der Zahl möglicher Trefferanordnungen.

**Kleines Rechenbeispiel**

Bei drei fairen Münzwürfen gibt es $\binom32=3$ Anordnungen mit zwei Köpfen. Daher $P(X=2)=3(1/2)^3=3/8$.

### 3.6 Binomialverteilung: Wahrscheinlichkeiten
3.3.4 3.3.6 3.3.11

- Definiere den Treffer und lies n und p aus dem Text ab.
- Für „höchstens k“ addierst du bis einschließlich k. Bei „mindestens ein Treffer“ ist das Gegenereignis oft kürzer.

**Kleines Rechenbeispiel**

Bei vier unabhängigen Versuchen mit $p=1/2$ gilt $P(X\ge1)=1-P(X=0)=1-(1/2)^4=15/16$.

### 3.7 Binomialverteilung: Gestalt und Kenngrößen
3.3.7 3.3.8 3.3.9

- Die Balkenhöhen sind die Einzelwahrscheinlichkeiten. Bei $p=0{,}5$ ist die Verteilung symmetrisch.
- Der Schwerpunkt ist $np$, die Standardabweichung $\sqrt{np(1-p)}$. Aus Schwerpunkt und bekanntem n kannst du p bestimmen.

**Kleines Rechenbeispiel**

Ein vollständiges Diagramm reicht von 0 bis 16 Treffern und hat Mittelwert 8. Also $n=16$, $p=8/16=0{,}5$ und $\sigma=\sqrt{16\cdot0{,}5\cdot0{,}5}=2$.

### 3.8 Sigma-Umgebungen
3.3.10

- Der Radius einer c-Sigma-Umgebung ist $c\sigma$. Ziehe ihn vom Erwartungswert ab und addiere ihn zur oberen Grenze.
- Bei Trefferzahlen gehören nur ganze Zahlen innerhalb der Grenzen dazu.

**Kleines Rechenbeispiel**

Für $X\sim B(100;0{,}5)$ sind $\mu=50$ und $\sigma=5$. Bei $c=1{,}5$ ist der Radius 7,5. Zwischen 42,5 und 57,5 liegen die Trefferzahlen 43 bis 57.

### 3.9 Normalverteilung
3.4.1 3.4.2 3.4.3 3.4.4

- Die Glockenkurve ist um μ symmetrisch. σ steuert die Breite, und Wahrscheinlichkeit entspricht Fläche unter der Dichte.
- Standardisiere jede Grenze mit $(x-\mu)/\sigma$. Ziehe dann die kumulierten Flächen voneinander ab.

**Kleines Rechenbeispiel**

Bei $\mu=100$, $\sigma=5$ entsprechen 95 und 105 den z-Werten −1 und 1. Damit $P(95\le X\le105)\approx0{,}8413-0{,}1587=0{,}6826$.

### 3.10 Stichproben und Simulation
3.5.1 3.5.2 3.5.3

- Lege fest, für welche Grundgesamtheit die Stichprobe stehen soll. Eine verzerrte Auswahl kann auch bei großem Umfang irreführen.
- Simuliere dieselbe Zufallsauswahl oft. Vergleiche die relativen Häufigkeiten und ihre Streuung bei verschiedenen Stichprobengrößen.

**Kleines Rechenbeispiel**

Bei $p=1/2$ hat der Anteil für $n=100$ die Streuung $\sqrt{0{,}25/100}=0{,}05$. Bei $n=400$ sind es 0,025. Vervierfachen von n halbiert die Streuung.

### 3.11 Prognoseintervall
3.5.4 3.5.7

- Ein bekannter Anteil p erlaubt eine Prognose für die Trefferzahl einer künftigen Zufallsstichprobe.
- Bei ausreichend großem np und n(1−p) ergibt die Normalnäherung einen Bereich um np. Beachte, ob eine Anzahl oder ein Anteil gesucht ist.

**Kleines Rechenbeispiel**

Für $n=100$, $p=0{,}5$ sind $\mu=50$ und $\sigma=5$. Die Zwei-Sigma-Umgebung reicht von $50-10=40$ bis $50+10=60$ Treffern und erfasst näherungsweise 95 %.

### 3.12 Schätzen und Konfidenzintervall
3.5.5 3.5.6 3.5.8 3.5.9

- Schätze den unbekannten Anteil aus k Treffern in n Versuchen mit $\hat p=k/n$.
- Ein Konfidenzintervall gibt die Unsicherheit an. Sein Niveau beschreibt, wie oft das Verfahren bei Wiederholungen den wahren Anteil erfasst.

**Kleines Rechenbeispiel**

Bei 50 Treffern aus 100 liegt die Punktschätzung bei 0,5. Die einfache 95-%-Normalnäherung ergibt $0{,}5\pm1{,}96\sqrt{0{,}25/100}=0{,}5\pm0{,}098$, also rund 40,2 % bis 59,8 %.
