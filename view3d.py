"""Gemeinsame Darstellung und Bedienung der interaktiven Raumgrafiken."""
import numpy as np
import streamlit as st
from pathlib import Path
from streamlit.components.v1 import declare_component

orbit_canvas = declare_component("mathe_orbit", path=str(Path(__file__).with_name("orbit")))


def style_scene(fig, revision):
    # Gleiche Einheiten auf allen Achsen, auch bei ebenen Figuren.
    coords = np.concatenate([
        np.column_stack((trace.x, trace.y, trace.z)).astype(float)
        for trace in fig.data
    ])
    coords = np.vstack([coords, np.zeros(3)])
    widths = np.ptp(coords, axis=0)
    span = max(float(max(widths)), 1.0)
    center = (coords.min(axis=0) + coords.max(axis=0)) / 2
    scene = dict(
        dragmode="orbit", aspectmode="cube", uirevision=revision,
        camera=dict(up=dict(x=0,y=0,z=1), projection=dict(type="perspective"), eye=dict(x=1.48, y=1.68, z=1.18)),
    )
    for i, axis in enumerate("xyz"):
        scene[axis+"axis"] = dict(
            title=axis, range=[center[i]-.57*span, center[i]+.57*span],
            showbackground=False, backgroundcolor=["#e8eff5","#eef4f3","#dde9ed"][i],
            gridcolor="white", zerolinecolor="#76858b", color="#334e57",
            tick0=0, dtick=max(1,int(np.ceil(span/6))), showspikes=False,
        )
    fig.update_layout(scene=scene, height=510, uirevision=revision,
                      margin=dict(l=0,r=0,t=8,b=0))
    return fig


def show(fig,revision,flat=False):
    if flat:
        integer_axes(fig)
        st.plotly_chart(fig,width="stretch",key="flat:"+revision,
                        config=dict(displayModeBar=True,displaylogo=False,scrollZoom=True))
        st.caption("Draufsicht · Mausrad zum Zoomen")
        return
    traces=[]
    has_solid=any(t.name in ("Quaderflächen","Pyramidenflächen") for t in fig.data)
    mesh_names={t.name for t in fig.data if t.type=="mesh3d"}
    for trace in fig.data:
        if trace.type=="scatter3d" and trace.name in mesh_names:
            continue
        points=np.column_stack((trace.x,trace.y,trace.z)).astype(float).tolist()
        data=dict(name=trace.name,points=points)
        if trace.type=="mesh3d":
            polygons=trace.meta["polygons"]
            colors=iter(trace.facecolor)
            data["polygons"]=polygons
            data["colors"]=[]
            for face in polygons:
                data["colors"].append(next(colors))
                for _ in range(len(face)-3):
                    next(colors)
        else:
            data["mode"]=trace.mode
            data["color"]=trace.line.color or trace.marker.color
            # Polygonkanten kommen aus dem Tiefentest. Doppelte Linien vermeiden.
            if trace.name.startswith("Ebene (") or (has_solid and trace.name in
                    ("Grundfläche","Boden","Seitenkanten","Kanten","AB","AC","AD")):
                if "markers" not in trace.mode:
                    continue
                data["mode"]="markers"
        traces.append(data)
    xyz=np.concatenate([t["points"] for t in traces])
    xyz=np.vstack([xyz,np.zeros(3)])
    center=(xyz.max(axis=0)+xyz.min(axis=0))/2
    span=max(1.0,float(np.ptp(xyz,axis=0).max()))
    orbit_canvas(traces=traces,center=center.tolist(),span=span,revision=revision,
                 key="orbit:"+revision,default=None)
    st.caption("Punkt, Gerade oder Fläche antippen für Koordinaten (x | y | z) · Ziehen zum Drehen · Mausrad zum Zoomen · Helle gestrichelte Kanten liegen hinter einer Fläche")

def integer_axes(fig):
    for axis, update in (("x", fig.update_xaxes), ("y", fig.update_yaxes)):
        values = [float(v) for trace in fig.data for v in getattr(trace, axis) if v is not None and np.isfinite(v)]
        lo, hi = min([0, *values]), max([0, *values])
        step = max(1, int(np.ceil((hi-lo)/8)))
        pad = max(.08*(hi-lo), .2)
        update(range=[lo-pad, hi+pad], tick0=0, dtick=step, tickformat="d", hoverformat=".5~g",
               zeroline=True, zerolinewidth=2, zerolinecolor="#647786")
