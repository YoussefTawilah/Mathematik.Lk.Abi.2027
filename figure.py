import numpy as np
from surfaces import surface
import plotly.graph_objects as go


def diagram(task, reveal):
    n = np.array(task.n, dtype=float).ravel()
    p = np.array(task.p, dtype=float).ravel()
    center = n * float(task.k) / np.dot(n, n)
    axis = np.eye(3)[np.argmin(abs(n))]
    u = np.cross(n, axis)
    u /= np.linalg.norm(u)
    v = np.cross(n / np.linalg.norm(n), u)
    size = np.linalg.norm(p - center) + 2
    corners = np.array([center + size * (s*u + t*v)
                        for s, t in [(-1,-1), (1,-1), (1,1), (-1,1)]])
    fig = go.Figure(surface(corners,[[0,1,2,3]],"Ebene E",["#65b49e"]))

    def points(coords, label, color, mode):
        x, y, z = np.array(coords).T
        fig.add_scatter3d(x=x, y=y, z=z, mode=mode, name=label,
                          marker=dict(size=6, color=color),
                          line=dict(width=6, color=color))

    points([p], 'Punkt P', '#ad5319', 'markers')
    if reveal:
        f = np.array(task.foot, dtype=float).ravel()
        points([f,p], 'Lotstrecke', '#473988', 'lines')
        points([f], 'Lotfuß F', '#473988', 'markers')
    fig.update_layout(scene=dict(aspectmode='data'), height=430,
                      margin=dict(t=5,l=0,r=0,b=0), legend=dict(orientation='h'))
    return fig
