"""Plotly-Flächen mit festen Polygonen und konsistenter Außenorientierung."""
import numpy as np
import plotly.graph_objects as go

COLORS = ["#699bbd","#e6ad66","#65b49e","#ba8fb3","#7798cf","#d5c06b"]
LIGHT = dict(ambient=.45,diffuse=.78,specular=.12,roughness=.8)

def surface(points, polygons, name, colors=COLORS):
    vertices=np.asarray([tuple(map(float,p)) for p in points])
    center=vertices.mean(axis=0)
    triangles=[]
    shades=[]
    boundaries=[]
    for index, polygon in enumerate(polygons):
        face=list(polygon)
        a,b,c=vertices[face[:3]]
        if len(polygons)>1 and np.dot(np.cross(b-a,c-a),a-center)<0:
            face.reverse()
        boundaries.append(face)
        for j in range(1,len(face)-1):
            triangles.append([face[0],face[j],face[j+1]])
            shades.append(colors[index])
    i,j,k=zip(*triangles)
    return go.Mesh3d(x=vertices[:,0],y=vertices[:,1],z=vertices[:,2],
                     i=i,j=j,k=k,facecolor=shades,meta=dict(polygons=boundaries),
                     opacity=1,lighting=LIGHT,flatshading=True,name=name,
                     showlegend=False,hoverinfo="skip")
