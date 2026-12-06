import math, struct, os, sys
from collections import Counter

OUT = os.path.dirname(os.path.abspath(__file__))
R=39.76/2
WALL=2.2
PITCH=31.23
DEPTH=0.60
WIDTH=1.60
THETA=320
DZ=0.25

def make(name,height):
    n=round(height/DZ); dz=height/n
    vertices=[]
    for i in range(n+1):
        z=i*dz
        for j in range(THETA):
            a=2*math.pi*j/THETA
            # Two starts 180 degrees apart; grooves continue through both ends.
            q=(z-5.0-PITCH*j/THETA+PITCH/4)%(PITCH/2)-PITCH/4
            # Distance normal to helix in the unrolled cylindrical surface.
            q=q/math.sqrt(1+(PITCH/(2*math.pi*R))**2)
            r=R-DEPTH*(1-(abs(q)/(WIDTH/2))**2)**2 if abs(q)<WIDTH/2 else R
            vertices.append((r*math.cos(a),r*math.sin(a),z))
    k=len(vertices)
    for z in (0.0,height):
        for j in range(THETA):
            a=2*math.pi*j/THETA
            vertices.append(((R-WALL)*math.cos(a),(R-WALL)*math.sin(a),z))
    faces=[]
    for i in range(n):
        for j in range(THETA):
            b=i*THETA+j; c=i*THETA+(j+1)%THETA; d=b+THETA; e=c+THETA
            faces.extend(((b,c,e),(b,e,d)))
    for j in range(THETA):
        j1=(j+1)%THETA; ob=j; ob1=j1; ot=n*THETA+j; ot1=n*THETA+j1
        ib=k+j; ib1=k+j1; it=k+THETA+j; it1=k+THETA+j1
        faces.extend(((ib,it,it1),(ib,it1,ib1),(ob,ib,ib1),(ob,ib1,ob1),(ot,ot1,it1),(ot,it1,it)))
    edges=Counter()
    volume=0.0
    path=os.path.join(OUT,name+'.stl')
    with open(path,'wb') as f:
        f.write(b'Preliminary double helix jig, millimetres'.ljust(80,b'\0'));f.write(struct.pack('<I',len(faces)))
        for a,b,c in faces:
            for x,y in ((a,b),(b,c),(c,a)):edges[tuple(sorted((x,y)))]+=1
            v0,v1,v2=vertices[a],vertices[b],vertices[c]
            cross=(v1[1]*v2[2]-v1[2]*v2[1],v1[2]*v2[0]-v1[0]*v2[2],v1[0]*v2[1]-v1[1]*v2[0])
            volume+=sum(v0[i]*cross[i] for i in range(3))/6
            f.write(struct.pack('<12fH',0,0,0,*v0,*v1,*v2,0))
    bad=sum(1 for v in edges.values() if v!=2)
    print(f'{name}: height={height:.2f} mm, faces={len(faces)}, nonmanifold_edges={bad}, signed_volume={volume:.2f} mm3, file={os.path.getsize(path)} bytes')
    assert bad==0 and volume>0

if __name__=='__main__':
    make('test_ring',20.0)
    make('double_groove_tube',166.15)

