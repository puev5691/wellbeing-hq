import math, struct, os
from collections import Counter, defaultdict
R=19.88; WALL=2.2; PITCH=31.23; DEPTH=0.60; WIDTH=1.60
N=320; HEIGHT=166.15; THICK=3.0; HOLE=3.4; DZ=0.25
v=[]; f=[]
n=round(HEIGHT/DZ)
for i in range(n+1):
    z=HEIGHT*i/n
    for j in range(N):
        a=2*math.pi*j/N
        q=(z-5-PITCH*j/N+PITCH/4)%(PITCH/2)-PITCH/4
        q/=math.sqrt(1+(PITCH/(2*math.pi*R))**2)
        r=R-DEPTH*(1-(abs(q)/(WIDTH/2))**2)**2 if abs(q)<WIDTH/2 else R
        v.append((r*math.cos(a),r*math.sin(a),z))
for i in range(n):
    for j in range(N):
        b=i*N+j; c=i*N+(j+1)%N; d=b+N; e=c+N
        f.extend(((b,c,e),(b,e,d)))
k=len(v)
for rad,z in ((R-WALL,THICK),(R-WALL,HEIGHT),(HOLE/2,0),(HOLE/2,THICK)):
    for j in range(N):
        a=2*math.pi*j/N; v.append((rad*math.cos(a),rad*math.sin(a),z))
for j in range(N):
    j1=(j+1)%N; ob=j; ob1=j1; ot=n*N+j; ot1=n*N+j1
    ib=k+j; ib1=k+j1; it=k+N+j; it1=k+N+j1
    hb=k+2*N+j; hb1=k+2*N+j1; ht=k+3*N+j; ht1=k+3*N+j1
    f.extend(((ib,it,it1),(ib,it1,ib1), (ob,hb,hb1),(ob,hb1,ob1),
              (ib,ib1,ht1),(ib,ht1,ht), (hb,ht,ht1),(hb,ht1,hb1),
              (ot,ot1,it1),(ot,it1,it)))
edges=Counter(); orient=defaultdict(int); volume=0
path=os.path.join(os.path.dirname(os.path.abspath(__file__)),'double_groove_tube_bottom_v2.stl')
with open(path,'wb') as out:
    out.write(b'double helix tube base v2 mm'.ljust(80,b'\0'));out.write(struct.pack('<I',len(f)))
    for a,b,c in f:
        for x,y in ((a,b),(b,c),(c,a)):
            key=tuple(sorted((x,y)));edges[key]+=1;orient[key]+=1 if x<y else -1
        p,q,r=v[a],v[b],v[c]
        cross=(q[1]*r[2]-q[2]*r[1],q[2]*r[0]-q[0]*r[2],q[0]*r[1]-q[1]*r[0]);volume+=sum(p[i]*cross[i] for i in range(3))/6
        out.write(struct.pack('<12fH',0,0,0,*p,*q,*r,0))
bad=sum(x!=2 for x in edges.values()); bad_orientation=sum(x!=0 for x in orient.values())
print('triangles:',len(f),'nonmanifold edges:',bad,'orientation errors:',bad_orientation,'volume mm3:',round(volume,2),'hole diameter:',HOLE,'base thickness:',THICK)
assert bad==0 and bad_orientation==0 and volume>0

