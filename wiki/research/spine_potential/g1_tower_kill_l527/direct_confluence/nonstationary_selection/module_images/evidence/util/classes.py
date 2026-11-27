"""Full odd-class character, phase and selected-subclass calculations.

Every claimed minimum requires complete enumeration. Subclass minima are
kept distinct from minima of the entire new class.
"""
import json, math, time, random
from flint import fmpq, fmpq_poly, fmpz_mat, fmpq_mat
from core import S, H, A
from modules import module_contacts
from value_classes import orthogonalize
def lg(x):
    x=fmpq(x)
    if not x:return None
    return math.log2(abs(int(x.numerator)))-math.log2(int(x.denominator))

def nearest(x):
    return (2*int(x.numerator)+int(x.denominator))//(2*int(x.denominator))

def setup(pairs,n,root):
    delta,u,L,_=H.fiber_setup(pairs,n,root)
    return dict(n=n,rank=len(pairs),delta=delta,nu=A.valuation(delta,2),u=u,L=L)

def experiment(name,n,N,F,root,t=None,modules=True,inspect=None,inspect_row=None):
    started=time.monotonic()
    H.F=F;H.C0=root;H.G=n;H.wc=1<<n
    weights=[(1<<(n+j))*3**(n-j) for j in range(n+1)];weights+=weights[:-1]
    def embed(rr,grade):
        U=H.pair(rr,grade);cs=H.rows([U],n)[0]
        return [x*w for x,w in zip(cs,weights)]+[3**n*x for x in H.image(U,n)]
    H.embed=embed
    builder=module_contacts if modules else H.contacts
    old=setup(builder(F,n,N),n,root);new=setup(builder(F,n,N+1),n,root)
    natural=min(j+A.valuation(int(F[j]),2) for j in range(N+1,len(F)) if F[j])
    if t is None:t=max(old['nu'],new['nu'],natural)
    S.require(t>=max(old['nu'],new['nu']),'common nonempty binary level')
    bs,tau=H.klass(old,t);newbs,newtau=H.klass(new,t)
    def row(b):return sum((b[j]//weights[j])*int(F[N-j]) for j in range(n+1))
    rv=[row(b) for b in bs]
    hermite,T=fmpz_mat([[v] for v in rv]).hnf(transform=True)
    extindex=next(i for i in range(len(bs)) if hermite[i,0])
    transformed=T*fmpz_mat(bs)
    ext=[int(transformed[extindex,j]) for j in range(transformed.ncols())]
    g=int(hermite[extindex,0]);S.require(row(tau)%g==0,'whole binary class survives')
    ker=fmpz_mat([[int(transformed[i,j]) for j in range(transformed.ncols())] for i in range(transformed.nrows()) if i!=extindex]).lll()
    kernel=[[int(ker[i,j]) for j in range(ker.ncols())] for i in range(ker.nrows())]
    S.require(ker.hnf()==fmpz_mat(newbs).hnf(),'entire one-row kernel equals new difference lattice')
    target=[tau[j]-(row(tau)//g)*ext[j] for j in range(len(tau))]
    S.require(row(target)==0,'odd representative lies in the full new class')
    gram=fmpq_mat([[H.dot(a,b) for b in kernel] for a in kernel]);gi=gram.inv()
    cross=fmpq_mat([[H.dot(b,ext)] for b in kernel])
    ss=fmpq(H.dot(ext,ext))-(cross.transpose()*gi*cross)[0,0]
    S.require(ss>0,'positive exact quotient Schur complement')
    print(json.dumps(dict(event='built',name=name,n=n,N=N,t=t,rank=len(bs),seconds=time.monotonic()-started)),flush=True)
    olddual=H.odd_dual(tau,bs);newdual=H.odd_dual(target,kernel)
    S.require(olddual['exact_minimum'] and newdual['exact_minimum'],'both full dual enumerations complete')
    oldmu=fmpq(olddual['minimum2']);newmu=fmpq(newdual['minimum2'])
    w=[fmpq(x,newdual['denominator']) for x in newdual['numerator']]
    m=fmpq_mat([[H.dot(w,b)] for b in kernel])
    S.require(all(x.denominator==1 for x in m.entries()),'integral new dual coordinates')
    y=(cross.transpose()*gi*m)[0,0]
    phase=y-nearest(y);cost=phase*phase/ss
    S.require(newmu<=oldmu<=newmu+cost,'nearest extension of a full new minimizer')
    # Complete extension representation, not a scalar covering estimate.
    oldw=[fmpq(x,olddual['denominator']) for x in olddual['numerator']]
    oldm=fmpq_mat([[H.dot(oldw,b)] for b in kernel])
    oldj=H.dot(oldw,ext);oldy=(cross.transpose()*gi*oldm)[0,0]
    first=(oldm.transpose()*gi*oldm)[0,0]
    second=(oldj-oldy)**2/ss
    S.require(first+second==oldmu and first>=newmu,'old minimizer full Schur decomposition')
    # A uniform linear lift prices every integral m; its actual representative
    # is checked even if the optional quotient CVP does not finish.
    representative,cert=H.affine_cvp(ext,kernel,cap=100000)
    S.require(fmpq(cert['perpendicular2'])==ss,'quotient CVP has exact perpendicular price')
    uniform=fmpq(cert['phase2'])/ss
    r=dict(name=name,n=n,N=N,t=t,old_rank=len(bs),new_rank=len(kernel),
           old_theta_bits=H.floor_log2(oldmu*9**n*2**(2*(t+1)))//2,
           new_theta_bits=H.floor_log2(newmu*9**n*2**(2*(t+1)))//2,
           actual_mu2_loss_log2=lg(oldmu/newmu),new_min_phase_ratio_log2=lg(cost/newmu),
           uniform_linear_lift_ratio_log2=lg(uniform),linear_lift_exact=cert['exact_minimum'],
           scalar_debit_ratio_log2=lg(1/(4*ss*newmu)),phase_distance_log2=lg(abs(phase)),
           old_projection_ratio_log2=lg(first/newmu),old_extension_ratio_log2=lg(second/newmu),
           complete_schur=str(ss),new_phase=str(phase),old_mu2=str(oldmu),new_mu2=str(newmu),
           new_relative_phase_cost=str(cost/newmu),seconds=time.monotonic()-started)
    if inspect is not None:
        r.update(inspect(kernel,target,cross,gi,ss,oldmu,newmu,oldm,oldy))
    if inspect_row is not None:
        r.update(inspect_row(bs,tau,row,kernel,target,t,n,newmu))
    print(json.dumps({k:v for k,v in r.items() if not isinstance(v,(dict,list)) and (not isinstance(v,str) or len(v)<120)}),flush=True)
    return r
def endpoint(F,root,n,N,t,primal=False):
    started=time.monotonic();H.F=F;H.C0=root;H.G=n;H.wc=1<<n
    weights=[(1<<(n+j))*3**(n-j) for j in range(n+1)];weights+=weights[:-1]
    def embed(rr,grade):
        U=H.pair(rr,grade);co=H.rows([U],n)[0]
        return [x*w for x,w in zip(co,weights)]+[3**n*x for x in H.image(U,n)]
    H.embed=embed
    setup=H.setup(n,N)
    if t<setup['nu']:t=setup['nu']
    bs,tau=H.klass(setup,t)
    max2=max(H.dot(b,b) for b in bs)
    lower=fmpq(2**(2*(t+1))*9**n,max2)
    gram=fmpq_mat([[H.dot(a,b) for b in bs] for a in bs])
    twice=fmpq_mat([[2*H.dot(tau,b) for b in bs]])*gram.inv()
    S.require(all(x.denominator==1 for x in twice.entries()),'exact full basis coordinates of twice the odd offset')
    S.require(all(2*tau[j]==sum(twice[0,i]*bs[i][j] for i in range(len(bs))) for j in range(len(tau))),
              'complete odd-offset coordinate reconstruction')
    chi=[int(twice[0,i])%2 for i in range(len(bs))]
    support=[i for i,v in enumerate(chi) if v]
    S.require(support,'nonzero complete binary character')
    charmax=max(H.dot(bs[i],bs[i]) for i in support)
    charlower=fmpq(2**(2*(t+1))*9**n,charmax)
    # Check the two weak reduction hypotheses used by the approximation proof.
    dim=len(bs);gsmu=[[fmpq(0) for _ in range(dim)] for _ in range(dim)];gsd=[]
    for i in range(dim):
        for j in range(i):
            gsmu[i][j]=(gram[i,j]-sum(gsmu[i][k]*gsmu[j][k]*gsd[k] for k in range(j)))/gsd[j]
        gsd.append(gram[i,i]-sum(gsmu[i][k]**2*gsd[k] for k in range(i)))
    S.require(all(abs(gsmu[i][j])<=1 for i in range(dim) for j in range(i)) and
              all(2*gsd[i]>=gsd[i-1] for i in range(1,dim)), 'verified weak LLL hypotheses')
    S.require(all(charmax<=2**dim*gsd[k] for k in range(max(support),dim)),
              'character-support norm has the proved rank-only primal approximation bound')
    dual=H.odd_dual(tau,bs)
    upper=fmpq(dual['minimum2'])*2**(2*(t+1))*9**n
    S.require(lower<=charlower<=upper,'complete character certificate and actual full odd dual')
    row=dict(n=n,N=N,t=t,rank=len(bs),basis_theta_bits=H.floor_log2(lower)//2,
             dual_theta_bits=H.floor_log2(upper)//2,dual_exact=dual['exact_minimum'],
             character_support=support,character_theta_bits=H.floor_log2(charlower)//2,
             character_lower2=str(charlower),lower2=str(lower),upper2=str(upper),seconds=time.monotonic()-started)
    if primal:
        candidate,cert=H.affine_cvp(tau,bs,cap=100000)
        S.require(all(x%w==0 for x,w in zip(candidate[:-2],weights)),'full primal vector decodes to integer coefficients')
        co=[x//w for x,w in zip(candidate[:-2],weights)];U=H.pair(co,n)
        H.contact(U,F,n,N)
        aa,bb=H.image(U,n)
        S.require(candidate[-2:]==[3**n*aa,3**n*bb],'original full primal image')
        S.require(A.valuation(aa*root+bb,2)==t,'complete odd-class primal membership')
        bound=fmpq(2**(2*t)*9**n,fmpq(cert['norm2']))
        S.require(bound<=upper,'primal odd-pairing lower bound and full odd dual')
        S.require(charmax<=2**(dim+2)*fmpq(cert['norm2']), 'character certificate loses at most rank over two bits from this primal certificate')
        row.update(primal_exact=cert['exact_minimum'],primal_nodes=cert['nodes'],
                   primal_theta_bits=H.floor_log2(bound)//2,primal_lower2=str(bound),
                   primal_coefficients=co,primal_image=[aa,bb])
    print(json.dumps({k:v for k,v in row.items() if not isinstance(v,list) and (not isinstance(v,str) or len(v)<120)}),flush=True)
    return row
def short_span(bs,tau,row,kernel,target,t,n,newmu):
    r=len(bs);gram=fmpq_mat([[H.dot(a,b) for b in bs] for a in bs]);gi=gram.inv()
    coord=fmpq_mat([[2*H.dot(tau,b) for b in bs]])*gi
    S.require(all(q.denominator==1 for q in coord.entries()),'full old character')
    chi=[int(coord[0,i])%2 for i in range(r)]
    seq=sorted(range(r),key=lambda i:H.dot(bs[i],bs[i]))
    first=1+max(seq.index(i) for i,c in enumerate(chi) if c)
    taub=[sum(chi[i]*bs[i][j] for i in range(r))//2 for j in range(len(tau))]
    S.require(all(sum(chi[i]*bs[i][j] for i in range(r))%2==0 for j in range(len(tau))), 'short-span representative integral in full original embedding')
    newgram=fmpq_mat([[H.dot(a,b) for b in kernel] for a in kernel]);newgi=newgram.inv()
    records=[]
    for k in range(first,r+1):
        use=[bs[i] for i in seq[:k]];rv=[row(b) for b in use]
        g=math.gcd(*rv);rt=row(taub)
        survives=(rt%g==0) if g else rt==0
        d=dict(rank=k,gcd_bits=g.bit_length(),gcd_v2=A.valuation(g,2) if g else None,
               character_survives=survives,largest_row_bits=H.floor_log2(fmpq(max(H.dot(b,b) for b in use),9**n))//2)
        if survives:
            if g:
                hn,tr=fmpz_mat([[x] for x in rv]).hnf(transform=True)
                changed=tr*fmpz_mat(use);where=next(i for i in range(k) if hn[i,0])
                S.require(abs(int(hn[where,0]))==g,'complete integer row ideal on selected span')
                ext=[int(changed[where,j]) for j in range(changed.ncols())]
                g0=int(hn[where,0]);tt=[taub[j]-(rt//g0)*ext[j] for j in range(len(taub))]
                kk=[[int(changed[i,j]) for j in range(changed.ncols())] for i in range(k) if i!=where]
                if kk:kk=H.mrows(fmpz_mat(kk).lll())
            else:tt=taub;kk=use
            S.require(row(tt)==0 and all(row(b)==0 for b in kk),'selected affine span satisfies new exact contact')
            cand,cert=H.affine_cvp(tt,kk,cap=100000)
            diff=[a-b for a,b in zip(cand,target)]
            co=fmpq_mat([[H.dot(diff,b) for b in kernel]])*newgi
            S.require(all(q.denominator==1 for q in co.entries()) and
                      all(diff[j]==sum(co[0,i]*kernel[i][j] for i in range(len(kernel))) for j in range(len(diff))),
                      'selected representative belongs to the entire new odd class')
            norm=fmpq(cert['norm2']);lower=fmpq(2**(2*t)*9**n,norm)
            S.require(lower<=newmu*2**(2*(t+1))*9**n,'subclass representative certifies a lower bound for the entire dual')
            d.update(subclass_exact=cert['exact_minimum'],nodes=cert['nodes'],
                     full_theta_lower_bits=H.floor_log2(lower)//2,lower2=str(lower))
        records.append(d)
    S.require(records[-1]['character_survives'],'full old span must permit the new complete class')
    summary=[{k:v for k,v in d.items() if k!='lower2'} for d in records]
    print(json.dumps(dict(event='short_span',initial_rank=first,full_rank=r,rows=summary)),flush=True)
    return dict(short_span_initial_rank=first,short_span_updates=records)
def character_controls():
    rng=random.Random(12405);count=0;worst=fmpq(0);worstapprox=fmpq(0)
    for r in (2,3,4,5):
        for trial in range(3):
            while True:
                mat=fmpz_mat([[2*rng.randint(-7,7)*(2**(3*j) if trial==2 else 1) for j in range(r)] for _ in range(r)])
                if mat.det():break
            b=H.mrows(mat.lll());gs=orthogonalize(b);ds=[H.dot(g,g) for g in gs]
            S.require(all(abs(H.dot(b[i],gs[j])/ds[j])<=1 for i in range(r) for j in range(i)) and all(2*ds[i]>=ds[i-1] for i in range(1,r)), 'weak LLL hypotheses on independent control')
            for mask in range(1,1<<r):
                indices=[i for i in range(r) if mask>>i&1]
                tau=[sum(b[i][j] for i in indices)//2 for j in range(r)]
                dual=H.odd_dual(tau,b);primal,cert=H.affine_cvp(tau,b)
                S.require(dual['exact_minimum'] and cert['exact_minimum'],'complete independent control minima')
                B2=max(H.dot(b[i],b[i]) for i in indices);lambda2=fmpq(cert['norm2']);mu2=fmpq(dual['minimum2'])
                S.require(B2*mu2>=1,'character-support certificate on entire dual')
                S.require(B2<=2**(r+2)*lambda2,'proved rank loss against entire primal minimum')
                worst=max(worst,B2*mu2);worstapprox=max(worstapprox,B2/(4*lambda2));count+=1
    # Fixed rank does not compare longest-row and character certificates.
    for m in (2,17,1<<30):
        b=[[2,0],[0,2*m]];tau=[1,0]
        dual=H.odd_dual(tau,b)
        S.require(dual['exact_minimum'] and fmpq(dual['minimum2'])==fmpq(1,4),'arbitrarily large irrelevant whole-basis row')
    b=[[8,0],[4,6]];tau=[6,3]
    _,cert=H.affine_cvp(tau,b);dual=H.odd_dual(tau,b)
    S.require(cert['exact_minimum'] and dual['exact_minimum'] and fmpq(cert['norm2'])==13,
              'coupled weak-reduction control requires a nonzero approximation allowance')
    S.require(64>4*fmpq(cert['norm2']) and 64<=2**4*fmpq(cert['norm2']), 'rank allowance cannot simply be omitted')
    out=dict(full_character_cases=count,whole_basis_gap_controls=3,coupled_rank_allowance_control=True,max_B2_mu2=str(worst),max_B2_over_4lambda2=str(worstapprox))
    return out
