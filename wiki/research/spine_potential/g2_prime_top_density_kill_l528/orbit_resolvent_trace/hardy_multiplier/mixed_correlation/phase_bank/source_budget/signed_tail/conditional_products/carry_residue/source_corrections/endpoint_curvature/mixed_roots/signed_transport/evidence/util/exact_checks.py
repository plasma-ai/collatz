"""Exact finite controls for the signed transport argument.

No assertions are stripped by Python optimization. Every mathematical
check is reported through the shared Checker; a failed guard aborts the
current collection rather than letting invalid arithmetic continue.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product as codes
from arithmetic import (
    step, orbit, complete, v2, full_pd_cuts, add, scale, product, dot, norm,
    marked, dpoly, reset, energy, density_coefficients, plus, affine, residue,
)


def require(checker, name, condition):
    if not checker.check(name, bool(condition)):
        raise ValueError(name)


def cg(xs, iterations, checker, label, h=None):
    b = density_coefficients(xs)
    h = {(0,0):Q(1)} if h is None else h.copy()
    r = plus(product(b,h))
    p = scale(r,-1)
    rr = dot(r,r)
    e0 = energy(h,xs)
    last = e0
    records = []
    for j in range(iterations):
        if not rr:
            break
        Dp = plus(product(b,p))
        pp = dot(p,Dp)
        require(checker, f'{label} CG direction {j+1}', pp>0 and dot(r,p)==-rr)
        alpha = rr/pp
        h = add(h,scale(p,alpha))
        en = dot(h,product(b,h))
        refund = rr*rr/pp
        r = add(r,scale(Dp,alpha))
        require(checker, f'{label} full density and exact refund {j+1}',
                en==last-refund and en==energy(h,xs) and
                r==plus(product(b,h)) and h[(0,0)]==1 and
                all(t>0 or t==0 and d>=0 for t,d in h))
        rrnew = dot(r,r)
        records.append(dict(iteration=j+1, columns=len(h), energy=str(en),
                            refund=str(refund), gradient_columns=len(r)))
        if not rrnew:
            break
        p = add(scale(r,-1),scale(p,rrnew/rr))
        rr,last = rrnew,en
    return h, dict(N=len(xs),initial_energy=str(e0),rows=records)


def krylov_checks(checker):
    out = {}
    configs = [('cycle1',1,14,4,3,1),('source27',27,6,3,3,1),
               ('source10',10,5,3,3,1),('ge_bin',61570880603,7,2,3,1),
               ('minus5',5,12,3,3,-1),('five7',7,7,2,5,1)]
    for label,n,N,k,a,c in configs:
        _,out[label] = cg(orbit(n,N,a,c),k,checker,label)
    out['windows'] = {}
    for label,n,A,B,k in [('source27',27,4,6,1),('source10',10,4,5,1),
                          ('ge_bin',61570880603,7,14,1),('cycle1',1,12,14,2)]:
        xs = orbit(n,B)
        h,old = cg(xs[:A],k,checker,label+' old')
        ea = energy(h,xs[:A])
        grad = energy(h,xs)-ea
        h2,new = cg(xs,k,checker,label+' refit',h)
        eb = energy(h2,xs)
        refund = sum(Q(r['refund']) for r in new['rows'])
        require(checker,label+' signed window identity',eb-ea==grad-refund)
        out['windows'][label] = dict(A=A,B=B,old=old,new=new,gradient=str(grad),
                                      refund=str(refund),unpaid=str(eb-ea))
    # A genuinely attained tolerance test in an exactly soluble tiny case.
    h,rec = cg(orbit(1,1),3,checker,'one-row certificate')
    require(checker,'zero gradient is exact optimum',plus(product(density_coefficients([1]),h))=={} and energy(h,[1])==3)
    out['one_row'] = rec
    return out


def diagonal(K):
    out = Counter()
    for (x,y),v in K.items():
        out[y-x] += v
    return out


def pair_checks(checker):
    records = []
    configs = [(1,16,2,3,1),(27,4,2,3,1),(27,6,2,3,1),(10,5,2,3,1),
               (61570880603,42,7,3,1),(37,15,2,3,1),(10075,54,24,3,1),
               (7,42,7,5,1),(5,12,3,3,-1)]
    for n,N,l,a,c in configs:
        xs = orbit(n,N+1,a,c)
        K = Counter((xs[t],xs[t+l]) for t in range(N-l))
        R = Counter()
        for (x,y),v in K.items():
            R[step(x,a,c),step(y,a,c)] += v
        target = Counter((xs[t],xs[t+l]) for t in range(N+1-l))
        head = Counter({(n,xs[l]):1})
        require(checker,f'pair reset and original head {(n,N,l,a,c)}',R+head==target)
        # The four parity evaluations are computed independently of step().
        projected = Counter()
        k = (a+c)//2
        for (x,y),v in K.items():
            xx,yy = x//2,y//2
            if x%2==0 and y%2==0:
                d = yy-xx
            elif x%2 and y%2==0:
                d = yy-a*xx-k
            elif x%2==0 and y%2:
                d = a*yy-xx+k
            else:
                d = a*(yy-xx)
            projected[d] += v
        new = diagonal(target)
        new[0] += N+1-l
        direct = diagonal(R)
        direct[0] += N-l+1
        direct[xs[l]-n] += 1
        require(checker,f'four parity terms and D source {(n,N,l,a,c)}',
                projected==diagonal(R) and new==direct)
        records.append(dict(source=n,N=N,lag=l,a=a,c=c,pair_norm=norm(K),
                            reset_pair_norm=norm(R),diagonal_norm=norm(diagonal(K)),
                            reset_diagonal_norm=norm(diagonal(R)),new_diagonal_norm=norm(diagonal(target))))
    for n,N,l,want in [(37,15,2,(13,13,17,21,22)),(10075,54,24,(30,30,32,30,33))]:
        row = next(r for r in records if (r['source'],r['N'],r['lag'])==(n,N,l))
        got = tuple(row[k] for k in ['pair_norm','reset_pair_norm','diagonal_norm','reset_diagonal_norm','new_diagonal_norm'])
        require(checker,f'nonmonotone diagonal witness {n}',got==want and len(set(orbit(n,N+1)))==N+1)
    xs,pre,period = complete(19)
    require(checker,'full-pd source19 mixed-parity compression failure',
            v2(xs[0]+1)==2 and max(v2(x+1) for x in xs)==2 and
            [(xs[t],xs[t+3]) for t in (0,5)]==[(19,22),(17,20)] and
            [step(xs[t+3])-step(xs[t]) for t in (0,5)]==[-18,-16] and
            len(set(xs[:10]))==10)
    return dict(rows=records,mixed_witness=dict(source=19,lag=3,times=[0,5],states=xs,preperiod=pre,period=period))


def block_checks(checker):
    families = [('ge_bin',['1101110','1110110'],6,61570880603,(0,1,1,1,1,0),200,3),
                ('thirds',['110','101'],8,106603,(0,1,1,0,1,0,1,1),111,3),
                ('elevenths',['11110111000','11110110100'],4,924287004271,(1,1,0,1),291,4)]
    expected_affines = {'1101110':(243,287,128),'1110110':(243,251,128),
                        '110':(9,5,8),'101':(9,7,8),
                        '11110111000':(2187,2363,2048),'11110110100':(2187,2491,2048)}
    out = {}
    for label,blocks,K,n,want_code,want_pre,V in families:
        bs = [tuple(map(int,b)) for b in blocks]
        for word,bits in zip(blocks,bs):
            require(checker,'native affine '+word,affine(bits)==expected_affines[word])
        candidates = []
        for code in codes([0,1],repeat=K):
            word = sum((bs[j] for j in code),())
            candidates.append((residue(word),code))
        require(checker,label+' bounded code enumeration',min(candidates)==(n,want_code))
        word = sum((bs[j] for j in want_code),())
        xs = orbit(n,len(word)+1)
        require(checker,label+' original parity prefix',tuple(x%2 for x in xs[:-1])==word)
        fin,pre,period = complete(n)
        require(checker,label+' exact eventual orbit',pre==want_pre and period==2)
        cuts = full_pd_cuts(n,len(word),V)
        out[label] = dict(blocks=blocks,source=n,code=want_code,prefix=len(word),
                          states=xs,preperiod=pre,period=period,full_pd_cuts=cuts,
                          full_pd_depths=[v2(xs[k]+1) for k in cuts])
    require(checker,'original GE depth3 full-pd cuts',
            [k for k in out['ge_bin']['full_pd_cuts'] if v2(out['ge_bin']['states'][k]+1)==3]==[3,7,14,21,28,38])
    require(checker,'GE first entry to one',orbit(61570880603,203).index(1)==201)
    require(checker,'native eleven-block full-pd starts',all(k in out['elevenths']['full_pd_cuts'] for k in [0,11,22,33]))
    bridges = []
    for p,q,A,B,blocks in [(9,8,2,5,['110','101']),
                           (2187,2048,128,17,['11110111000','11110110100'])]:
        for e,word in enumerate(blocks):
            bits = tuple(map(int,word))
            a,b,den = affine(bits)
            r = (-e*pow(p,-1,q))%q
            require(checker,f'Z bridge affine and guard {(p,q,e)}',
                    (a,den)==(p,q) and b==(p-q)*B+A*e and (A*r-B)%q==residue(bits)%q)
            ok = True
            for k in range(1,11):
                g = r+k*q
                gp = (p*g+e)//q
                xs = orbit(A*g-B,len(bits)+1)
                ok = ok and (p*g+e)%q==0 and tuple(x%2 for x in xs[:-1])==bits and xs[-1]==A*gp-B
            require(checker,f'Z bridge positive finite controls {(p,q,e)}',ok)
            bridges.append(dict(p=p,q=q,A=A,B=B,e=e,g_residue=r,x_residue=(A*r-B)%q,word=word))
    out['bridges'] = bridges
    return out


def filter_checks(checker):
    out = {}
    for n,a,c,p,bound in [(1,3,1,2,10),(5,3,-1,3,14),(1,3,-1,1,6)]:
        h = {(0,0):1,(p,0):-1}
        require(checker,f'persistent signed cycle {(n,a,c)}',
                all(energy(h,orbit(n,N,a,c))<=bound for N in [1,2,3,4,6,14,32,64,128]))
    for n,N,M,a,c in [(27,4,32,3,1),(27,6,32,3,1),(10,5,2,3,1),
                       (1,42,16,3,1),(61570880603,42,16,3,1),(7,42,16,5,1),(5,12,16,3,-1)]:
        xs = orbit(n,N,a,c)
        F = marked(xs)
        h = {(0,0):1,(2,M):-1}
        ho = {(0,0):1,(2,M//2):-1}
        defect = add(reset(product(h,F),a,c),scale(product(ho,reset(F,a,c)),-1))
        expected = {}
        for t,x in enumerate(xs):
            if x%2:
                expected[t+3,step(x,a,c)+M//2] = 1
                expected[t+3,step(x,a,c)+a*M//2] = -1
        require(checker,f'all old-row covariance {(n,N,M,a,c)}',defect==expected and norm(defect)==2*sum(x%2 for x in xs))
        require(checker,f'original source reset {(n,N,a,c)}',
                add(reset(F,a,c),{(0,n):1})==marked(orbit(n,N+1,a,c)))
        out[str((n,N,M,a,c))] = dict(defect_norm=norm(defect),energy=energy(h,xs))
    xs = orbit(27,6)
    require(checker,'source27 m32 complementary new rows',xs[4:6]==[47,71] and (xs[4]+1)%32!=0 and
            (step(xs[4])+16,step(xs[4])+48)==(87,119))
    require(checker,'source27 full-pd endpoints',all(k in full_pd_cuts(27,7,4) for k in [4,6]))
    # The original zero row is not substituted for the full field.
    zero4 = {(t,(x+1)//32):1 for t,x in enumerate(xs[:4]) if (x+1)%32==0}
    zero6 = {(t,(x+1)//32):1 for t,x in enumerate(xs) if (x+1)%32==0}
    require(checker,'source27 selected zero row unchanged',zero4==zero6=={(3,1):1})
    for label,n,a,M,want_defect in [('ge_bin',61570880603,3,16,Q(15,1024)),
                                   ('cycle1',1,3,16,Q(21,2048)),('five7',7,5,16,Q(13,1024))]:
        xs = orbit(n,42,a)
        h,ho = {(0,0):Q(1)},{(0,0):Q(1)}
        for j in range(64):
            h[2,M*a**j]=-Q(1,64)
            ho[2,(M//2)*a**j]=-Q(1,64)
        defect = add(reset(product(h,marked(xs)),a),scale(product(ho,reset(marked(xs),a)),-1))
        e = energy(h,xs)
        require(checker,label+' dilation average small defect but large energy',norm(defect)==want_defect and e==Q(5525,64))
        out[label+'_average'] = dict(energy=str(e),defect_norm=str(norm(defect)))
    for n,N,want in [(27,6,Q(151,13)),(61570880603,42,Q(5607,85))]:
        xs = orbit(n,N)
        counts = Counter({0:N-2})
        for t in range(N-2):
            d = xs[t+2]-xs[t]
            if d>=0:
                counts[d]+=1
        h = {(0,0):Q(1)}
        h.update({(2,d):-Q(v,2*N+1) for d,v in counts.items()})
        formula = Q(2*N+1)-Q(sum(v*v for v in counts.values()),2*N+1)
        require(checker,f'complete single-lag optimum {(n,N)}',energy(h,xs)==formula==want)
        out[str(n)+'_single_lag'] = str(formula)
    xs = orbit(1,4)
    e2 = energy({(0,0):1,(1,0):4},xs[:2])
    e4 = energy({(0,0):1,(2,0):-1},xs)
    require(checker,'endpoint-energy increment counterexample',e2==93 and e4==10 and Q(10,93)<Q(1,5))
    one,other = orbit(1,8),orbit(65,8)
    require(checker,'offset scaling ends at parity split',
            [x%2 for x in one[:6]]==[x%2 for x in other[:6]] and
            (one[6],other[6])==(1,28) and other[7]-one[7]==12)
    require(checker,'cycle charge analytic rational margins',2*42**2<60**2 and Q(1,81)>Q(1,100))
    return out


def collect(checker):
    return dict(filters=filter_checks(checker),pairs=pair_checks(checker),
                blocks=block_checks(checker),krylov=krylov_checks(checker))
