"""First tests of random closing exponents, with exact literal sources.

All outputs are finite checks. The accompanying proof is in attack.md.
"""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, gcd, lcm
from collections import Counter
from pathlib import Path
import random
import json
import sys
from contextlib import redirect_stdout
from io import StringIO

EVIDENCE = Path(__file__).resolve().parents[1]
UTIL = EVIDENCE.parents[1] / 'evidence' / 'util'
sys.path.insert(0, str(UTIL))
from source import literal, uod_word, g, val
from pin_candidates import candidates


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


BLOCKS = ((1, 1, 1, 3), (1, 1, 3, 1), (1, 3, 1, 1), (3, 1, 1, 1))


def affine(word):
    s, c = F(1), F(0)
    for e in word:
        s, c = 3*s/2**e, (3*c+1)/2**e
    return s, c


def pin_check():
    recs = list(candidates(14))
    roots = sorted(set(rec[-1] for rec in recs))
    for typ, n, m, S, T, i, j, q in recs:
        p = F(3**n, 2**S)
        sig = F(3**(m+1), 2**T)
        if typ == 'WR1':
            s = (F(1), p, p*sig/q)
            weights = (F(2)**i, F(1), q*F(2)**j)
        else:
            s = (F(1), sig/q, p*sig/q)
            weights = (F(1), q*F(2)**i, q*F(2)**j)
        det = sum(weights[a]*(s[(a+1)%3]-s[(a+2)%3]) for a in range(3))
        require(det == 0, 'PIN root must satisfy the literal determinant')
    with redirect_stdout(StringIO()):
        word, M, k0 = uod_word(1)
    # Modest exact variations preserve the same period and exponent sum.
    shift_summary = []
    for t in range(51):
        word2 = list(word)
        for j in range(t):
            b = M//3 + j*7
            word2[4*b:4*b+4] = (1,1,1,1)
        word2[-1] += 2*t
        require(sum(word2) == sum(word), 'E is unchanged by the k shift')
        src = literal(word2)
        Q = g.mpz(1) << word2[-1]
        maximum = max((val(int(q.denominator*Q-q.numerator),3) for q in roots), default=0)
        shift_summary.append(dict(t=t, k=word2[-1], min_height=min(src['h']), max_pin_v3=maximum))
    # A manufactured ternary unit exercises a nonempty high resonance event.
    modulus = 3**12
    psi = pow(2, k0+2*17, modulus)
    hits = [t for t in range(51) if (pow(2,k0+2*t,modulus)-psi)%modulus == 0]
    require(hits == [17], 'unique k-shift resonance')
    return dict(recipes=len(recs), roots=list(map(str,roots)), shifts=shift_summary,
                manufactured_root=psi, manufactured_modulus=modulus, hits=hits)


def block_checks():
    maps = [affine(w) for w in BLOCKS]
    require([int(c*64) for _,c in maps] == [65,89,125,179], 'block constants')
    counts = []
    # Individual injectivity across fixed all-one blocks remains valid.
    for bits in product((0,1), repeat=4):
        live = [i for i,b in enumerate(bits) if not b]
        constants = set()
        for choices in product(range(4), repeat=len(live)):
            w = []
            it = iter(choices)
            for b in bits:
                w += [1,1,1,1] if b else list(BLOCKS[next(it)])
            s,c = affine(w)
            constants.add(c)
        require(len(constants) == 4**len(live), 'mixed fixed-type injectivity')
        counts.append(len(constants))
    # Marginal injectivity does not imply joint injectivity of FP1.
    collisions = []
    for j in (1,2,3):
        found = 0
        for choices in product(range(4), repeat=j):
            w = sum((list(BLOCKS[t]) for t in choices), []) + [1,1,1,3]
            p,c = affine(w)
            phi = c/(1-p)
            f,b = affine(w[:-1])
            q = (3*(f*phi+b)+1)/phi
            require(q == 8, 'repeated-word FP alias')
            found += 1
        collisions.append(dict(free_blocks_each_side=j, same_root_assignments=found, root=8))
    return dict(mixed_injective_counts=counts, joint_aliases=collisions)


def binomial_checks():
    rows = []
    for B in (1,2,5,10,50,100,1000):
        n = 1
        while 3**(n-1) <= B:
            n += 1
        mod = 3**n
        seen = {pow(4,t,mod) for t in range(B+1)}
        require(len(seen) == B+1, 'LTE injectivity on the count interval')
        a = comb(B,B//2)
        require(a*a*(B+1) <= (1 << (2*B)), 'elementary central binomial bound')
        rows.append(dict(B=B,n=n,distinct=len(seen),max_atom=float(F(a,2**B))))
    return rows


def trim(p):
    p=list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def add(p,q):
    return trim([(p[i] if i<len(p) else 0)+(q[i] if i<len(q) else 0) for i in range(max(len(p),len(q)))])


def mul(p,q):
    if not p or not q:
        return []
    z=[g.mpq(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            z[i+j]+=a*b
    return trim(z)


def divide(p,q):
    p,q=trim(p),trim(q)
    ans=[g.mpq(0)]*max(0,len(p)-len(q)+1)
    while p and len(p)>=len(q):
        i=len(p)-len(q)
        a=p[-1]/q[-1]
        ans[i]=a
        p=add(p,[0]*i+[-a*b for b in q])
    return trim(ans),p


def gcdpoly(p,q):
    while q:
        p,q=q,divide(p,q)[1]
    return [x/p[-1] for x in p] if p else []


def evalpoly(p,Q):
    z=g.mpq(0)
    for a in reversed(p):
        z=z*Q+a
    return z


def mixed_word(seed):
    data=json.loads((EVIDENCE/'assets'/f'word_{seed}.json').read_text())
    require((data['K'],data['E'])==(15601,24727),'retained mixed period and total exponent')
    word=[]
    toggles=[]
    for choice in data['block_choices']:
        require(choice in (-1,0,1,2,3),'retained type or permutation choice')
        toggles.append(int(choice==-1))
        word.extend((1,1,1,1) if choice==-1 else BLOCKS[choice])
    word.extend(data['terminal'])
    ell=data['K']%4 or 4
    k0=data['E']-6*len(toggles)-(ell-1)
    require(len(word)==data['K'] and sum(word)==data['E'],'retained literal length and sum')
    require(word[-1]==k0+2*sum(toggles),'retained exact closing compensation')
    return word,toggles


def mixed_source(seed, radius=12):
    word,toggles=mixed_word(seed)
    K,E,k=len(word),sum(word),word[-1]
    src=literal(word)
    require(src['K']==K and src['E']==E, 'literal mixed-law closure')
    rho=g.mpq(g.mpz(3)**K,g.mpz(1)<<E)
    require(rho>g.mpq(1,2), 'phase window')
    labs=list(range(K-radius,K))+list(range(radius))
    H=max(src['h'][t] for t in labs)
    P,C=g.mpq(1),g.mpq(0)
    maps,weights={},{}
    for t in range(K-radius,K):
        maps[t]=([0,P],[0,C])
        weights[t]=[g.mpq(2)**(H-src['h'][t])]
        if t<K-1:
            P=3*P/(1<<word[t])
            C=(3*C+1)/(1<<word[t])
    pp,bb,aa=3*P,3*C+1,g.mpq(0)
    for t in range(radius):
        maps[t]=([pp],[bb,aa])
        weights[t]=[0,g.mpq(2)**(H-src['h'][t]-k)]
        pp,bb,aa=3*pp/(1<<word[t]),3*bb/(1<<word[t]),(3*aa+1)/(1<<word[t])
    counts=Counter()
    roots=[]
    Q=g.mpz(1)<<k
    for labs3 in combinations(labs,3):
        if all(t>=K-radius for t in labs3) or all(t<radius for t in labs3):
            continue
        ll=[weights[t] for t in labs3]
        cs=[add(ll[(i+1)%3],[-a for a in ll[(i+2)%3]]) for i in range(3)]
        R,C=[],[]
        for t,cc in zip(labs3,cs):
            R=add(R,mul(cc,maps[t][0]))
            C=add(C,mul(cc,maps[t][1]))
        actual=sum(evalpoly(cc,Q)*g.mpq(src['n'][t],src['D']) for t,cc in zip(labs3,cs))
        require(evalpoly(R,Q)*g.mpq(src['n'][K-radius],src['D'])+evalpoly(C,Q)==Q*actual, 'full wrap affine identity')
        content=[]
        for cc in cs:
            content=gcdpoly(content,cc)
        require(bool(content), 'nonzero coefficient polynomial')
        R,rr=divide(R,content)
        C,rc=divide(C,content)
        require(not rr and not rc, 'formal coefficient content divides whole identity')
        gp=gcdpoly(R,C)
        require(len(gp)<=2, 'linear wrap factor')
        counts[str(len(gp)-1)]+=1
        if len(gp)==2 and gp[0]:
            roots.append(dict(labels=labs3,root=str(-gp[0]/gp[1])))
    return dict(seed=seed,K=K,E=E,toggles=sum(toggles),k=k,min_height=min(src['h']),
                radius=radius,gcd_degrees=dict(counts),nonzero_roots=roots)


def cylinders():
    rows=[]
    for name,blocks,prime,digits,labels in [
        ('binary_first',[75,76,77],2,18,[300,400,500]),
        ('binary_second',[100,101,102],2,18,[300,400,500]),
        ('ternary_wrap',[3897,3898,3899],3,13,[0])]:
        word,toggles=mixed_word(2473)
        for b in blocks:
            if toggles[b]:
                word[-1]-=2
                toggles[b]=0
            word[4*b:4*b+4]=BLOCKS[0]
        require(sum(word)==24727,'forced live-block type and adjusted k')
        residues=[]
        later=set()
        modulus=prime**digits
        for choices in product(range(4),repeat=3):
            draw=list(word)
            for b,t in zip(blocks,choices):
                draw[4*b:4*b+4]=BLOCKS[t]
            src=literal(draw)
            inv=g.invert(src['D'],modulus)
            xs=[int(src['n'][i]*inv%modulus) for i in labels]
            residues.append((xs[0]+xs[1]-2*xs[2])%modulus if len(xs)==3 else xs[0])
            if name=='binary_first':
                later.add(tuple(xs[1:]))
            elif name=='binary_second':
                later.add(xs[-1])
        require(len(set(residues))==64,'64 different fixed-type cylinder residues')
        require(not later or len(later)==1,'later residues pinned across the reset')
        rows.append(dict(name=name,distinct=len(set(residues)),modulus=modulus,
                         later_residue_count=len(later),k=word[-1]))
    return rows


def properness():
    with redirect_stdout(StringIO()):
        original,_,_=uod_word(1)
    laws=[('UOD',original)]
    for seed in (10,27,2473):
        word,toggles=mixed_word(seed)
        laws.append((str(seed),word))
    out=[]
    betas=(65,89,125,179)
    for name,word in laws:
        M=(len(word)-1)//4
        b=next(b for b in range(M) if sum(word[4*b:4*b+4])==6)
        nums=[]
        for block in BLOCKS:
            draw=list(word)
            draw[4*b:4*b+4]=block
            src=literal(draw)
            nums.append(src['n'][0])
        D=src['D']
        require(D>1 and gcd(int(D),6)==1,'positive nonunit denominator prime to six')
        scale=(g.mpz(1)<<sum(word[:4*b])) * g.mpz(3)**(len(word)-4*b-4)
        for j in range(4):
            require(nums[j]-nums[0]==scale*(betas[j]-betas[0]),'exact one-block numerator response')
        require(gcd(gcd(24,60),114)==6,'block difference gcd')
        failures=sum(n%D==0 for n in nums)
        require(failures<=3,'not all four permutations can be integral')
        out.append(dict(law=name,block=b,integral_completions=failures,proper_completions=4-failures))
    return out


def controls():
    specs=[(3,-1,[5,7]),(3,-1,[17,25,37,55,41,61,91]),
           (5,1,[13,33,83]),(5,1,[17,43,27])]
    rows=[]
    for q,c,cyc in specs:
        exps=[]
        for x,y in zip(cyc,cyc[1:]+cyc[:1]):
            z=q*x+c
            e=0
            while z%2==0:
                z//=2
                e+=1
            require(z==y, 'native integer cycle control')
            exps.append(e)
        rows.append(dict(q=q,c=c,states=cyc,valuations=exps))
    return rows


def main():
    out={}
    for label, fn in [('blocks',block_checks),('binomial',binomial_checks),('shift',pin_check),('controls',controls),('cylinders',cylinders),('properness',properness)]:
        out[label]=fn()
        print('passed',label,flush=True)
    out['mixed']=[mixed_source(s) for s in (10,27,2473)]
    with open(sys.argv[1],'w') as f:
        json.dump(out,f,indent=2)
    print('mixed',out['mixed'],flush=True)


if __name__=='__main__':
    main()
