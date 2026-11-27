"""Exact finite-divisor reduction and an uncapped two-dimensional box solver.

The divisor bound applies to nonparallel F,O. Parallel forms require the
separate primitive odd-difference test. No uniform source selector is claimed.
"""

from evidence_support import OUT, ASSETS, require
from fractions import Fraction as F
from pathlib import Path
import json
import math
import random
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import even_image as old
sys.set_int_max_str_digits(0)


def phi(v,t):
    return v[0]*(1-t)+v[1]*t


def det(v,w):
    return v[0]*w[1]-v[1]*w[0]


def solve_box(f0,w1,w2,box,tl,th):
    """Complete affine-lattice intersection with two strict affine strips.

    Gauss reduction plus Babai either finds a point in the inscribed circle,
    or bounds the second-coordinate radius by sqrt(7/6)<2. For each of at
    most six second coordinates, solve the first-coordinate open interval
    directly. No coefficient or enumeration cap is used.
    """
    require((tl<th and det(w1,w2)), 'exact obligation at line 35')
    require((box[0]<box[1] and box[2]<box[3]), 'exact obligation at line 36')
    cl,ch=(box[0]+box[1])/2,(box[2]+box[3])/2
    rl,rh=(box[1]-box[0])/2,(box[3]-box[2])/2
    def coords(v):
        return phi(v,tl)/rl,phi(v,th)/rh
    def dot(v,w):
        a,b=coords(v),coords(w)
        return a[0]*b[0]+a[1]*b[1]
    u,v=old.gauss_reduce(w1,w2,dot)
    cu,cv=coords(u),coords(v)
    c0=coords(f0)
    target=(cl/rl-c0[0],ch/rh-c0[1])
    nu=dot(u,u); h2=dot(v,v)-dot(u,v)**2/nu
    require((nu>0 and h2>=3*nu/4), 'exact obligation at line 49')
    be=det(cu,target)/det(cu,cv)
    y2=round(be)
    rem=tuple(target[i]-y2*cv[i] for i in (0,1))
    al=(rem[0]*cu[0]+rem[1]*cu[1])/nu
    y1=round(al)
    point=tuple(f0[i]+y1*u[i]+y2*v[i] for i in (0,1))
    if old.inside(point,box,tl,th):
        return point,{"method":"Babai","lines":1}
    require((nu+h2>=4), 'exact obligation at line 58')
    require((h2>=F(12,7)), 'exact obligation at line 59')
    checked=0
    for y2 in range(math.floor(be)-2,math.ceil(be)+3):
        checked+=1
        base=tuple(f0[i]+y2*v[i] for i in (0,1))
        low=high=None
        possible=True
        for t,L,H in ((tl,box[0],box[1]),(th,box[2],box[3])):
            z,slope=phi(base,t),phi(u,t)
            if not slope:
                if not L<z<H:
                    possible=False
                    break
                continue
            a,b=sorted(((L-z)/slope,(H-z)/slope))
            low=a if low is None else max(low,a)
            high=b if high is None else min(high,b)
        if possible and low is not None and low<high:
            y1=math.floor(low)+1
            if y1<high:
                point=tuple(base[i]+y1*u[i] for i in (0,1))
                require((old.inside(point,box,tl,th)), 'exact obligation at line 80')
                return point,{"method":"exact line interval","lines":checked}
    require((checked<=6), 'exact obligation at line 82')
    return None,{"method":"empty exact line intervals","lines":checked}


def bound(o,tl,th,kappa=1):
    g=math.gcd(*o)
    require((g), 'exact obligation at line 88')
    Z=(abs(phi(o,tl))+abs(phi(o,th)))/(th-tl)
    E=max(abs(phi(o,tl)),abs(phi(o,th)))/g
    return Z,E


def test_solver():
    rng=random.Random(2991)
    counts={"cases":0,"hits":0,"empty":0,"max_lines":0}
    for _ in range(2500):
        a,c=rng.randint(1,12),rng.randint(1,12)
        b=rng.randint(-10,10)
        f0=(rng.randint(-10,10),rng.randint(-10,10))
        w1,w2=(a,b),(0,c)
        l0,l1=F(rng.randint(-25,25),3),F(rng.randint(-25,25),3)
        box=(l0,l0+F(rng.randint(1,45),7),l1,l1+F(rng.randint(1,45),7))
        got,stats=solve_box(f0,w1,w2,box,F(0),F(1))
        # Independent complete enumeration from the triangular integer basis.
        hits=[]
        jl=math.floor((box[0]-f0[0])/a)+1
        jh=math.ceil((box[1]-f0[0])/a)-1
        for j in range(jl,jh+1):
            kl=math.floor((box[2]-f0[1]-b*j)/c)+1
            kh=math.ceil((box[3]-f0[1]-b*j)/c)-1
            if kl<=kh:
                hits.append((f0[0]+a*j,f0[1]+b*j+c*kl))
        require(((got is not None)==bool(hits)), 'exact obligation at line 114')
        if got is not None:
            j=F(got[0]-f0[0],a)
            require((j.denominator==1), 'exact obligation at line 117')
            require((F(got[1]-f0[1]-b*j,c).denominator==1), 'exact obligation at line 118')
        counts["cases"]+=1
        counts["hits" if hits else "empty"]+=1
        counts["max_lines"]=max(counts["max_lines"],stats["lines"])
    # An extremely short primitive vector makes direct coefficient-radius
    # enumeration inappropriate; exact line intervals remain complete.
    N=10**60
    got,stats=solve_box((0,0),(1,0),(0,N),
                        (F(1,3),F(2,3),F(1,3),F(N)+F(1,3)),F(0),F(1))
    require((got is None), 'exact obligation at line 127')
    counts["anisotropic_empty_case"]=stats
    # A strip cuts a corner but its closest point to the box center is
    # outside the box. A cap of six steps along the very short lattice
    # direction misses every point, although the exact line interval hits.
    N=10**6
    f0=(13*N//10,0); u=(1,-2); v=(0,10*N)
    box=tuple(map(F,(-N,N,-N,N)))
    got,stats=solve_box(f0,u,v,box,F(0),F(1))
    require((got is not None and old.find_point(f0,u,v,box,F(0),F(1),limit=6) is None), 'exact obligation at line 136')
    counts["capped_radius_counterexample"]={"f0":f0,"u":u,"v":v,
                                            "box":list(map(str,box)),"point":got,"solver":stats}
    return counts


def native_divisors(limit):
    return [a for a in old.natives(math.ceil(limit)) if a<limit]


def negative_rank_two():
    # C=19+4Z, x_0=X and x_1=(3X+1)/2 are both odd on C.
    # O=x_1-x_0=(X+1)/2 gives o=(10,12). I=[97/5,113/5]
    # has t endpoints 1/10,9/10 and misses C.
    o=(10,12); tl,th=F(1,10),F(9,10)
    Z,E=bound(o,tl,th)
    require((Z==F(55,2) and E==F(59,10)>1), 'exact obligation at line 152')
    # This is the entire even affine image, larger than any even-flow coset.
    fbase=(0,0); basis=[(2,0),(0,2)]
    checked=compatible=0
    for a in native_divisors(2*Z):
        for b in native_divisors(Z):
            checked+=1
            box=old.box_for(a,b,o,tl,th)
            if box is None:
                continue
            target=old.crt_target(a,b,o)
            if target is None:
                continue
            coset=old.coset_basis(fbase,basis,target,math.lcm(a,2*b))
            if coset is None:
                continue
            compatible+=1
            got,_=solve_box(*coset,box,tl,th)
            require((got is None), 'exact obligation at line 170')
    # Full nonnative content DOES allow the standard two projections.
    f=(-20,0); shifted=(0,12)
    require((all(2*shifted[i]==f[i]+2*o[i] for i in (0,1))), 'exact obligation at line 173')
    require((max(abs(phi(f,t)) for t in (tl,th))<20), 'exact obligation at line 174')
    require((max(abs(phi(shifted,t)) for t in (tl,th))<12), 'exact obligation at line 175')
    require((old.native_part(math.gcd(*f))==4), 'exact obligation at line 176')
    return {"class":[19,4],"paid_local_interval":["97/5","113/5"],
            "odd_rows":"x0=X, x1=(3X+1)/2, O=x1-x0",
            "odd_vector":o,"entire_affine_image":"2Z^2", "Z":str(Z),"E":str(E),
            "divisor_pairs_checked":checked,"compatible_strip_problems":compatible,
            "joint_native_strict_solution":False,
            "nonnative_projection_divisors":[20,12],
            "scope":"actual ordinary local two-odd-row model; no ordinary closed countercycle asserted"}


def retained_witness():
    record=json.loads((ASSETS / "rank_two_witness.json").read_text())[0]
    rows={i:(F(a),F(b)) for i,a,b in record["rows"]}
    r,Q=map(int,record["class"]); lo,hi=map(F,record["paid_interval"])
    m=r+Q*math.floor((lo-r)/Q)
    tl,th=(lo-m)/Q,(hi-m)/Q
    odd=tuple(rows[-604][i]-rows[-507][i] for i in (0,1))
    o=tuple(int(odd[0]*x+odd[1]) for x in (m,m+Q))
    coeff={i:int(c) for i,c in record["coefficients"]}
    pol=tuple(sum(c*rows[i][j] for i,c in coeff.items()) for j in (0,1))
    f=tuple(int(pol[0]*x+pol[1]) for x in (m,m+Q))
    sh=tuple((f[i]+2*o[i])//2 for i in (0,1))
    require((all((f[i]+2*o[i])%2==0 for i in (0,1))), 'exact obligation at line 198')
    a,b=[old.native_part(math.gcd(*z)) for z in (f,sh)]
    require(([a,b]==[102036672,1811939328]), 'exact obligation at line 200')
    Z,E=bound(o,tl,th)
    require((det(f,o) and a<2*Z and b<Z and E>=1), 'exact obligation at line 202')
    z=tuple(x//a for x in f); w=tuple(x//b for x in sh)
    require((det(z,w) and det(z,o)==b*det(z,w)), 'exact obligation at line 204')
    require((all(max(abs(phi(v,t)) for t in (tl,th))<d for v,d in ((f,a),(sh,b)))), 'exact obligation at line 205')
    # A homogeneous sublattice through this retained integer form checks
    # exact feasibility at the same extremely narrow paid interval.
    box=old.box_for(a,b,o,tl,th)
    got,stats=solve_box(f,(2*a*b,0),(0,2*a*b),box,tl,th)
    require((got is not None), 'exact obligation at line 210')
    return {"odd_pair":[-604,-507],"complete_divisors":[a,b],
            "finite_shift_divisor_bound_bits":math.ceil(Z).bit_length(),
            "nonparallel":True,"collinear_branch_impossible":E>=1,
            "Z":str(Z),"E":str(E),"witness_rectangle_solver":stats,
            "scope":"complete finite divisor bound; no exhaustive negative decision for every long-source odd pair"}


def small_bound_tests():
    hits=0
    rng=random.Random(2992)
    tl,th=F(2,5),F(3,5)
    directions=[(a,b) for a in range(-4,5) for b in range(-4,5)
                if (a,b)!=(0,0) and max(abs(phi((a,b),t)) for t in (tl,th))<1]
    for _ in range(25000):
        kappa=rng.choice((1,2))
        mu=2*kappa+1
        a0=4*kappa*2**rng.randint(0,8)*mu**rng.randint(0,5)
        b0=2*kappa*2**rng.randint(0,8)*mu**rng.randint(0,5)
        z,w=rng.choice(directions),rng.choice(directions)
        f,sh=tuple(a0*x for x in z),tuple(b0*x for x in w)
        o=tuple((2*sh[i]-f[i])//(2*kappa) for i in (0,1))
        require((all(2*sh[i]==f[i]+2*kappa*o[i] for i in (0,1))), 'exact obligation at line 232')
        if o==(0,0):
            continue
        def nat(v):
            g=abs(math.gcd(*v)); out=1
            for p in (2,mu):
                while g%p==0:
                    g//=p;out*=p
            return out
        a,b=nat(f),nat(sh)
        if not all(max(abs(phi(v,t)) for t in (tl,th))<d for v,d in ((f,a),(sh,b))):
            continue
        hits+=1
        Z,E=bound(o,tl,th,kappa)
        if det(f,o):
            require((a<2*kappa*Z and b<kappa*Z), 'exact obligation at line 247')
        else:
            require((E<1), 'exact obligation at line 249')
    require((hits>10), 'exact obligation at line 250')
    return {"constructed_exact_cases":25000,"joint_strict_cases":hits,"native_multipliers":[3,5]}


if __name__=="__main__":
    out={"solver":test_solver(),"bounded_divisor_tests":small_bound_tests(),
         "rank_two_native_counterexample":negative_rank_two(),"retained_long_witness":retained_witness()}
    (OUT / "divisor_geometry.json").write_text(json.dumps(out,indent=2)+"\n")
    print("PASS exact 2D solver:",out["solver"])
    print("PASS finite divisor bound:",out["bounded_divisor_tests"])
    print("PASS complete native-only failure in a full rank-two local image:",out["rank_two_native_counterexample"]["divisor_pairs_checked"],"divisor pairs")
    print("PASS long-source witness: finite divisor bound",out["retained_long_witness"]["finite_shift_divisor_bound_bits"],"bits")
