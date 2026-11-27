"""Formal H1 full word, source price, real envelope and explicit bank mismatch."""
import json
from optimizer import Q
from common import check, OUTPUT

def hull(points):
    """Integer monotone-chain hull; only used to speed exact width checks."""
    p=sorted(set(points))
    def cross(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    lo=[]
    for z in p:
        while len(lo)>=2 and cross(lo[-2],lo[-1],z)<=0:
            lo.pop()
        lo.append(z)
    up=[]
    for z in reversed(p):
        while len(up)>=2 and cross(up[-2],up[-1],z)<=0:
            up.pop()
        up.append(z)
    return lo[:-1]+up[:-1]


def width_ratio(rows,n,Y,use_hull):
    den=3**rows[n-1]['O']
    points=[]
    for row in rows[:n]:
        factor=den//3**row['O']
        points.append((2**row['t']*factor,Y*den+row['v']*factor))
    final_value=points[-1][1]
    selected=hull(points) if use_hull else points
    best_num,best_den=0,1
    for i,(h,y) in enumerate(selected):
        for hh,yy in selected[:i]:
            num=abs(y*hh-yy*h)
            divisor=final_value*(h+hh)
            if num*best_den>best_num*divisor:
                best_num,best_den=num,divisor
    return Q(best_num,best_den),len(selected)


def five_control(N=256):
    Y=2**20+12
    check(Y%3==1,'five-chart bank residue')
    O,v,t=0,0,0
    for j in range(1,N+1):
        d=2+(j.bit_length()-1)//2
        h=Q(2**t,5**O)
        Pi=Y+Q(v,5**O)
        check(j<=h<2*j and Pi/h>=2**d,'five full real envelope')
        Onext=O+d
        tnext=(5**Onext*(j+1)-1).bit_length()
        g=tnext-t-d
        dnext=2+((j+1).bit_length()-1)//2
        check(g>=1 and g<Q(4*d,3)+2,'five exact gap bounds')
        check(3*dnext-2*tnext<3*d-2*t,'five formal pd anchors')
        check(3*dnext-2*g>Q(d,3)-4,'five tending-clearance bound')
        v=5**d*v+2**(t+d)*(2**g-1)
        O,t=Onext,tnext
    return dict(a=5,Y=Y,checked_anchors=N)


def run(N=4096):
    Y=2**20+4
    rows=[]
    O,v,t=0,0,0
    for j in range(1,N+1):
        d=2+(j.bit_length()-1)//2
        den=3**O
        check(t==(den*j-1).bit_length(),'exact balanced-clock definition')
        h=Q(2**t,den)
        S=Q(v,den)
        Pi=Y+S
        R=Pi/h
        check(j<=h<2*j,'linear clock envelope')
        check(Y+Q(j*(j+1)-2,4)<=Pi<=Y+j*(j+1)-2,'quadratic full price')
        check(R>=2**d,'full anchor real envelope')
        if j==2:
            check(R.denominator==1 and int(R)%4==2 and d==2,
                  'explicit failure of actual integer valuation at second anchor')
        row=dict(j=j,O=O,t=t,d=d,v=v,h=h,S=S,Pi=Pi,R=R)
        rows.append(row)
        Onext=O+d
        tnext=(3**Onext*(j+1)-1).bit_length()
        g=tnext-t-d
        dnext=2+((j+1).bit_length()-1)//2
        check(g>=1 and g<Q(2*d,3)+2,'exact even-gap bounds')
        check(dnext-d in (0,1),'unit depth increments')
        check(3*dnext-2*tnext<3*d-2*t,'strictly decreasing anchor score')
        clearance=3*dnext-2*g
        check(clearance>Q(5*d,3)-4,'tending clearance bound')
        row['g']=g
        row['clearance']=clearance
        vnext=3**d*v+2**(t+d)*(2**g-1)
        hnext=Q(2**tnext,3**Onext)
        check(Q(vnext,3**Onext)-S==(1-Q(1,2**g))*hnext,'full source deposit')
        Rnext=(3**d*R+2**d*(2**g-1))/2**(d+g)
        check(Rnext==(Y+Q(vnext,3**Onext))/hnext,'full affine word evolution')
        O,t,v=Onext,tnext,vnext
    for n in (8,16,32):
        k,h=width_ratio(rows,n,Y,True)
        full,_=width_ratio(rows,n,Y,False)
        check(k==full,'hull reduction against every pair')
    out=[]
    for n in (64,256,1024,4096):
        if n>N:
            continue
        k,h=width_ratio(rows,n,Y,True)
        if n>=1024:
            m=n//4
            check(rows[m-1]['Pi']<=Q(8,9)*rows[n-1]['Pi'],'early-window price fraction')
            check(k<=Q(8,9),'full continuous width below one')
        r=rows[n-1]
        out.append(dict(n=n,O=r['O'],t=r['t'],d=r['d'],g=r['g'],clearance=r['clearance'],
                        price_float=float(r['Pi']),state_float=float(r['R']),
                        width_ratio_float=float(k),hull_vertices=h))
        print(out[-1],flush=True)
    control=five_control()
    (OUTPUT / 'balanced_word.json').write_text(json.dumps(dict(Y=Y,checks=N,control=control,
          mismatch=dict(anchor=2,t=rows[1]['t'],formal_depth=rows[1]['d'],
                        real_state=str(rows[1]['R']),actual_depth=1),samples=out),indent=2)+'\n')
