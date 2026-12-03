"""Aufgabengetreue räumliche Modelle für das Wechseltraining."""
from dataclasses import dataclass
from math import hypot, sqrt

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from figure import diagram, display_plane, finish_scene, path
from geometry import Task as PlaneTask, Vec
from plot_style import BLUE, GOLD, MINT, fixed_chart
from surfaces import surface


@dataclass
class RaumModell:
    unit: str
    answer: int
    b: int
    kind: int
    candidate: int | None = None

    def parameter(self, reveal):
        if reveal or self.kind == 0:
            return self.answer
        return 1 if self.kind == 1 else self.candidate

    def objects(self, t, reveal):
        b = self.b
        fig = go.Figure()

        def line(name, points, color=BLUE):
            path(fig, points, name, color, 5)

        def point(name, xyz, color=GOLD):
            path(fig, [xyz], name, color, label=name)

        def plane(name, center, u, v, color=BLUE):
            c, u, v = map(np.asarray, (center, u, v))
            corners = [c+i*u+j*v for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
            mesh = surface(corners, [[0,1,2,3]], name, [color])
            mesh.opacity = .35
            fig.add_trace(mesh)
            path(fig, corners+[corners[0]], name+" · Rand", color, 1.5)

        def vector(name, tip, color):
            line(name, [(0,0,0),tip], color)
            point(name, tip, color)

        def circle(name, cx, radius, color=BLUE):
            angle = np.linspace(0, 2*np.pi, 181)
            coords = np.column_stack((cx+radius*np.cos(angle),radius*np.sin(angle),np.zeros_like(angle)))
            line(name,coords,color)

        if self.unit == "2.1":
            vector("u", (1,t,0), BLUE)
            vector("v", (0,b,1), MINT)
        elif self.unit == "2.2":
            line("g", [(1-t,-1,0),(1+(b+1)*t,b+1,0)])
            point("A",(1,0,0))
            if reveal: point("P",(1+b*t,b,0))
        elif self.unit == "2.3":
            plane("E",(0,1,b-t),(2,0,-2),(0,1,-t))
            if reveal: point("P",(0,1,b-t))
        elif self.unit == "2.4":
            line("g",[(-2,0,0),(t+2,0,0)])
            line("h",[(t,-2,0),(t,b+2,0)],MINT)
            if reveal: point("S",(t,0,0))
        elif self.unit == "2.5":
            s=t/b
            plane("E",(s,0,t),(2,0,0),(0,2,0))
            line("g",[(-1,0,-b),(s+1,0,t+b)],MINT)
            if reveal: point("S",(s,0,t))
        elif self.unit == "2.6":
            plane("E",(t,0,b),(2,-2,0),(0,0,2))
            plane("F",(t,0,b),(2,0,0),(0,2,0),MINT)
            if reveal: line("Schnittgerade",[(t-2,2,b),(t+2,-2,b)],GOLD)
        elif self.unit == "2.7":
            vector("u",(b,t,0),BLUE)
            vector("v",(1,0,0),MINT)
        elif self.unit == "2.10":
            extent=max(2,b*t/3)
            line("g",[(-extent,0,0),(extent,0,0)])
            line("h",[(0,-extent,b*t),(0,extent,b*t)],MINT)
            if reveal: line("Gemeinsames Lot",[(0,0,0),(0,0,b*t)],GOLD)
        elif self.unit == "2.11":
            circle("K",b,sqrt(t))
            point("M",(b,0,0))
            if reveal: line("Radius",[(b,0,0),(b+sqrt(t),0,0)],MINT)
        elif self.unit == "2.12":
            radius=hypot(t,b)
            circle("K",0,radius)
            line("g",[(-1.2*radius,b,0),(1.2*radius,b,0)],MINT)
            if reveal: line("Sehne",[(-t,b,0),(t,b,0)],GOLD)
        elif self.unit == "2.13":
            radius=hypot(t,b)
            circle("K₁",0,radius)
            circle("K₂",2*t,radius,MINT)
            if reveal:
                point("S₁",(t,b,0))
                point("S₂",(t,-b,0))
        elif self.unit == "2.14":
            px=hypot(b,t)
            circle("K",0,b)
            point("P",(px,0,0))
            if reveal:
                for sign in (-1,1):
                    line("Tangente",[(px,0,0),(b*b/px,sign*b*t/px,0)],MINT)
        else:
            raise ValueError(self.unit)
        return fig

    def display(self,key,reveal):
        from lernplots import Lot
        t=self.parameter(reveal)
        if not reveal and self.kind:
            prefix="Vergleichsmodell" if self.kind==1 else "Modell zur Behauptung"
            st.caption(f"{prefix} für t = {t}")
        if self.unit=="2.8":
            display_plane(diagram(PlaneTask(Vec([3,4,0]),Vec([t,0,self.b]),0),reveal),key)
            return
        if self.unit=="2.9":
            Lot((1,t,self.b),(0,0,0),(1,0,0)).display(key,reveal)
            return
        fig=self.objects(t,reveal)
        if int(self.unit.split(".")[1])>=11 and st.toggle("Draufsicht (2D)",key="top:"+key):
            flat=go.Figure()
            for trace in fig.data:
                flat.add_scatter(x=trace.x,y=trace.y,name=trace.name,mode=trace.mode,
                                 text=trace.text,textposition="top center",
                                 line=dict(color=trace.line.color),marker=dict(color=trace.marker.color))
            flat.update_yaxes(scaleanchor="x",scaleratio=1)
            fixed_chart(flat,"flat:"+key)
        else:
            display_plane(finish_scene(fig),key)
