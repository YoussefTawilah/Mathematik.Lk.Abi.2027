"""Rotierbare Punkt-Ebene-Grafiken mit maßstabsgleichen Koordinatenachsen."""
import numpy as np
import plotly.graph_objects as go
import streamlit as st
from plot_style import BG, TEXT, BLUE, MINT, GOLD
from surfaces import surface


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
    fig.add_scatter3d(x=[mid[0]],y=[mid[1]],z=[mid[2]],mode="text",text=[f"d = {distance} {unit}"],
                      textposition="middle right",textfont=dict(size=15,color=GOLD),
                      name="Abstand",showlegend=False,hoverinfo="skip")


def finish_scene(fig, normal=None):
    points=np.vstack([np.zeros((1,3))]+[np.column_stack((t.x,t.y,t.z)).astype(float) for t in fig.data])
    low,high=points.min(axis=0),points.max(axis=0)
    span=max(float(max(high-low)),1.)
    mid=(low+high)/2
    layout={}
    eye=np.array([1.38,1.52,1.05])
    if normal is not None:
        n=normal/np.linalg.norm(normal)
        # Keep the plane oblique and all three projected axes distinguishable.
        candidates=[np.array([x,y,.95]) for x in (-1.6,-1.15,1.15,1.6)
                    for y in (-1.6,-1.15,1.15,1.6)]
        eye=min(candidates,key=lambda v:abs(abs(n@v)/np.linalg.norm(v)-.63))
    for i,(axis,title) in enumerate(zip("xyz",("x₁","x₂","x₃"))):
        lo,hi=mid[i]-.65*span,mid[i]+.65*span
        e=np.eye(3)[i]
        end=(hi-.085*span)*e
        path(fig,[lo*e,end],title,"#9DB4C9",5)
        fig.add_cone(x=[end[0]],y=[end[1]],z=[end[2]],u=[e[0]],v=[e[1]],w=[e[2]],
                     anchor="tip",sizemode="absolute",sizeref=.065*span,
                     colorscale=[[0,TEXT],[1,TEXT]],showscale=False,hoverinfo="skip",showlegend=False)
        label=end+.045*span*e
        fig.add_scatter3d(x=[label[0]],y=[label[1]],z=[label[2]],mode="text",text=[title],
                          textfont=dict(size=17,color=TEXT),showlegend=False,hoverinfo="skip")
        step=max(1,int(np.ceil(span/3)))
        ticks=[v for v in range(int(np.ceil(lo/step))*step,int(hi)+1,step)
               if v and lo+.07*span<v<hi-.18*span]
        if ticks:
            coords=np.outer(ticks,e)
            fig.add_scatter3d(x=coords[:,0],y=coords[:,1],z=coords[:,2],mode="markers+text",
                              marker=dict(size=2,color=TEXT),text=list(map(str,ticks)),
                              textposition="bottom center",textfont=dict(size=14,color="#CBDAE6"),
                              showlegend=False,hoverinfo="skip")
        layout[axis+"axis"]=dict(range=[lo,hi],autorange=False,title="",showbackground=False,
                                  showticklabels=False,showgrid=False,showline=False,zeroline=False,tick0=0,
                                  dtick=max(1,int(np.ceil(span/4))),tickformat="d",
                                  tickfont=dict(size=14,color="#CBDAE6"),showspikes=False)
    annotations=[]
    for trace in fig.data:
        if trace.type=="scatter3d" and trace.mode=="markers+text" and trace.name:
            annotations.append(dict(x=trace.x[0],y=trace.y[0],z=trace.z[0],text=trace.text[0],
                                    xshift=12,yshift=12,showarrow=False,bgcolor=BG,
                                    font=dict(size=16,color=TEXT)))
            trace.mode="markers"
    fig.update_layout(template="plotly_dark",paper_bgcolor=BG,font=dict(size=15,color=TEXT),
                      height=425,margin=dict(l=0,r=0,t=0,b=0),showlegend=False,
                      scene=dict(**layout,annotations=annotations,bgcolor=BG,aspectmode="cube",dragmode="orbit",
                                 camera=dict(up=dict(x=0,y=0,z=1),eye=dict(zip("xyz",eye)))))
    return fig


def diagram(task,reveal,unit="LE"):
    n,p,f=[np.asarray(v,dtype=float).reshape(3) for v in (task.n,task.p,task.foot)]
    normal=n/np.linalg.norm(n)
    u=np.cross(normal,np.eye(3)[np.argmin(abs(normal))])
    u/=np.linalg.norm(u)
    v=np.cross(normal,u)
    size=max(.72*np.linalg.norm(p-f),1.6)
    corners=np.array([f+size*(s*u+t*v) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]])
    fig=go.Figure(surface(corners,[[0,1,2,3]],"Ebene E",[BLUE]))
    fig.data[0].opacity=.35
    path(fig,[*corners,corners[0]],"Rand E",BLUE,1.5)
    path(fig,[p],"Punkt P",GOLD,label="P")
    if reveal:
        lot_marks(fig,p,f,u,unit)
    return finish_scene(fig,normal)


def display_plane(fig,key):
    revision=st.session_state.get("camera:"+key,0)
    if st.button("Startansicht",key="home:"+key):
        revision+=1
        st.session_state["camera:"+key]=revision
    fig.update_layout(uirevision=f"{key}:{revision}")
    st.plotly_chart(fig,width="stretch",theme=None,key=f"plane:{key}:{revision}",
                    config=dict(displayModeBar=False,scrollZoom=False,responsive=True))


def transfer_diagram(ex,reveal):
    paths={name:np.asarray([np.asarray(p,float).ravel() for p in points])
           for name,points,hidden in ex.traces if reveal or not hidden}
    fig=go.Figure()
    for name,pts in paths.items():
        if name.startswith("Ebene (") or name=="Dachdreieck":
            corners=pts[:3 if name=="Dachdreieck" else 4]
            color=MINT if name=="Ebene (H)" else BLUE
            mesh=surface(corners,[list(range(len(corners)))],name,[color])
            mesh.opacity=.35
            fig.add_trace(mesh)
            path(fig,[*corners,corners[0]],name+" · Rand",color,1.5)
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
    return finish_scene(fig)
