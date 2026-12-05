"""Aufgabenbezogene Darstellungen mit festen Koordinaten und interaktiven Ansichten."""

from dataclasses import dataclass
from math import comb, erf, sqrt, pi
import numpy as np
import plotly.graph_objects as go
import sympy as sp

from plot_style import BG, BLUE, MINT as TEAL, GOLD as ORANGE, fixed_chart
from geometry import Task as PlaneTask
GRAY = "#9AABB5"


@dataclass
class Area:
    x: object
    f: object
    g: object
    cuts: tuple

    def figure(self, absolute, reveal):
        fig = go.Figure()
        values = []
        for lo, hi in zip(self.cuts, self.cuts[1:]):
            xs = np.linspace(float(lo), float(hi), 101)

            def samples(expr):
                return np.broadcast_to(sp.lambdify(self.x, expr, "numpy")(xs), xs.shape)

            upper, lower = samples(self.f), samples(self.g)
            contribution = sp.integrate(self.f - self.g, (self.x, lo, hi))
            sign = 1 if contribution >= 0 else -1
            color = TEAL if absolute or sign > 0 else ORANGE
            fig.add_scatter(
                x=np.r_[xs, xs[::-1]],
                y=np.r_[upper, lower[::-1]],
                mode="lines",
                line=dict(width=0),
                fill="toself",
                fillcolor=color,
                fillpattern=dict(
                    shape="/" if sign > 0 else "\\",
                    solidity=0.18,
                    fgcolor=color,
                    bgcolor="rgba(170,190,195,.17)",
                ),
                hoverinfo="skip",
                showlegend=False,
            )
            mid = len(xs) // 2
            fig.add_annotation(
                x=xs[mid],
                y=(upper[mid] + lower[mid]) / 2,
                text="+" if absolute or sign > 0 else "−",
                bgcolor=BG,
                font=dict(color=color, size=17),
                showarrow=False,
            )
            values.append(abs(contribution) if absolute else contribution)
        xs = np.linspace(float(self.cuts[0]), float(self.cuts[-1]), 1601)
        for expr, name, color in [(self.f, "f", BLUE), (self.g, "g", ORANGE)]:
            if name == "g" and expr == 0:
                continue
            ys = np.broadcast_to(sp.lambdify(self.x, expr, "numpy")(xs), xs.shape)
            fig.add_scatter(
                x=xs, y=ys, name=name, mode="lines", line=dict(color=color, width=3)
            )
        if reveal:
            fig.update_layout(
                title_text=("Flächeninhalt" if absolute else "Flächenbilanz")
                + " = "
                + str(sum(values))
            )
        return fig


@dataclass
class Binomial:
    n: int
    p: float
    low: int
    high: int

    def figure(self, reveal):
        ks = list(range(self.n + 1))
        heights = [
            100 * comb(self.n, k) * self.p**k * (1 - self.p) ** (self.n - k) for k in ks
        ]
        mask = [self.low <= k <= self.high for k in ks]
        label = (
            f"X = {self.low}"
            if self.low == self.high
            else f"{self.low} ≤ X ≤ {self.high}"
        )
        fig = go.Figure()
        for selected, name in [(True, label), (False, "Übrige Trefferzahlen")]:
            idx = [k for k in ks if mask[k] == selected]
            if idx:
                fig.add_bar(
                    x=idx,
                    y=[heights[k] for k in idx],
                    name=name,
                    width=0.76,
                    marker=dict(
                        color=TEAL if selected else GRAY,
                        pattern_shape="/" if selected else "",
                    ),
                    hovertemplate="Trefferzahl %{x}<br>%{y:.2f} %<extra></extra>",
                )
        fig.update_layout(
            barmode="overlay",
            xaxis_title="Trefferzahl k",
            yaxis_title="Wahrscheinlichkeit (%)",
        )
        if reveal:
            fig.update_layout(
                title_text=f"P({label}) = {sum(h for k, h in enumerate(heights) if mask[k]):.2f} %"
            )
        return fig


@dataclass
class Normal:
    mu: float
    sigma: float
    low: float
    high: float
    unit: str = ""

    def figure(self, reveal):
        def density(x):
            return (
                100
                * np.exp(-0.5 * ((x - self.mu) / self.sigma) ** 2)
                / (self.sigma * sqrt(2 * pi))
            )

        xs = np.linspace(
            min(self.mu - 4 * self.sigma, self.low),
            max(self.mu + 4 * self.sigma, self.high),
            1601,
        )
        event = np.linspace(self.low, self.high, 801)
        fig = go.Figure()
        fig.add_scatter(
            x=event,
            y=density(event),
            fill="tozeroy",
            fillpattern=dict(shape="/", fgcolor=TEAL),
            fillcolor="rgba(0,117,107,.22)",
            line=dict(color=TEAL),
            name="Gewähltes Intervall",
            mode="lines",
        )
        fig.add_scatter(
            x=xs,
            y=density(xs),
            line=dict(color=BLUE, width=3),
            name="Normaldichte",
            mode="lines",
        )
        for bound in (self.low, self.high):
            fig.add_shape(
                type="line",
                x0=bound,
                x1=bound,
                y0=0,
                y1=density(bound),
                line=dict(color=TEAL, dash="dot"),
            )
        fig.update_layout(
            xaxis_title=f"Messwert ({self.unit})" if self.unit else "x",
            yaxis_title=f"Dichte (% pro {self.unit or 'Einheit'})",
        )
        if reveal:
            mass = 50 * (
                erf((self.high - self.mu) / (sqrt(2) * self.sigma))
                - erf((self.low - self.mu) / (sqrt(2) * self.sigma))
            )
            fig.update_layout(
                title_text=f"P({self.low:g} ≤ X ≤ {self.high:g}) = {mass:.2f} %"
            )
        return fig


@dataclass
class Lot:
    point: object
    anchor: object
    direction: object
    initial: float = 0
    segment: tuple | None = None

    def coordinates(self):
        p, a, u = [
            np.asarray(v, dtype=float).reshape(3)
            for v in (self.point, self.anchor, self.direction)
        ]
        foot_t = float((p - a) @ u / (u @ u))
        return p, a, u, foot_t

    def display(self, key, reveal):
        import streamlit as st
        from view3d import show

        p, a, u, t0 = self.coordinates()
        lo, hi = (
            min(-3, int(np.floor(t0)) - 3, int(self.initial) - 2),
            max(3, int(np.ceil(t0)) + 3, int(self.initial) + 2),
        )
        t = st.slider(
            "Punkt Q auf der Geraden verschieben",
            float(lo),
            float(hi),
            float(self.initial),
            0.1,
            key="lot:" + key,
        )
        q = a + t * u
        fig = go.Figure()

        def trace(name, points, color, mode="lines"):
            x, y, z = np.array(points).T
            fig.add_scatter3d(
                x=x,
                y=y,
                z=z,
                name=name,
                mode=mode,
                line=dict(color=color, width=5),
                marker=dict(color=color),
            )

        trace("g", [a + lo * u, a + hi * u], BLUE)
        if self.segment is not None:
            start, end = self.segment
            trace("Zulässiger Abschnitt", [a+start*u,a+end*u], TEAL)
            trace("Abschnittsende", [a+end*u], TEAL, "markers")
            if reveal:
                nearest = a + np.clip(t0,start,end)*u
                trace("Kürzester zulässiger Anschluss", [p,nearest], ORANGE)
        trace("P", [p], BLUE, "markers")
        trace("Q", [q], ORANGE, "markers")
        trace("PQ", [p, q], ORANGE)
        st.caption(
            f"Streckenlänge PQ bei Parameter {t:g} · {np.linalg.norm(p - q):.2f} LE"
        )
        if reveal:
            f = a + t0 * u
            trace("F", [f], TEAL, "markers")
            trace("Lot PF", [p, f], TEAL)
            if np.linalg.norm(p - f) > 1e-8:
                scale = min(0.16 * np.linalg.norm(p - f), 0.55 * np.linalg.norm(u))
                e = scale * u / np.linalg.norm(u)
                v = scale * (p - f) / np.linalg.norm(p - f)
                trace("90°", [f + e, f + e + v, f + v], TEAL)
        show(fig, key)


def draw(spec, key, reveal):
    import streamlit as st
    from figure import diagram, display_plane

    from raummodelle import RaumModell
    from pruefungsmodelle import Raumskizze
    if isinstance(spec, (RaumModell, Raumskizze)):
        spec.display(key,reveal)
        return
    if isinstance(spec, PlaneTask):
        display_plane(diagram(spec,reveal),key)
        return
    if isinstance(spec, Lot):
        spec.display(key, reveal)
        return
    if isinstance(spec, Area):
        selection = st.radio(
            "Flächenansicht",
            ["Flächenbilanz", "Flächeninhalt"],
            horizontal=True,
            key="area:" + key,
        )
        fig = spec.figure(selection == "Flächeninhalt", reveal)
        fig.update_layout(xaxis_title="x", yaxis_title="Funktionswert")
    else:
        fig = spec.figure(reveal)
    fig.update_layout(height=420,margin=dict(t=54 if reveal else 14,b=10))
    fixed_chart(fig,"lernplot:"+key)
