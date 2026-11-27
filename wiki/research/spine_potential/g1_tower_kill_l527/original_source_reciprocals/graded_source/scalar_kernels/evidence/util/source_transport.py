"""Exact exploratory tests of complete-source transport; no infinite realizers."""
from fractions import Fraction
from math import comb, gcd, lcm, log2
from pathlib import Path
import json
from flint import fmpz_mat

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
COUNT = 0

def need(ok, message):
    global COUNT
    COUNT += 1
    if not ok:
        raise ArithmeticError(message)

def v2(x):
    if not x:
        return None
    return (abs(x) & -abs(x)).bit_length()-1

def vp(x,p):
    if not x:
        return None
    k=0
    while x%p==0:
        x//=p; k+=1
    return k

def mul(a,b,N):
    out=[0]*N
    for i,x in enumerate(a[:N]):
        if x:
            for j,y in enumerate(b[:N-i]):
                out[i+j]+=x*y
    return out

def powers(a,D,N):
    out=[[1]+[0]*(N-1), a[:N]+[0]*max(0,N-len(a))]
    for _ in range(2,D+1):out.append(mul(out[-1],out[1],N))
    return out

def ev(a,x):
    ans=0
    for a0 in reversed(a):ans=ans*x+a0
    return ans

def add(a,b):
    n=max(len(a),len(b))
    return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]

def prefix_source(blocks,N):
    cs=[0]*N; E=O=0; data=[]
    for r,d in blocks:
        if O>=N:break
        cs[O] += (1<<E)*((1<<r)-1)
        data.append(dict(E=E,O=O,r=r,d=d))
        E+=r; O+=d
    return cs,data

def residue(cs,N,multiplier=3,sign=1):
    mod=1<<N
    return (-sign*sum(x*pow(2,k,mod)*pow(multiplier,-k,mod) for k,x in enumerate(cs)))%mod

def integral_kernel(rows,ncols):
    h,u=fmpz_mat(rows).transpose().hnf(transform=True)
    need(u*fmpz_mat(rows).transpose()==h,'HNF transform exact')
    rank=sum(any(h[i,j] for j in range(h.ncols())) for i in range(h.nrows()))
    K=[[int(u[i,j]) for j in range(ncols)] for i in range(rank,ncols)]
    for q in K:need(all(sum(x*y for x,y in zip(row,q))==0 for row in rows),'entire integer kernel')
    return K

def original(q,fp,n,D):
    q0=[-sum(q[(j-1)*(n-1)+a]*fp[j][k-a]
             for j in range(1,D+1) for a in range(min(n-2,k)+1)) for k in range(n)]
    im=[sum(q0[k]*2**k*3**(n-1-k) for k in range(n))]
    for j in range(1,D+1):
        im.append((-1)**j*sum(q[(j-1)*(n-1)+a]*2**a*3**(n-1-a) for a in range(n-1)))
    return im,q0

def translate(P,a,b,c,D=None):
    """b^D P((cX+a)/b), complete degree convention retained."""
    if D is None:D=len(P)-1
    R=[0]*(D+1)
    for j,p in enumerate(P):
        for k in range(j+1):R[k]+=p*b**(D-j)*comb(j,k)*c**k*a**(j-k)
    return R

def primitive(P):
    g=gcd(*P)
    return [x//g for x in P],g

def transport_tests():
    cases=[]
    for m,sgn,start in [(3,1,7),(3,1,27),(3,1,871),(3,-1,10),(5,1,8)]:
        x=start; C=(m-2)*start+sgn; a=0;c=1;b=1;t=0
        for stop in range(1,49):
            if x%2:
                x=(m*x+sgn)//2;a*=m;c*=m
            else:
                x//=2;a+=sgn*b
            b*=2;t+=1
            y=(m-2)*x+sgn
            need(b*y==c*C+a,'exact original integer affine source')
            if stop not in [2,5,9,17,31,48]:continue
            for P in ([1,0,1],[2,-1,0,0,1],[-y,1],[y*y,-2*y,1]):
                D=len(P)-1; R=translate(P,a,b,c)
                need(ev(R,C)==b**D*ev(P,y),'source value transport includes every power')
                PP,gp=primitive(P); RP,g=primitive(translate(PP,a,b,c))
                rem=g
                for p in [2,m]:
                    while rem and rem%p==0:rem//=p
                need(rem==1,'primitive transport introduces only determinant primes')
                need((ev(PP,y)==0)==(ev(RP,C)==0),'actual root preserved')
                if ev(PP,y):
                    need(v2(ev(RP,C))==D*t+v2(ev(PP,y))-v2(g),'full binary content debited')
                cases.append(dict(multiplier=m,sign=sgn,start=start,t=t,degree=D,
                    local=list(map(str,PP)),original=list(map(str,RP)),content=str(g),
                    local_root=not ev(PP,y),original_norm=str(sum(map(abs,RP)))))
    # Smith form of the full symmetric-power map, including ramified binomials.
    smith=[]
    for a,b,c in [(1,8,9),(27,32,81),(5,16,27),(7,64,125)]:
        for D in range(1,6):
            A=fmpz_mat([translate([int(j==k) for j in range(D+1)],a,b,c,D) for k in range(D+1)])
            S=A.snf(); inv=[abs(int(S[i,i])) for i in range(D+1)]
            need(inv==[(b*c)**k for k in range(D+1)],'symmetric-power Smith factors')
            smith.append(dict(a=a,b=b,c=c,D=D,invariants=list(map(str,inv))))
    return cases,smith

def binomial_tests():
    data=[]
    N=55;D=4
    for label,blocks in [('unit',[(1,4+i) for i in range(15)]),('three',[(3,4+i) for i in range(15)]),
                         ('irregular',[(1+(i%4),2+(i*i%7)) for i in range(20)])]:
        F,bs=prefix_source(blocks,N)
        for pivot in range(1,min(4,len(bs))):
            block=bs[pivot]; E,O,r=[block[k] for k in ('E','O','r')]
            B=[0]*N;B[O]=(1<<E)*((1<<r)-1)
            A=F[:O]+[0]*(N-O)
            tail=[F[k]-A[k] for k in range(N)]
            # A complete block inserted before this suffix rescales all later even exponents.
            inserted=[A[k]+B[k]+(1<<r)*tail[k] for k in range(N)]
            need(inserted!=add(F,B),'a full insertion is not just a polynomial deposit')
            G=add(F,B);fp=powers(F,D,N);bp=powers(B,D,N);gp=powers(G,D,N)
            for j in range(D+1):
                predicted=[0]*N
                for k in range(j+1):predicted=add(predicted,[comb(j,k)*x for x in mul(fp[k],bp[j-k],N)])
                need(predicted==gp[j],'all binomial source powers')
            # Same-variable change loses no more than t=E+O digits, and can lose exactly that many.
            mod=1<<N; C=residue(F,N); Cp=residue(G,N)
            bmod=B[O]*pow(2,O,mod)*pow(3,-O,mod)%mod
            need((Cp-C+bmod)%mod==0,'shift of the actual source coordinate')
            need(v2((Cp-C)%mod)==E+O,'source change costs the exact binary block clock')
            J=[-C,1]
            need(ev(J,C)==0 and v2(ev(J,Cp))==E+O,'root-to-nonroot conversion loses precisely the block precision')
            data.append(dict(label=label,E=E,O=O,r=r,lost_to=E+O,old_source=str(C),new_source=str(Cp)))
            # Independent formal check before u=2; retain every u coefficient.
            formal={}
            for bb in bs:
                for ee in range(bb['E'],bb['E']+bb['r']):formal[bb['O'],ee]=1
            deposit={(O,ee):1 for ee in range(E,E+r)}
            def plus(a,b):
                out=a.copy()
                for key,val in b.items():out[key]=out.get(key,0)+val
                return {key:val for key,val in out.items() if val}
            def times(a,b):
                out={}
                for (o,e),v in a.items():
                    for (p,f),w in b.items():
                        if o+p<N:out[o+p,e+f]=out.get((o+p,e+f),0)+v*w
                return out
            aa=[{(0,0):1}];bb=[{(0,0):1}];gg=[{(0,0):1}]
            for j in range(1,D+1):
                aa.append(times(aa[-1],formal));bb.append(times(bb[-1],deposit));gg.append(times(gg[-1],plus(formal,deposit)))
                rhs={}
                for k in range(j+1):rhs=plus(rhs,{key:comb(j,k)*val for key,val in times(aa[k],bb[j-k]).items()})
                need(rhs==gg[j],'full Z[u,z] binomial identity before specialization')
    return data

def adjacent_window_tests():
    out=[];D=4
    for label,blocks in [('unit',[(1,4+i) for i in range(40)]),('three',[(3,4+i) for i in range(40)]),
                         ('irregular',[(1+(i%4),2+(i*i%7)) for i in range(80)])]:
        cs,bs=prefix_source(blocks,60)
        ends=[b['O']+1 for b in bs if 5<=b['O']+1<=38]
        for N0,N1 in zip(ends[:4],ends[1:5]):
            n0=(N0+3)//2;n1=(N1+3)//2
            fp=powers(cs,D,N1)
            cols=[(j,a) for j in range(1,D+1) for a in range(n0-1)]
            allrows=[[fp[j][k-a] if k>=a else 0 for j,a in cols] for k in range(n0,N1)]
            oldrows=allrows[:N0-n0]
            oldK=integral_kernel(oldrows,len(cols));shared=integral_kernel(allrows,len(cols))
            rho=residue(cs,N1);losses=[]
            for q in oldK:
                im,_=original(q,fp,n0,D); val=ev(im,rho)%(1<<N1)
                if val:losses.append(v2(val))
            for q in shared:
                extended=[]
                for j in range(D):extended += q[j*(n0-1):(j+1)*(n0-1)]+[0]*(n1-n0)
                old,_=original(q,fp,n0,D);new,_=original(extended,fp,n1,D)
                need(new==[3**(n1-n0)*x for x in old],'exact adjacent-window embedding on shared contacts only')
                need(ev(new,rho)%(1<<N1)==0,'all new source precision paid')
            out.append(dict(label=label,N0=N0,N1=N1,n0=n0,n1=n1,old_rank=len(oldK),shared_rank=len(shared),
                            old_images_failing_new_precision=len(losses),minimum_old_precision=min(losses) if losses else None))
    return out

def image_tests():
    out=[]
    for label,blocks in [('unit',[(1,4+i) for i in range(40)]),('three',[(3,4+i) for i in range(40)]),
                         ('irregular',[(1+(i%4),2+(i*i%7)) for i in range(80)])]:
        for n in [6,8,10,12,16,20]:
            N=2*n-2;D=4;cs,_=prefix_source(blocks,N+4);fp=powers(cs,D,N)
            cols=[(j,a) for j in range(1,D+1) for a in range(n-1)]
            rows=[[fp[j][k-a] if k>=a else 0 for j,a in cols] for k in range(n,N)]
            K=integral_kernel(rows,len(cols)); ims=[]
            mod=1<<N; C=residue(cs,N)
            for q in K:
                im,_=original(q,fp,n,D);need(ev(im,C)%mod==0,'complete source precision of every image')
                ims.append(im)
            H=fmpz_mat(ims).hnf(); basis=[[int(H[i,j]) for j in range(D+1)] for i in range(H.nrows()) if any(H[i,j] for j in range(D+1))]
            rank=len(basis);det=abs(int(fmpz_mat(basis).det())) if rank==D+1 else None
            if det:need(det%mod==0,'full original image lies in precision lattice')
            primitive_rows=[]
            for im in basis:
                pp,g=primitive(im)
                known=N-v2(g)
                need(known<=0 or ev(pp,C)%(1<<known)==0,'exact primitive precision debt')
                primitive_rows.append(dict(gcd=str(g),known_precision=known,norm=str(sum(map(abs,pp)))))
            out.append(dict(label=label,n=n,N=N,kernel_rank=len(K),image_rank=rank,
                            raw_image_det=str(det),precision_index=str(det//mod) if det else None,
                            primitive_basis=primitive_rows))
    return out

def universal_lift_tests():
    """N-degree numerical-factor lifts: the entire image is the source congruence lattice."""
    out=[]
    for C,cs in [(3,[1<<k for k in range(24)]),(8,None),(28,None)]:
        if cs is None:
            x=C-1; cs=[0]*24;O=E=0
            while O<24:
                if x%2:x=(3*x+1)//2;O+=1
                else:cs[O]+=1<<E;E+=1;x//=2
        for N in [3,5,8,12,18]:
            fp=powers(cs,4,N)
            rho=residue(cs,N)
            need((C-rho)%(1<<N)==0,'one unchanged ordinary source')
            for j in range(5):
                J=[0]*5
                if j==0:J[0]=1<<N
                else:J[0]=-C**j;J[j]=1
                f=[sum(J[k]*(-1)**k*fp[k][i] for k in range(5)) for i in range(N)]
                r=[];last=0
                for fk in f:
                    need((fk+3*last)%2==0,'integral numerical-factor lift')
                    last=(fk+3*last)//2;r.append(last)
                # P(z,Y)=J(-Y)+(3z-2)R(z), and all rows below N cancel.
                for k in range(N):need(f[k]-2*r[k]+(3*r[k-1] if k else 0)==0,'every contact row of universal lift')
                need(ev(r,Fraction(2,3))*(3*Fraction(2,3)-2)==0,'original polynomial unchanged exactly')
                out.append(dict(C=C,N=N,j=j,lift_norm=str(sum(map(abs,r))),image_root=(j>0)))
    return out

def jet_and_root_lift_tests():
    """Price root-shifting jets and the canonical fixed-root numerical lift."""
    rows=[]
    for C in [3,8,28]:
        x=C-1; cs=[0]*45;O=E=0
        while O<45:
            if x%2:x=(3*x+1)//2;O+=1
            else:cs[O]+=1<<E;E+=1;x//=2
        for D in range(1,5):
            J=[comb(D,j)*(-C)**(D-j) for j in range(D+1)]
            for t in [3,7,13]:
                b=Fraction(2**t,3**5)
                need(ev(J,C+b)==b**D,'shifted root gains only its priced jet order')
                need(v2(ev(J,C+b).numerator)==D*t,'exact Hasse source-shift precision')
            for N in [4,9,17,33]:
                fp=powers(cs,D,N)
                f=[sum(J[k]*(-1)**k*fp[k][i] for k in range(D+1)) for i in range(N)]
                r=[]; last=0
                for fk in f:
                    need((fk+3*last)%2==0,'canonical root lift integral')
                    last=(fk+3*last)//2;r.append(last)
                need(all((-1)**D*x>0 for x in r),'all canonical root-lift coefficients have one strict sign')
                S=sum(Fraction(cs[i]*2**i,3**i) for i in range(N))
                low=Fraction((C+cs[0])**D*3**(N-1),2**N)
                high=Fraction(3**(N-1),2**N)*(C+S)**D
                need(low<=abs(r[-1])<=high,'exact canonical lift height sandwich')
                need(bool(r[-1]),'root generator uses the full degree N')
                rows.append(dict(C=C,D=D,N=N,last_coefficient=str(r[-1]),norm=str(sum(map(abs,r))),
                                 degree=N,lower=str(low),upper=str(high)))
    return rows

def kernel_quotient_tests():
    """Full numerical-factor kernel and full actual-root kernel, over Z."""
    out=[];D=4
    def hnf_rows(rows):
        if not rows:return []
        H=fmpz_mat(rows).hnf()
        return [[int(H[i,j]) for j in range(H.ncols())] for i in range(H.nrows()) if any(H[i,j] for j in range(H.ncols()))]
    for C in [3,8,28]:
        x=C-1;cs=[0]*26;O=E=0
        while O<26:
            if x%2:x=(3*x+1)//2;O+=1
            else:cs[O]+=1<<E;E+=1;x//=2
        for n in [5,8,12]:
            N=2*n-2;w=n-1;fp=powers(cs,D,N)
            cols=[(j,a) for j in range(1,D+1) for a in range(w)]
            rows=[[fp[j][k-a] if k>=a else 0 for j,a in cols] for k in range(n,N)]
            image_rows=[]
            for i in range(D*w):
                q=[int(i==j) for j in range(D*w)]
                image_rows.append(original(q,fp,n,D)[0])
            image_constraints=[[im[j] for im in image_rows] for j in range(D+1)]
            zero=integral_kernel(rows+image_constraints,D*w)
            wl=w-1
            lc=[(j,a) for j in range(1,D+1) for a in range(wl)]
            lr=[[fp[j][k-a] if k>=a else 0 for j,a in lc] for k in range(n-1,N)]
            lower=integral_kernel(lr,D*wl);lift=[]
            for q in lower:
                row=[]
                for j in range(D):
                    qq=q[j*wl:(j+1)*wl]
                    row += [(-2*qq[a] if a<wl else 0)+(3*qq[a-1] if a else 0) for a in range(w)]
                need(all(v==0 for v in original(row,fp,n,D)[0]),'numerical-factor lift has zero entire image')
                lift.append(row)
            need(hnf_rows(lift)==hnf_rows(zero),'entire integral zero-image kernel equals (3z-2) lower kernel')
            value_row=[ev(im,C) for im in image_rows]
            root=integral_kernel(rows+[value_row],D*w)
            H=[];prev=0
            for k in range(N):
                numer=3*prev-cs[k]-(C if k==0 else 0)
                need(numer%2==0,'actual-source quotient H has integral coefficients')
                prev=numer//2;H.append(prev)
            hp=[mul(H,fp[j],N) for j in range(D)]
            hr=[[hp[j][k-a] if k>=a else 0 for j in range(D) for a in range(w)] for k in range(n-1,N)]
            hk=integral_kernel(hr,D*w)
            transformed=[]
            for q in root:
                s=[sum((-C)**(j-k-1)*q[(j-1)*w+a] for j in range(k+1,D+1)) for k in range(D) for a in range(w)]
                need(all(sum(a*b for a,b in zip(row,s))==0 for row in hr),'all captured-root contact rows after synthetic division')
                transformed.append(s)
            for s in hk:
                q=[s[(j-1)*w+a]+(C*s[j*w+a] if j<D else 0) for j in range(1,D+1) for a in range(w)]
                need(all(sum(a*b for a,b in zip(row,q))==0 for row in rows),'root-quotient inverse retains full source contact')
                need(ev(original(q,fp,n,D)[0],C)==0,'root-quotient inverse is captured at the SAME integer')
                need(sum(map(abs,q)) <= (1+C)*sum(map(abs,s)),'fixed-source synthetic-division norm price')
            need(hnf_rows(transformed)==hnf_rows(hk),'exact integral equality of entire captured-root kernel')
            out.append(dict(C=C,n=n,N=N,zero_image_rank=len(zero),lower_rank=len(lower),actual_root_rank=len(root),H_contact_rank=len(hk)))
    return out

if __name__=='__main__':
    cases,smith=transport_tests()
    data=dict(transport=cases,smith=smith,binomial=binomial_tests(),images=image_tests(),universal=universal_lift_tests(),
              jets_and_root_lifts=jet_and_root_lift_tests(),adjacent=adjacent_window_tests(),quotients=kernel_quotient_tests())
    data['checks']=COUNT
    (OUT/'source_transport.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(dict(checks=COUNT,transport_cases=len(cases),smith_cases=len(smith),
                         block_cases=len(data['binomial']),image_cases=len(data['images']),universal_cases=len(data['universal']),
                         jet_and_root_cases=len(data['jets_and_root_lifts']),adjacent_cases=len(data['adjacent']),
                         quotient_cases=len(data['quotients']))))
    for row in data['images']:print(json.dumps({k:v for k,v in row.items() if k!='primitive_basis'}))
