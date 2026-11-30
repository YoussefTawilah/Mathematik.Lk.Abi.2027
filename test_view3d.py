from circles import circles,circle_plot
from geometry import FREE
from exam import exam
from geometry import AID
from basics import chart
from view3d import style_scene

def test_circle_views():
    task=circles("Kreistangenten",FREE,16)
    fig=style_scene(circle_plot(task,False),"K")
    assert fig.layout.scene.dragmode=="orbit"
    assert all(t.type=="scatter3d" and set(t.z)=={0} for t in fig.data)
    assert all(t.type=="scatter" for t in circle_plot(task,False,flat=True).data)
    for axis in ("xaxis","yaxis","zaxis"):
        lo,hi=fig.layout.scene[axis].range
        assert hi>lo

def test_solid_faces():
    fig=chart(exam(AID,18),False)
    assert any(t.type=="mesh3d" and len(t.i)==4 for t in fig.data)

def test_quader_faces_and_boundaries():
    import numpy as np
    from basics import exercise
    fig=chart(exercise("Punkte und Körper im Raum",FREE,3),False)
    mesh=next(t for t in fig.data if t.type=="mesh3d")
    assert mesh.opacity==1 and mesh.flatshading
    assert len(set(mesh.facecolor))==6
    vertices=np.column_stack((mesh.x,mesh.y,mesh.z))
    edges=set()
    for face in mesh.meta["polygons"]:
        a,b,c=vertices[face[:3]]
        assert np.dot(np.cross(b-a,c-a),a-vertices.mean(axis=0))>0
        for a,b in zip(face,face[1:]+face[:1]):
            edges.add(tuple(sorted((a,b))))
    assert len(edges)==12
