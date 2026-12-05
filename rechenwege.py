"""Rechenzeilen aus den exakten Parametern der Aufgabe."""
import re
import sympy as sp


def isolate(expr, variable, value):
    """Inverse Schritte für die positiven Parameter der Wechselaufgaben."""
    L = sp.latex
    rows = [f"{L(expr)}={L(value)}"]
    while expr != variable:
        left, right = L(expr), L(value)
        if expr.is_Add:
            constant, inner = expr.as_independent(variable, as_Add=True)
            operation = ("+" if constant < 0 else "-") + L(abs(constant))
            rows.append(f"{left}{operation}={right}{operation}")
            value -= constant
        elif expr.is_Mul:
            factor, inner = expr.as_independent(variable, as_Add=False)
            if factor.is_Rational and factor.q > 1:
                denominator = factor.q
                rows.append(rf"\left({left}\right)\cdot {denominator}=\left({right}\right)\cdot {denominator}")
                inner *= factor.p
                value *= denominator
            else:
                rows.append(rf"\frac{{{left}}}{{{L(factor)}}}=\frac{{{right}}}{{{L(factor)}}}")
                value /= factor
        elif expr.is_Pow:
            inner, exponent = expr.args
            if exponent == 2:
                # The only nontrivial inner base is 1-p, nonnegative on the stated domain.
                rows.append(rf"\sqrt{{{left}}}=\sqrt{{{right}}}")
            elif exponent == sp.S.Half:
                rows.append(rf"\left({left}\right)^2=\left({right}\right)^2")
            elif exponent == -1:
                rows.append(rf"\frac{{1}}{{{left}}}=\frac{{1}}{{{right}}}")
            else:
                raise ValueError(f"Unbekannter Exponent: {exponent}")
            value = value ** (1 / exponent)
        else:
            raise ValueError(f"Unbekannte Gleichung: {expr}")
        expr, value = inner, sp.simplify(value)
        rows.append(f"{L(expr)}={L(value)}")
    return rows


def substituted(expr, variable, number):
    return sp.latex(expr, symbol_names={variable: rf"\left({sp.latex(number)}\right)"},
                    mul_symbol="dot")


def formula_rows(formula):
    if not formula:
        return []
    # Tabellen und Fallunterscheidungen müssen zusammenhängend gerendert werden.
    if r"\begin" in formula or r"\end" in formula:
        return [formula]
    rows = []
    for line in re.split(r"\n|,?\\q(?:quad|uad)\s*|\\(?:Longrightarrow|Rightarrow)\s*", formula):
        line = line.strip(" ,")
        if not line:
            continue
        # Nur Gleichheitszeichen außerhalb von Argumenten, Indizes und Brüchen.
        depth, positions = 0, []
        separate_statements = False
        for i, char in enumerate(line):
            if char in "{([":
                depth += 1
            elif char in "})]":
                depth -= 1
            elif char in ",;" and depth == 0:
                separate_statements = True
            elif char == "=" and depth == 0:
                positions.append(i)
        if len(positions) < 2 or separate_statements or depth or r"\text" in line or r"\ne" in line:
            rows.append(line)
            continue
        lhs = line[:positions[0]]
        for start, stop in zip(positions, [*positions[1:], len(line)]):
            rows.append(lhs + line[start:stop])
    return rows


def setup_rows(unit, b):
    """Ansatz mit demselben Aufgabenparameter wie in der Angabe."""
    expressions = {
        "1.1": r"f_t(x)=\frac{t+@/x^2}{@+1/x^2},\quad y=\lim_{x\to\infty} f_t(x)=\frac{t+0}{@+0}",
        "1.2": r"f_t(x)=x+t\quad(x\ne @),\quad y=\lim_{x\to @}(x+t)",
        "1.3": r"f'_t(x)=2tx,\quad y=f_t(1)+\frac1{@}f'_t(1)=t+\frac{2t}{@}",
        "1.4": r"y=\frac{B(@)-B(0)}{@-0},\quad y=\frac{t\cdot @^2-0}{@}",
        "1.5": r"f'_t(x)=2tx,\quad y=f'_t(@)=2t\cdot @",
        "1.6": r"f'_t(x)=@t x^{@-1}+3,\quad y=f'_t(1)=@t\cdot1^{@-1}+3",
        "1.7": r"f'_t(x)=1\cdot(x+@)+(x+t)\cdot1,\quad y=f'_t(0)=(0+@)+(0+t)",
        "1.8": r"f'_t(x)=2(tx+@)\cdot t,\quad y=f'_t(0)=2(t\cdot0+@)\cdot t",
        "1.9": r"f'_t(x)=t e^{tx}+@\cos(x),\quad y=f'_t(0)=t e^0+@\cos(0)",
        "1.10": r"(x-t)^2\ge0,\quad x-t=0,\quad x=t",
        "1.11": r"f'_t(x)=3x^2-2tx,\quad f''_t(x)=6x-2t,\quad 6x=2t,\quad x=\frac{2t}{6},\quad f'''_t(x)=6\ne0",
        "1.12": r"f'_t(x)=3(x-t)(x+t),\quad x_1=-t,\quad x_2=t,\quad y=x_2-x_1=t-(-t)",
        "1.14": r"f(x)=tx^2+C,\quad C=f(0)=@,\quad y=f(1)=t\cdot1^2+@",
        "1.15": r"f'_t(x)=2x,\quad x_1=x_0-\frac{f_t(x_0)}{f'_t(x_0)},\quad x_1=@-\frac{@^2-t}{2\cdot @}",
        "1.16": r"y=f_t(@)=t\cdot @^2+@",
        "1.17": r"x_{\min}=t,\quad y=f_t(t)=(t-t)^2+@t",
        "1.18": r"2(x+w)=4t,\quad w=2t-x,\quad A(x)=x(2t-x),\quad A'(x)=2t-2x,\quad A'(t)=0,\quad A''(x)=-2<0,\quad y=A(t)=t(2t-t)",
        "1.19": r"F(x)=\frac{@}{2}x^2+C,\quad C=F(0)=t,\quad y=F(2)=\frac{@}{2}\cdot 2^2+t",
        "1.20": r"F(x)=\frac{t}{@}\sin(@x),\quad y=F\!\left(\frac{\pi}{2\cdot @}\right)=\frac{t}{@}\sin(\pi/2)",
        "1.21": r"y=\int_0^{@}tx\,dx,\quad y=\left[\frac{tx^2}{2}\right]_0^{@}=\frac{t\cdot @^2}{2}-0",
        "1.22": r"y=\int_t^0 @\,du,\quad y=[@u]_t^0=@\cdot0-@t",
        "1.23": r"h=f_t(@)=t\cdot @,\quad y=\frac12\cdot @\cdot h",
        "1.24": r"y=B(0)+\int_0^1(@-2x)\,dx,\quad y=t+[@x-x^2]_0^1",
        "1.25": r"A(x)=\pi (f_t(x))^2=\pi t^2,\quad y=\int_0^{@}\pi t^2\,dx",
        "2.1": r"y=1\cdot0+t\cdot @+0\cdot1",
        "2.2": r"P=(1,0,0)+@(t,1,0),\quad P=(1+@t,@,0)",
        "2.3": r"0+t\cdot1+z_P=@,\quad t+z_P-t=@-t",
        "2.4": r"(r,0,0)=(t,@+s,0),\quad s=-@,\quad r=t,\quad S=(t,0,0)",
        "2.5": r"z_g=@s,\quad @s=t,\quad \frac{@s}{@}=\frac{t}{@}",
        "2.6": r"y_S=0,\quad x_S+0=t,\quad S=(t,0,@)",
        "2.7": r"\tan(\alpha)=\frac{\text{Gegenkathete}}{\text{Ankathete}}=\frac{t}{@}",
        "2.8": r"\|\vec n\|=\sqrt{3^2+4^2+0^2}=5,\quad d=\frac{|3\cdot t+4\cdot0+0\cdot @|}{5}",
        "2.9": r"F=(1,0,0),\quad \overrightarrow{FP}=(1-1,t-0,@-0),\quad d=\sqrt{0^2+t^2+@^2}",
        "2.10": r"G=g(0)=(0,0,0),\quad H=h(0)=(0,0,@t),\quad d=\|\overrightarrow{GH}\|=\sqrt{(@t)^2}",
        "2.11": r"r^2=t,\quad r=\sqrt{t}",
        "2.12": r"x^2+@^2=t^2+@^2,\quad x^2=t^2,\quad x_1=-t,\quad x_2=t,\quad y=t-(-t)",
        "2.13": r"(x-2t)^2-x^2=0,\quad -4tx+4t^2=0,\quad 4tx=4t^2,\quad \frac{4tx}{4t}=\frac{4t^2}{4t}",
        "2.14": r"|PT|^2=|MP|^2-|MT|^2,\quad |PT|^2=(@^2+t^2)-@^2,\quad |PT|=\sqrt{t^2}",
        "3.1": r"n(A\cup B)=2\cdot @+(@+t)-@,\quad y=\frac{n(A\cup B)}{20\cdot @}",
        "3.2": r"y=n(A)-n(A\cap B)=(2\cdot @+t)-@",
        "3.3": r"y=P(A\mid B)=\frac{n(A\cap B)}{n(B)}=\frac{@t}{20\cdot @}",
        "3.4": r"y=E(X)=0\cdot(1-1/@)+t\cdot(1/@)",
        "3.5": r"y=P(X=2)=p\cdot p,\quad p=\frac{t}{20\cdot @}",
        "3.6": r"P(X=0)=(1-p)^2,\quad y=1-P(X=0),\quad p=\frac{t}{20\cdot @}",
        "3.7": r"y=np=(20\cdot @)\cdot\frac{t}{20\cdot @}",
        "3.8": r"\sigma=\sqrt{4\cdot @^2\cdot\frac12\cdot\frac12}=@,\quad y=t\sigma",
        "3.9": r"y=\frac{x-\mu}{\sigma}=\frac{(@+2)-@}{t}",
        "3.10": r"y=\sqrt{\frac{p(1-p)}{n}}=\sqrt{\frac{(1/2)(1/2)}{4\cdot @\cdot t^2}}",
        "3.11": r"\sigma=\sqrt{4t^2\cdot\frac12\cdot\frac12}=t,\quad y=@\cdot\sigma",
        "3.12": r"y=\hat p=\frac{k}{n}=\frac{@+t}{20\cdot @}",
    }
    return expressions[unit].replace("@", str(b))
