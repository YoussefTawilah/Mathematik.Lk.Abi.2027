"""Rotierbare Punkt-Ebene-Grafiken mit maßstabsgleichen Koordinatenachsen."""
import numpy as np
import plotly.graph_objects as go
from surfaces import surface
from view3d import show

BLUE = '#39789f'
MINT = '#22846e'
GOLD = '#ad5319'
TEXT = '#394957'


def path(fig, coords, name, color, width=3, label=None):
    x,y,z = np.asarray(coords, dtype=float).reshape(-1,3).T
    fig.add_scatter3d(x=x,y=y,z=z,mode="markers+text" if label else "lines",
                      text=[label] if label else None, textposition="bottom left" if label and label.startswith("F") else "top center",
                      textfont=dict(size=16,color=TEXT), name=name,
                      marker=dict(size=9,color=color),line=dict(color=color,width=width),
                      hoverinfo="name+x+y+z",showlegend=False)


def lot_marks(fig, p, f, tangent, unit="LE", foot_label="F"):
    d=np.linalg.norm(p-f)
    path(fig,[p,f],"Lotstrecke",GOLD,9)
    path(fig,[f],"Lotfuß "+foot_label,MINT,label=foot_label)
    if d:
        normal=(p-f)/d
        side=tangent-normal*np.dot(normal,tangent)
        side/=np.linalg.norm(side)
        size=.17*d
        path(fig,[f+size*side,f+size*(side+normal),f+size*normal],"Rechter Winkel",TEXT,4)
    mid=(p+f)/2
    distance=f"{d:.2f}".rstrip("0").rstrip(".").replace(".",",")
    label = f"d = {distance} {unit}"
    path(fig, [mid], label, GOLD, label=label)


def diagram(task,reveal,unit="LE"):
    n,p,f=[np.asarray(v,dtype=float).reshape(3) for v in (task.n,task.p,task.foot)]
    normal=n/np.linalg.norm(n)
    u=np.cross(normal,np.eye(3)[np.argmin(abs(normal))])
    u/=np.linalg.norm(u)
    v=np.cross(normal,u)
    size=max(.72*np.linalg.norm(p-f),1.6)
    corners=np.array([f+size*(s*u+t*v) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]])
    fig=go.Figure(surface(corners,[[0,1,2,3]],"Ebene E",[BLUE]))
    path(fig,[p],"Punkt P",GOLD,label="P")
    if reveal:
        lot_marks(fig,p,f,u,unit)
    return fig


def display_plane(fig,key):
    show(fig, key)


def transfer_diagram(ex,reveal):
    paths={name:np.asarray([np.asarray(p,float).ravel() for p in points])
           for name,points,hidden in ex.traces if reveal or not hidden}
    fig=go.Figure()
    for name,pts in paths.items():
        if name.startswith("Ebene (") or name=="Dachdreieck":
            corners=pts[:3 if name=="Dachdreieck" else 4]
            color=MINT if name=="Ebene (H)" else BLUE
            mesh=surface(corners,[list(range(len(corners)))],name,[color])
            fig.add_trace(mesh)
        elif not name.startswith("Lot nach"):
            path(fig,pts,name,GOLD if name=="P" else MINT,label=name if len(pts)==1 else None)
    if reveal and "P" in paths:
        for which in ("E","H"):
            plane=paths.get(f"Ebene ({which})")
            if plane is None: continue
            p=paths["P"][0]
            u=plane[1]-plane[0]
            n=np.cross(u,plane[2]-plane[0])
            f=p-n*(n@(p-plane[0]))/(n@n)
            lot_marks(fig,p,f,u,foot_label=("F" if "Ebene (H)" not in paths else "F"+("₁" if which=="E" else "₂")))
    return fig
