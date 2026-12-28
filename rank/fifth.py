"""Infinitesimal motion of the two sets of fifth-root nodes."""
import verify_nodes as nd
from verify_nodes import Q,X,ZERO,row,p,det4,operate,grad
from vari import evaluation,hankel,Mat
from flint import nmod_poly as P
def fifth_motion(Yall,reverse):
    M=nd.M=nd.FIFTH[int(reverse)]
    Y=nd.Y=Yall%M
    nd.rr=nd.ss=ZERO
    x=list(map(Q,row))
    A1=2*Q(Y)/Q(X);B1=1/Q(X)
    y=[operate(A1,B1,u,v,'y'+str(i)) for i,(u,v) in enumerate(zip(x,x[1:]))]
    c=list(zip(y,y[1:]))
    if reverse:c=c[::-1]
    d=[v-u for u,v in c]
    t=[(Q(1),u,u*v) for u,v in c]
    v,w=[[d[i]*t[0][j]-d[0]*t[i][j] for j in range(3)] for i in [2,3]]
    Z=v[1]*w[2]-v[2]*w[1]
    A=(v[2]*w[0]-v[0]*w[2])/Z
    B=(v[0]*w[1]-v[1]*w[0])/Z
    z=[operate(A,B,u,v,'z'+str(i)) for i,(u,v) in enumerate(zip(y,y[1:]))]
    g=grad(A1,B1,A,B,x,y,z)
    for j in range(9):
        dx=[Q(int(i==j)) for i in range(9)]
        def dif(u,v,t,du,dv,a,b):
            return (dv-du-t*(a*du+b*(du*v+u*dv)))/(1+a*u+b*u*v)
        dy=[dif(u,v,t,r,s,A1,B1) for u,v,t,r,s in zip(x,x[1:],y,dx,dx[1:])]
        dz=[dif(u,v,t,r,s,A,B) for u,v,t,r,s in zip(y,y[1:],z,dy,dy[1:])]
        g.append(dz)
    if reverse:z=z[::-1];g=[v[::-1] for v in g]
    assert all(z[i]==z[0] for i in [2,3,4,5])
    assert all((z[i]-z[j]).unit() for i,j in [(0,1),(0,6),(1,6)])
    h=[[v[i]-v[0] for i in range(2,6)] for v in g]
    C=h[:4];D=det4(C)
    assert D.unit()
    velocities=[]
    for col in h[4:]:
        dot=Q(X**2)*det4([C[0],col,C[2],C[3]])/D
        assert not dot.y
        velocities.append(dot.x)
    return M,Y,velocities

def fifth_columns(H,G,Gu,Gv,Yall):
    def ev(H):
        co=H.to_dict()
        return nd.ev([P([int(co.get((i,j),0)) for i in range(57)],p) for j in range(57)],Y)%nd.M
    outputs=[]
    for reverse in (False,True):
        M,Y,vel=fifth_motion(Yall,reverse)
        a=ev(H.derivative(1).derivative(1))*pow(2,-1,p)%M
        b=ev(H.derivative(0).derivative(1))
        c=ev(H.derivative(0).derivative(0))*pow(2,-1,p)%M
        assert not ev(H) and not ev(H.derivative(0)) and not ev(H.derivative(1))
        disc=(b*b-4*a*c)%M
        assert disc.gcd(M)==1 and a.gcd(M)==1
        assert evaluation(G,M,Y)==Mat(321,9,p)
        P0=evaluation(Gu,M,Y)
        P1=evaluation(Gv,M,Y)
        # Trace across both branches, weighting first by 1 and then by slope.
        outputs.append([(P1*hankel(r*nd.inv(a)%M,M),
                         P0*hankel(r*nd.inv(a)%M,M)-P1*hankel(r*b*nd.inv(a*a%M)%M,M)) for r in vel])
    return outputs
