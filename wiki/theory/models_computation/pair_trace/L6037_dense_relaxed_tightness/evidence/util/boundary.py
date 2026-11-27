"""A first-hit union bound for the relaxed binary backbone (110)^infinity.

The ternary start is b+3u, b in (0,1), with u Haar; it is independent of
the binary backbone. This never creates a positive integer counterexample.
Every resolved first-hit input is exact; an unresolved orbit is an error.
"""
from fractions import Fraction as F


def require(test, message):
    if not test:
        raise AssertionError(message)


def step(x):
    return (3*x-1)//2 if x&1 else x//2


def minus_trace(start):
    x, s, e, word = start, 0, 0, ''
    seen = set()
    while x not in (5,7,10):
        if x in seen:
            return None
        require(len(seen)<100000, 'unresolved negative first-hit trace')
        seen.add(x)
        bit=x&1
        s+=bit; e+=1-bit; word+=str(bit)
        x=step(x)
    return s,e,x,word


def power_two(e):
    return F(2**e) if e>=0 else F(1,2**(-e))


def boundary(m, S, Etot, phase, b=0):
    # Phase 7 is original odd step 3j+1, phase 10 is 3j+2.
    p=1 if phase==7 else 2
    if phase not in (7,10) or S<p or (S-p)%2:
        return None
    j=(S-p)//2
    E=Etot-1  # remove the final side-even entry into the cycle
    require(E>=0, 'first hit includes the side even edge')
    r=(-m+(-1 if (E-j+1)%2 else 1)*(b+5))%3
    w=F(16,15) if r==2 else F(4,15) if r==1 else F(0)
    W=power_two(S-2*Etot)
    term=F(9,4)*power_two(-p)*W*w
    require(term == F(9,16)*power_two(2*(j-E))*w, 'boundary weight identity')
    require(term<=F(120,m*m), 'unconditional summand tail')
    return dict(m=m,S=S,E=E,phase=phase,j=j,r=r,W=W,term=term,b=b)


def rational_model(u, t, b=0):
    x=F(b+3*u)
    A=F(1)
    for i in range(t):
        bit='110'[i%3]
        if bit=='1':
            x=(3*x+1)/2; A*=F(3,2)
        else:
            x/=2; A/=2
    return x,A


def test_exposure(row):
    m,S,E,phase,j,r=(row[k] for k in ('m','S','E','phase','j','r'))
    b=row['b']
    p=1 if phase==7 else 2
    t=3*j+p
    minus=minus_trace(m)
    require(minus is not None and minus[2]==phase, 'selected first hit')
    w=minus[3]
    require(w.endswith('0'), 'first cycle entry is the side even edge')
    stem=w[:-1]
    require(stem.count('1')==S and stem.count('0')==E, 'stem counts')
    # Literal rational computations check the full guard. Divisibility here
    # means 3-adic integrality: denominators may be powers of two.
    allowed=[i for i in range(6) if (2**i*r-2)%3==0]
    require(bool(allowed)==bool(r), 'boundary even-exponent gate')
    for u in range(9):
        endpoint,A=rational_model(u,t,b)
        root=2*endpoint
        z=root
        for bit in stem[::-1]:
            z=2*z if bit=='0' else (2*z-1)/3
            require(z.denominator%3, 'all unexposed ternary guards')
        require(z==-m+power_two(E-j+1)*(b+5+3*u), 'exposed-state formula')
        for i in range(6):
            zz=(2**(i+1)*z-1)/3
            require((zz.denominator%3!=0)==(i in allowed), 'whole boundary guard')
            if i in allowed:
                other,_=rational_model(u+1,t,b)
                zp=2*other
                for bit in stem[::-1]:
                    zp=2*zp if bit=='0' else (2*zp-1)/3
                znext=(2**(i+1)*zp-1)/3
                require(znext-zz==power_two(i+E-j+2), 'unit Haar slope')


def run(B=10000):
    require(B%2==0 and B>=10, 'even finite cutoff includes core')
    cache={x:(0,0,x) for x in (5,7,10)}
    other_cycles=set()
    def visit(m):
        x=m; path=[]; seen={}
        while x not in cache:
            if x in seen:
                cyc=tuple(sorted(path[seen[x]:]))
                other_cycles.add(cyc)
                cache[x]=None
                break
            require(len(path)<100000, 'unresolved first-hit finite input')
            seen[x]=len(path); path.append(x); x=step(x)
        value=cache[x]
        for y in reversed(path):
            if value is not None:
                S,E,phase=value
                value=(S+(y&1),E+1-(y&1),phase)
            cache[y]=value
        return cache[m]
    core=[]
    for m in range(1,11):
        val=visit(m)
        if val is not None:
            S,E,phase=val
            W=power_two(S-2*E)
            require(m*m*W<=100,'finite core comparison')
            core.append(dict(m=m,S=S,E=E,phase=phase,W=str(W)))
    # For every m>10, the odd inequality is monotone in m. Even edges
    # have equality. This is the only analytic input in the infinite tail.
    require(F(3*11-1,2*11)**2>=2,'odd Lyapunov threshold')
    H={0:F(0),1:F(0)}; count=0; boundaries=0; selected={0:[],1:[]}
    for m in range(1,B+1,2):
        val=visit(m)
        if val is None or m in (5,7):
            continue
        count+=1
        S,E,phase=val
        W=power_two(S-2*E)
        require(m*m*W<=100,'pointwise first-hit tail bound')
        # All odd noncycle members are >=9; this also rules out any
        # pre-exposure gain in the deterministic negative side tree.
        require(m>=9,'minimum noncycle odd ancestor')
        for b in (0,1):
            row=boundary(m,S,E,phase,b)
            if row is not None:
                boundaries+=int(b==0); H[b]+=row['term']
                if row['term'] and len(selected[b])<12:
                    selected[b].append(row)
    for b in (0,1):
        for row in selected[b]:
            test_exposure(row)
    # Initial heads when b=1: first odd inverse edge follows i odd evens.
    # It leaves a Haar state with clock 3/2^(i+1); sum of clock squares=3/5.
    for i in range(12):
        for u in range(9):
            z=(2**(i+1)*(1+3*u)-1)/F(3)
            require((z.denominator%3!=0)==bool(i%2), 'initial unit-head gate')
            if i%2:
                zz=(2**(i+1)*(1+3*(u+1))-1)/F(3)
                require(zz-z==2**(i+1), 'initial unit-head Haar slope')
    require(F(9,4)*F(4,15)==F(3,5), 'initial head probability bound')
    # Literal finite dyadic prefixes do exist, with growing original sources.
    # The minimum positive 1 mod3 source for (110)^j is 3*8^j-5.
    for j in range(1,13):
        n=3*8**j-5; x=n; word=''
        for _ in range(3*j):
            bit=x&1; word+=str(bit)
            x=(3*x+1)//2 if bit else x//2
        require(word=='110'*j and x==3*9**j-5, 'finite diagonal calibration')
        require(n%3==1 and (n+5)%(8**j)==0, 'full fixed integer initial guards')
    tail=F(60,B-1)
    bounds=[]
    for b in (0,1):
        initial=F(0) if b==0 else F(3,5)
        total=initial+H[b]+tail
        claimed=F(131,500) if b==0 else F(777,1000)
        require(total<claimed, 'strict rational no-gain probability bound')
        bounds.append(dict(ternary_residue=b,initial_bound=str(initial),
                           finite_side_bound=str(H[b]),tail=str(tail),
                           total_bound=str(total),decimal=float(total),
                           claimed_upper_bound=str(claimed)))
    result=dict(cutoff=B,first_hit_count=count,boundary_count=boundaries,
                core=core,bounds=bounds,
                selected={b:[{k:str(v) if isinstance(v,F) else v for k,v in r.items()}
                             for r in selected[b]] for b in (0,1)},
                other_cycles=sorted(other_cycles))
    return result
