"""Zusatzfragen zu den konkreten Daten einer bereits erzeugten Aufgabe."""
import sympy as sp

L = sp.latex


def wechsel(task, unit, a, b, delta):
    if unit == "1.15":
        # Der Startwert b liegt oberhalb der positiven Wurzel, falls b² > a.
        cmp = sp.sign(b*b-a)
        result = {1:"oberhalb", 0:"genau auf der Nullstelle", -1:"unterhalb"}[int(cmp)]
        task.ask("Entscheiden Sie, ob der angegebene Startwert über, unter oder auf der positiven Nullstelle liegt. Kann der erste Newton-Schritt bei irgendeinem positiven Startwert unter der Nullstelle landen? Begründen Sie.",4,
                 f"Für die gelöste Aufgabe liegt der Startwert {result}. Der erste Näherungswert liegt auf oder über der positiven Nullstelle. Das folgt für jeden positiven Startwert aus einem Quadrat.",
                 rf"x_* = \sqrt{{{a}}}\quad b={b}\quad b^2-{a}={b*b-a}\quad x_1-\sqrt{{{a}}}=\frac{{b^2+{a}-2b\sqrt{{{a}}}}}{{2b}}\quad x_1-\sqrt{{{a}}}=\frac{{(b-\sqrt{{{a}}})^2}}{{2b}}\ge0")
    elif unit=="2.5":
        z = a+delta
        task.ask(f"Ein zweiter Weg verläuft parallel zum Boden in Höhe {z} und startet über demselben Punkt (0|0) in horizontaler Richtung (1|0). Wie viele Punkte hat dieser Weg mit der ursprünglichen Ebene gemeinsam? Begründen Sie.",3,
                 "Vergleiche die Höhen. Bei gleicher Höhe gehört jeder Wegpunkt zur Ebene. Bei unterschiedlicher Höhe gibt es keinen gemeinsamen Punkt. "
                 + ("Hier liegt der ganze Weg in der Ebene." if delta==0 else "Hier bleibt der Weg außerhalb."),
                 rf"h(s)=(s,0,{z})\quad E:\ z={a}\quad z_h-z_E={z}-{a}={delta}")
    elif unit=="3.5":
        p=a/(20*b)
        task.ask("Zwei weitere Versuche haben dieselbe einzelne Trefferchance wie zuvor. Der zweite übernimmt immer das Ergebnis des ersten. Gilt Ihre Wahrscheinlichkeit für zwei Treffer weiterhin? Begründen Sie.",3,
                 "Sobald der erste Versuch trifft, steht der zweite Treffer fest. Damit genügt ein einziger Treffer im ersten Versuch. Die ursprüngliche Multiplikation setzte Unabhängigkeit voraus.",
                 rf"p={L(p)}\quad P(T_2\mid T_1)=1\quad P(T_1\cap T_2)={L(p)}\cdot1={L(p)}\quad p^2={L(p**2)}")


def transferfrage(task,unit,a,b,delta):
    if unit=="1.18":
        # Zwei Fahrzeuge mit gleichem Flächeninhalt, verschieden breiten Aufrissen.
        task.ask(f"Zwei mittig fahrende Transporte haben denselben rechteckigen Flächeninhalt. Der erste ist {2*a} m breit und {2*b} m hoch, der zweite {4*a} m breit und {b} m hoch. Können beide passieren? Begründen Sie.",4,
                 "Vergleiche die Höhe an der jeweiligen äußeren oberen Ecke. Gleicher Flächeninhalt allein entscheidet die Durchfahrt nicht. Der erste Transport passt, der zweite stößt an.",
                 rf"A_1={2*a}\cdot {2*b}={4*a*b}\quad A_2={4*a}\cdot{b}={4*a*b}\quad f({a})={L(9*b/4)}\ge {2*b}\quad f({2*a})=0<{b}")
    elif unit=="1.11":
        task.ask("Ein zweites Wegstück wird horizontal und vertikal jeweils um den Faktor zwei gestreckt. Entscheiden Sie ohne erneute Extremwertrechnung, ob seine größte Steigung wächst.",3,
                 "Bei entsprechender Stelle verdoppeln sich Höhenunterschied und horizontale Strecke gemeinsam. Auch in der Ableitung heben sich beide Faktoren auf. Die größte Steigung bleibt gleich.",
                 r"g(x)=2f(x/2)\quad g'(x)=2f'(x/2)\cdot\tfrac12\quad g'(x)=f'(x/2)")
    elif unit=="2.5":
        task.ask("Eine zweite Lampe sitzt ebenfalls bei P. Ihre Strahlrichtung ist das Negative von v. Kann das Licht die ursprüngliche Wand erreichen? Begründen Sie.",3,
                 "Die zugehörige unbegrenzte Gerade enthält denselben Ebenenschnittpunkt. Für Licht sind nur Parameter ab null zulässig. Der errechnete Parameter liegt hinter der Lampe.",
                 rf"h(t)=(-2t,-t,{b}+t),\ t\ge0\quad -2t={a}\quad t=-\frac{{{a}}}2<0")
    elif unit=="2.3":
        task.ask("Die Spitze wird parallel zur Grundfläche verschoben. Die Platte bleibt waagerecht. Muss ihre Höhe neu berechnet werden, damit die beiden Volumina weiterhin gleich sind? Begründen Sie.",4,
                 "Auch bei der schiefen Pyramide verkleinert sich jeder horizontale Schnitt durch eine Streckung mit Zentrum in der neuen Spitze. Die senkrechte Höhe bleibt gleich. Damit bleibt auch das Verhältnis der Volumina gleich.",
                 rf"H={2*b}\quad k=\frac{{{2*b}-z}}{{{2*b}}}\quad V_{{oben}}/V=k^3\quad z={2*b}(1-\sqrt[3]{{1/2}})")
    elif unit=="3.4":
        offer=b+delta
        task.ask(f"Nun werden nach dem ersten Rot {offer} Euro angeboten. Eine Spielerin möchte allein die mittlere Auszahlung maximieren. Ist die sofortige Auszahlung für dieses Ziel optimal? Begründen Sie.",3,
                 "Die Entscheidung fällt nach dem ersten Rot. Das Risiko der ersten Drehung ist bereits überwunden. "
                 + ("Beide Entscheidungen sind gleichwertig." if delta==0 else "Die sofortige Auszahlung hat den höheren Erwartungswert."),
                 rf"E_{{weiter}}={a*b}\cdot\frac1{{{a}}}={b}\quad E_{{sofort}}={offer}\quad E_{{sofort}}-E_{{weiter}}={offer}-{b}={delta}")
    elif unit=="3.5":
        task.ask("Die Teile einer Lieferung stammen alle aus demselben Produktionslauf. Gelegentlich sind ganze Läufe fehlerhaft. Reicht die bisherige Einzelwahrscheinlichkeit aus, um die Ablehnungswahrscheinlichkeit festzulegen? Belegen Sie Ihre Entscheidung an zwei möglichen Modellen.",4,
                 "Im ersten Modell sind die Fehler unabhängig. Im zweiten sind entweder alle Teile fehlerhaft oder keines. Beide Modelle besitzen dieselbe Einzelchance und können verschiedene Verteilungen erzeugen. Die unterschiedlichen Ablehnungswahrscheinlichkeiten belegen, dass die Einzelchance nicht ausreicht.",
                 rf"n={a+2},\ p=1/{b}\quad P_{{unabh}}(X\ge2)=1-(1-p)^n-np(1-p)^{{n-1}}={L(1-(1-1/b)**(a+2)-(a+2)/b*(1-1/b)**(a+1))}\quad P_{{ganzer\ Lauf}}(X=n)=p\quad P_{{ganzer\ Lauf}}(X\ge2)={L(1/b)}")

    elif unit=="becken":
        task.ask("Ein Techniker kennt nur die Nettorate und den Endbestand. Er behauptet, daraus lasse sich auch der frühere Höchststand eindeutig rekonstruieren. Prüfen Sie seine Aussage.",4,
                 "Gehe vom bekannten Endpunkt rückwärts. Ab der Nullstelle ist der Nettozufluss negativ. Ziehst du diese negative Bilanz vom Endbestand ab, erhältst du den früheren Höchststand.",
                 rf"\int_{{{b}}}^{{{2*b}}}r(t)\,dt=-\tfrac12\cdot {b}\cdot {a*b}={L(-a*b*b/2)}\quad B({b})=B({2*b})-\int_{{{b}}}^{{{2*b}}}r(t)\,dt\quad B({b})={a*b}-({L(-a*b*b/2)})={L(a*b+a*b*b/2)}\,\mathrm{{m^3}}")
    elif unit=="leitung":
        task.ask("Die gesamte Anordnung wird senkrecht auf den Boden projiziert. Darf man aus der Zeichnung den besten Anschlussparameter und die exakte Kabellänge übernehmen? Begründen Sie beide Entscheidungen.",4,
                 "Durch die Projektion fällt bei jedem möglichen Kabel dasselbe Höhenquadrat weg. Der Parameter mit dem kleinsten Abstand bleibt deshalb auch auf dem erlaubten Abschnitt derselbe. Die projizierte Länge ist kürzer.",
                 rf"d_{{Boden}}^2(t)=(t-{a+1})^2+(t-{a-1})^2\quad d_{{Raum}}^2(t)=d_{{Boden}}^2(t)+{b*b}\quad d_{{Raum}}(t)>d_{{Boden}}(t)")
    elif unit=="signal":
        task.ask("Von einem anderen Betrieb sind nur die beiden Zahlen aus der Signalspalte der ersten Tabelle bekannt. Reichen sie aus, um die Erkennungsrate für defekte Teile zu bestimmen? Belegen Sie Ihre Antwort mit zwei möglichen Datensätzen.",4,
                 "Die beiden gemeldeten Anzahlen sind fest. Die Zahl der übersehenen Defekte fehlt. Wähle dafür zwei verschiedene Werte und berechne jeweils die Erkennungsrate. Die intakten Teile ohne Signal können in beiden Tabellen gleich bleiben.",
                 rf"n(D\cap S)={3*a}\quad n(\bar D\cap S)={b}\quad n_1(D\cap\bar S)={a}\quad P_1(S\mid D)=\frac{{{3*a}}}{{{3*a}+{a}}}={L(sp.Rational(3,4))}\quad n_2(D\cap\bar S)={2*a}\quad P_2(S\mid D)=\frac{{{3*a}}}{{{3*a}+{2*a}}}={L(sp.Rational(3,5))}")
