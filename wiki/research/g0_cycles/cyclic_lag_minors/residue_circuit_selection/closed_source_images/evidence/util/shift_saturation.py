"""Complete homogeneous shifted-image test, retaining the nonnative index.

Native saturation is legitimate here because the odd part is allowed to vary.
It is NOT a saturation of the fixed-odd-part affine coset with its odd part fixed.
Every division by two or three is lifted to actual integer label coefficients.
"""

from evidence_support import OUT, ASSETS, require
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import divisor_geometry as dg
old=dg.old
sys.set_int_max_str_digits(0)


def hnf(vectors,coeffs):
    result=old.hnf2(vectors)
    return [(tuple(v),[sum(F(c)*coeffs[j][i] for j,c in enumerate(comb))
                       for i in range(len(coeffs[0]))]) for v,comb in result]


def native_part(n,mu=3):
    n=abs(n)
    if not n:return 0
    answer=1
    for p in (2,mu):
        while n%p==0:
            n//=p;answer*=p
    return answer


def saturate(vectors,mu=3):
    size=len(vectors)
    basis=hnf(vectors,[[F(int(i==j)) for i in range(size)] for j in range(size)])
    require((len(basis)==2), 'exact obligation at line 39')
    original_index=abs(dg.det(basis[0][0],basis[1][0]))
    counts={2:0,mu:0}
    for p in (2,mu):
        while dg.det(basis[0][0],basis[1][0])%p==0:
            current=abs(dg.det(basis[0][0],basis[1][0]))
            vs=[b[0] for b in basis];cs=[b[1] for b in basis]
            for a in range(p):
                for b in range(p):
                    if not(a or b):
                        continue
                    w=tuple(a*basis[0][0][i]+b*basis[1][0][i] for i in (0,1))
                    if all(x%p==0 for x in w):
                        vs.append(tuple(x//p for x in w))
                        cs.append([(a*basis[0][1][i]+b*basis[1][1][i])/p for i in range(size)])
            basis=hnf(vs,cs)
            following=abs(dg.det(basis[0][0],basis[1][0]))
            require((current%following==0 and current//following in (p,p*p)), 'exact obligation at line 56')
            counts[p]+=1 if current//following==p else 2
    final=abs(dg.det(basis[0][0],basis[1][0]))
    require((final==original_index//native_part(original_index,mu)), 'exact obligation at line 59')
    for v,c in basis:
        require((all(sum(c[j]*vectors[j][i] for j in range(size))==v[i] for i in (0,1))), 'exact obligation at line 61')
        require((all(native_part(x.denominator,mu)==x.denominator for x in c)), 'exact obligation at line 62')
    return basis,original_index,final,counts


def second_vector(basis,known,tl,th):
    """Complete search for an independent vector in the strict unit box."""
    def phi(v,t):return dg.phi(v,t)
    def dot(v,w):return phi(v,tl)*phi(w,tl)+phi(v,th)*phi(w,th)
    u,v=old.gauss_reduce(basis[0][0],basis[1][0],dot)
    def strict(w):return max(abs(phi(w,t)) for t in (tl,th))<1
    def allowed(w):return strict(w) and dg.det(w,known)!=0
    for w in (u,v):
        if allowed(w):
            return w,{"method":"reduced basis","lines":0}
    nu=dot(u,u);h2=dot(v,v)-dot(u,v)**2/nu
    require((h2>=3*nu/4), 'exact obligation at line 77')
    # Otherwise both reduced basis vectors cannot have Euclidean norm <1.
    require((h2+nu/4>=1 and h2>=F(3,4)), 'exact obligation at line 79')
    for y2 in (-1,1):
        low=high=None;possible=True
        for t in (tl,th):
            z,slope=y2*phi(v,t),phi(u,t)
            if not slope:
                if not -1<z<1:
                    possible=False;break
                continue
            a,b=sorted(((-1-z)/slope,(1-z)/slope))
            low=a if low is None else max(low,a)
            high=b if high is None else min(high,b)
        if possible and low is not None and low<high:
            y1=math.floor(low)+1
            for k in (y1,y1+1):
                if k<high:
                    w=tuple(k*u[i]+y2*v[i] for i in (0,1))
                    if allowed(w):
                        return w,{"method":"exact nonparallel line interval","lines":2}
    return None,{"method":"complete empty nonparallel test","lines":2}


def lift(v,basis,mu=3):
    determinant=dg.det(basis[0][0],basis[1][0])
    a=F(dg.det(v,basis[1][0]),determinant)
    b=F(dg.det(basis[0][0],v),determinant)
    require((a.denominator==b.denominator==1), 'exact obligation at line 105')
    coeff=[a*x+b*y for x,y in zip(basis[0][1],basis[1][1])]
    denom=math.lcm(*(x.denominator for x in coeff))
    require((denom==native_part(denom,mu)), 'exact obligation at line 108')
    return [int(denom*x) for x in coeff],denom


def replay(rec,coefficient,v,denom,rows,r,Q,lo,hi,source):
    coeff={}
    for s,c in enumerate(coefficient):
        if c:
            for i,b in rec["support"]:
                coeff[i+s]=coeff.get(i+s,0)+c*b
    coeff={i:c for i,c in coeff.items() if c}
    require((sum(coeff.values())==0), 'exact obligation at line 119')
    pol=tuple(sum(c*rows[i][j] for i,c in coeff.items()) for j in (0,1))
    image=(pol[0]*r+pol[1],pol[0]*Q)
    require((all(x.denominator==1 for x in image)), 'exact obligation at line 122')
    M=old.native_part(math.gcd(*(int(x) for x in image)))
    height=max(abs(pol[0]*x+pol[1]) for x in (lo,hi))
    require((height<M), 'exact obligation at line 125')
    val=pol[0]*source+pol[1]
    q=source.denominator
    require(((q*val).denominator==1), 'exact obligation at line 128')
    if val:
        require((abs(q*val)/old.native_part(int(q*val))>=1), 'exact obligation at line 130')
    rq=q*r%Q
    cleared=(pol[0]*rq+q*pol[1],pol[0]*Q)
    require((all(x.denominator==1 for x in cleared)), 'exact obligation at line 133')
    Mc=old.native_part(math.gcd(*(int(x) for x in cleared)))
    require((Mc==M and q*height>=Mc), 'exact obligation at line 135')
    return {"shift_coefficients":list(map(str,coefficient)),"native_lift":str(denom),
            "label_coefficients":[[i,str(c)] for i,c in sorted(coeff.items())],
            "l1":str(sum(map(abs,coeff.values()))),"maximum_coefficient_bits":max(abs(c).bit_length() for c in coeff.values()),
            "affine_row":list(map(str,pol)),"divisor":str(M),"bound":str(height/M),
            "source_value":str(val),"literal_clearing_floor":True}


def small_tests():
    import random
    rng=random.Random(2993);count=0
    for _ in range(1000):
        a,b,c=rng.randint(1,30),rng.randint(-15,15),rng.randint(1,30)
        vectors=[(a,b),(0,c)]
        basis,I,J,powers=saturate(vectors)
        # Cross-check original membership of every constructed native lift.
        for v,_ in basis:
            coeff,d=lift(v,basis)
            require((tuple(sum(coeff[j]*vectors[j][i] for j in (0,1)) for i in (0,1))==tuple(d*x for x in v)), 'exact obligation at line 153')
        tl,th=F(1,10),F(9,10);known=(1,-1)
        result,_=second_vector(basis,known,tl,th)
        # Any strict integer vector has both coordinates in [-2,2].
        brute=[];B0,B1=basis[0][0],basis[1][0];det=dg.det(B0,B1)
        for x in range(-2,3):
            for y in range(-2,3):
                v=(x,y)
                if max(abs(dg.phi(v,t)) for t in (tl,th))>=1 or not dg.det(v,known):continue
                if dg.det(v,B1)%det==0 and dg.det(B0,v)%det==0:brute.append(v)
        require(((result is not None)==bool(brute)), 'exact obligation at line 163')
        count+=1
    return count


if __name__=="__main__":
    test_count=small_tests()
    data=json.loads(old.ASSET.read_text())
    words={name:w for name,w,mu,c in data["sources"]}
    words.update({"long trial "+str(r["trial"]):r["word"] for r in data["long"]})
    out=[]
    for rec in json.loads((OUT / "shift_repair.json").read_text())["sources"]:
        w=words[rec["name"]];cut=rec["source_rotation"]
        w=w[cut:]+w[:cut];bits=old.shortcut(w)
        D=2**sum(w)-3**len(w)
        S=B=0
        for a in w:S=3*S+2**B;B+=a
        source=F(S,D)
        lo,hi=old.mass_bins(w,16);L,R=rec["full_common_window"]
        r,Q=old.root_class(bits,L,R)
        m=r+Q*math.floor((lo-r)/Q);tl,th=(lo-m)/Q,(hi-m)/Q
        vectors=[]
        for shift in rec["shifts"]:
            a,b=F(shift["a"]),F(shift["b"])
            vv=[a*x+b for x in (m,m+Q)]
            require((all(x.denominator==1 for x in vv)), 'exact obligation at line 188')
            vectors.append(tuple(int(x) for x in vv))
        basis,I,J,powers=saturate(vectors)
        f0=vectors[0];fdiv=old.native_part(math.gcd(*f0))
        known=tuple(x//fdiv for x in f0)
        require((max(abs(dg.phi(known,t)) for t in (tl,th))<1), 'exact obligation at line 193')
        v,stats=second_vector(basis,known,tl,th)
        result={"name":rec["name"],"source_rotation":cut,"full_window":[L,R],"paid_interval":[str(lo),str(hi)],
                "class":[str(r),str(Q)],"original_index":str(I),"nonnative_index":str(J),
                "saturation_exponents":powers,"second_strict_vector_exists":v is not None,
                "exact_decision":stats,"basis":[[list(map(str,w)),list(map(str,c))] for w,c in basis]}
        if v is not None:
            coeff,denom=lift(v,basis)
            rows=old.affine_rows(bits,sorted({i+s for i,c in rec["support"] for s in range(9)}))
            result["F_witness"]=replay(rec,[1]+[0]*8,f0,1,rows,r,Q,lo,hi,source)
            result["G_witness"]=replay(rec,coeff,v,denom,rows,r,Q,lo,hi,source)
            require((dg.det(f0,v)), 'exact obligation at line 204')
            fp=list(map(F,result["F_witness"]["affine_row"]))
            gp=list(map(F,result["G_witness"]["affine_row"]))
            result["joint_affine_determinant"]=str(dg.det(fp,gp))
        out.append(result)
        (OUT / "shift_saturation.json").write_text(json.dumps({"small_crosschecks":test_count,"sources":out},indent=2)+"\n")
        print(rec["name"],"nonnative index bits",J.bit_length(),"second strict",v is not None,
              "coefficient bits",result.get("G_witness",{}).get("maximum_coefficient_bits"),flush=True)
