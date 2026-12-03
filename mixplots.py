"""Aufgabenansichten aus den bekannten Angaben, auch vor dem Aufdecken."""
import numpy as np
import plotly.graph_objects as go
import sympy as sp

from oberstufe import X


def analysis_curve(task, unit, t, b, label, *, solution=False):
    curves = {
        "1.1": ((t*X**2+b)/(b*X**2+1), -5, 5),
        "1.2": (X+t, b-3, b+3),
        "1.3": (t*X**2, 0, 2),
        "1.4": (t*X**2, 0, b),
        "1.5": (t*X**2+1, 0, b+1),
        "1.6": (t*X**b+3*X, -1, 1.3),
        "1.7": ((X+t)*(X+b), -b, 1),
        "1.8": ((t*X+b)**2, -b/t-1, 1),
        "1.9": (sp.exp(t*X)+b*sp.sin(X), -1, 1/t),
        "1.10": ((X-t)**2+b, t-3, t+3),
        "1.11": (X**3-t*X**2+b, -1, t+1),
        "1.12": (X**3-3*t**2*X+b, -2*t, 2*t),
        "1.14": (2*t*X, -2, 2),
        "1.15": (X**2-t, 0, b+1),
        "1.16": (t*X**2+X, 0, b+1),
        "1.17": ((X-t)**2+b*t, t-3, t+3),
        "1.18": (X*(2*t-X), 0, 2*t),
        "1.19": (b*X, -2, 2),
        "1.20": (t*sp.cos(b*X), 0, 2*sp.pi/b),
        "1.21": (t*X, 0, b),
        "1.22": (b*(X-t), 0, t+1),
        "1.23": (t*X, 0, b),
        "1.24": (b-2*X, 0, 1),
        "1.25": (t, 0, b),
    }
    expr,lo,hi=curves[unit]
    name={"1.4":"Bestand B","1.14":"f′","1.18":"Gartenfläche","1.19":"F′",
          "1.22":"I","1.24":"Rate r"}.get(unit,"f")
    if unit=="1.2":
        task.curve(name+label,expr,lo,b,solution=solution)
        task.curve(name+label,expr,b,hi,solution=solution)
        task.figures.append((solution,go.Scatter(x=[int(b)],y=[float(b+t)],mode="markers",
             marker=dict(symbol="circle",size=9,color="#111923",line=dict(color="#79CBFF",width=2)),
             name="Definitionslücke"+label)))
    else:
        task.curve(name+label,expr,lo,hi,solution=solution)


def model_preview(task,unit,kind,a,b,candidate,expr,mode_max):
    # Die Probekurven für die inverse Aufgabe sind unabhängig vom gesuchten t.
    if unit.startswith("1."):
        if unit=="1.23" and kind==0:
            return
        if kind==1:
            for trial in (1,mode_max+1):
                analysis_curve(task,unit,sp.Integer(trial),b,f" · Vergleich t={trial}")
        else:
            trial=a if kind==0 else candidate
            analysis_curve(task,unit,trial,b,"" if kind==0 else f" · Behauptung t={trial}")
        if kind != 0 and task.visual is None and (kind == 1 or candidate != a):
            analysis_curve(task,unit,a,b,f" · Lösung t={a}",solution=True)
        return
    if task.visual is not None and kind==0:
        return
    t,=expr.free_symbols
    discrete=unit.startswith("3.")
    values=np.arange(1,mode_max+2) if discrete else np.linspace(.5,mode_max+1,121)
    ys=sp.lambdify(t,expr,"numpy")(values)
    task.axis_titles=("Parameter t","Ergebnis y")
    task.figures.append((False,go.Scatter(x=values,y=ys,name="Ergebnis je Parameterwert",
        mode="markers" if discrete else "lines",marker=dict(size=8))))
