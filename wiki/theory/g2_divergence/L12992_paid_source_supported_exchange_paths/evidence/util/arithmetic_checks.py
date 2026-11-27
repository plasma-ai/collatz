"""Exact first tests for source-sensitive repairs; no search implementation imports.

All paths are read as original-row inputs.  The periodic-center and repetition
tests are finite tests of proposed suppliers, never claims about divergence.
"""
from fractions import Fraction as F
from math import gcd, isqrt, log2
from pathlib import Path
import json

OUT = Path(__file__).resolve().parents[1] / 'assets'
N = 59718906902231428199135911
CUTS = [71, 104, 109, 112, 118, 140, 148]


def need(p, msg):
    if not p:
        raise AssertionError(msg)


def core(x):
    x = abs(x)
    need(x != 0, 'core nonzero')
    for p in (2, 3):
        while x % p == 0:
            x //= p
    return x


def v2(x):
    x = abs(x)
    need(x != 0, 'valuation nonzero')
    return (x & -x).bit_length() - 1


def orbit(n, end, p=3, sign=1):
    rows = []
    x, s, C = n, 0, 0
    for t in range(end + 1):
        need(2**t * x == p**s * n + C, 'actual prefix identity')
        rows.append(dict(t=t, s=s, C=C, x=x))
        if x % 2:
            x = (p*x + sign)//2
            C = p*C + sign*2**t
            s += 1
        else:
            x //= 2
    return rows


def coeff(word, p=3):
    s, C = 0, 0
    for t, bit in enumerate(word):
        if bit:
            C = p*C + 2**t
            s += 1
    return p**s, 2**len(word), C


def local(z, original):
    A, B = original
    a, b = 2**z['t']*A, 3**z['s']*B - A*z['C']
    d = gcd(a, b)
    return a//d, b//d


def pair(z, first, second):
    X = z['x']
    a, b = local(z, first)
    c, e = local(z, second)
    n1, n2 = a*X+b, c*X+e
    if min(n1, n2) <= 0:
        return None
    d = gcd(c*n1, a*n2)
    zz = (c*n1//d, -a*n2//d, (a*n2-c*n1)//d)
    if 0 in zz:
        return None
    CS = core(zz[0])*core(zz[1])*core(zz[2])
    J, Y = F(CS*d, a*c), max(F(n1, a), F(n2, c))
    paid = (a*a <= X**3 and c*c <= X**3 and
            max(F(n1,a), F(n2,c)) <= 2*X and 2*Y >= X)
    return dict(a=a, c=c, J=J, Y=Y, z=zz, paid=paid,
                subquarter=4*J < X, prototype=J**16 <= X**15)


def replay_paths():
    records = []
    for tag in ('fresh', 'fresh_large', 'online2', 'control110'):
        data = json.loads((OUT/f'path_{tag}.json').read_text())
        n, cuts = data['source'], data['cuts']
        hs = orbit(n, max(cuts)+1)
        rows = [data['initial']] + data['outgoing']
        triples, originals, flow = [], [], []
        q0 = F(rows[0][0]*n+rows[0][1], rows[0][0])
        for i, row in enumerate(rows):
            A, B = row
            need(A > 0 and gcd(A,B) == 1 and A*n+B > 0, 'positive primitive original')
            originals.append(tuple(row))
            if not i:
                continue
            z = hs[cuts[i-1]]
            r = pair(z, rows[i-1], row)
            need(r and r['paid'] and r['subquarter'] and r['prototype'], 'complete edge paid')
            triples.append(tuple(sorted(map(abs,r['z']))))
            q, old = F(A*n+B,A), F(rows[i-1][0]*n+rows[i-1][1],rows[i-1][0])
            ratio = q/old
            R0, S0 = core(ratio.numerator), core(ratio.denominator)
            U, V = core(old.numerator), core(old.denominator)
            need(U % S0 == 0 and V % core(q.denominator) == 0, 'source exchange')
            gg = gcd(V,R0)
            need(core(q.denominator) == V//gg, 'V flow')
            need(core(q.numerator) == U*R0//(S0*gg), 'U flow')
            need(r['J'] == F(3**z['s'],2**z['t'])*old *
                 F(core(ratio.numerator)*core(ratio.denominator)*
                   core(ratio.numerator-ratio.denominator),ratio.denominator), 'clock price')
            if i < len(cuts):
                zn = hs[cuts[i]]
                a,b = local(zn,row)
                need(a*a <= zn['x']**3 and 0 < a*zn['x']+b <= 2*a*zn['x'], 'next deadline')
            flow.append(dict(t=z['t'], S0=S0,R0=R0,
                             cumulative_denominator_core=core((q/q0).denominator)))
        records.append(dict(tag=tag, edges=len(triples), distinct_triples=len(set(triples)),
                            distinct_originals=len(set(originals)), flow=flow))
    return records


def repetitions(n, end):
    hs = orbit(n,end)
    bits = [z['x']%2 for z in hs[:-1]]
    seen = []
    for t in range(end):
        for length in range(1,(end-t)//2+1):
            w = bits[t:t+length]
            k = 1
            while t+(k+1)*length <= end and bits[t+k*length:t+(k+1)*length] == w:
                k += 1
            if k < 2:
                continue
            P,Q,C = coeff(w)
            if P <= Q:
                continue
            delta = P-Q
            E = delta*hs[t]['x']+C
            need(E > 0 and E % 2**(k*length) == 0, 'positive periodic-form divisibility')
            g = gcd(delta,C)
            need(g%2 == 1, 'odd primitive content')
            local_H = (delta+C)//g
            local_quality = F(2**v2(E), local_H)
            need(local_quality <= hs[t]['x'], 'local integer product formula')
            # Pull the same linear form all the way to the fixed original.
            AA = delta*3**hs[t]['s']
            BB = delta*hs[t]['C'] + 2**t*C
            gg = gcd(AA,BB)
            A,B = AA//gg,BB//gg
            EE = A*n+B
            quality = F(2**v2(EE),abs(A)+abs(B))
            need(quality <= n, 'complete original product formula')
            seen.append(dict(t=t,length=length,copies=k,word=''.join(map(str,w)),
                             precision=k*length,valuation=v2(E),E=E,
                             height=local_H,original_height=abs(A)+abs(B),
                             original_quality_over_n=str(quality/n),
                             quality_ratio=float(quality/n)))
    seen.sort(key=lambda x:(x['quality_ratio'],x['precision']),reverse=True)
    return dict(source=n,end=end,expanding_repeated_blocks=len(seen),
                best_original=seen[:8],longest=max(seen,key=lambda x:x['precision']) if seen else None)


def center_tests(n,end):
    hs=orbit(n,end)
    centers=[]
    for z in hs[1:]:
        delta=3**z['s']-2**z['t']
        if delta <= 0:
            continue
        g=gcd(delta,z['C'])
        row=(delta//g,z['C']//g)
        need(row[0]*n+row[1] == 2**z['t']*(z['x']-n)//g,'center evaluation')
        if row[0]*n+row[1] <= 0:
            continue
        need(local(z,row) == row,'center row fixed by its own word')
        centers.append((z['t'],row,g))
    pairs=body=cheap=prototype=0
    best=None
    for j,(t,row,g) in enumerate(centers):
        z=hs[t]
        for tau,old,oldg in centers[:j]:
            r=pair(z,old,row)
            if not r:
                continue
            pairs += 1
            if not r['paid']:
                continue
            body += 1
            cheap += int(r['subquarter'])
            prototype += int(r['prototype'])
            if best is None or r['J']/z['x'] < F(best['J_over_X']):
                best=dict(t=t,tau=tau,X=z['x'],row=row,old=old,g=g,oldg=oldg,
                          J=str(r['J']),J_over_X=str(r['J']/z['x']),
                          J_exponent=log2(r['J'])/log2(z['x']),
                          leading=(r['a'],r['c']))
    cuts=[]
    for t in CUTS:
        z=hs[t]
        active=[]
        for tau,row,g in centers:
            if tau > t:
                break
            a,b=local(z,row)
            if a*a <= z['x']**3 and 0 < a*z['x']+b <= 2*a*z['x']:
                active.append(tau)
        cuts.append(dict(t=t,center_rows_paid=active))
    return dict(source=n,end=end,centers=len(centers),pairs=pairs,body_pairs=body,
                subquarter=cheap,prototype=prototype,best=best,cuts=cuts)


def finite_tail(n,end):
    hs=orbit(n,end)
    last=hs[-1]
    kappa=F(2**end*last['x'],3**last['s'])
    samples=[]
    for t in CUTS if n == N else [40,70,75,78,84,93,99]:
        z=hs[t]
        P=F(3**z['s'],2**t)
        carry=F(z['C'],3**z['s'])
        remainder=P*(kappa-n-carry)
        need(P*kappa-z['x'] == remainder,'finite tail identity')
        samples.append(dict(t=t,tail=str(remainder),fractional_part=str(remainder%1)))
    exits=[]
    for z in hs[1:]:
        delta=2**z['t']-3**z['s']
        if delta>0 and delta*n > z['C']:
            need(z['x']<n,'finite fixed-source descent')
            exits.append(dict(t=z['t'],x=z['x'],s=z['s'],C=z['C'],delta=delta,
                              positive_margin=delta*n-z['C']))
    return dict(source=n,end=end,samples=samples,first_descent=exits[0] if exits else None)


def gap_anchors(n,end):
    hs=orbit(n,end)
    rows=[]
    for z in hs[1:]:
        if z['x'] <= n:
            continue
        A,B=3**z['s'],z['C']-2**z['t']*n
        g=gcd(A,B)
        row=(A//g,B//g)
        need(local(z,row)==(1,-n),'gap anchor local row')
        q=F(row[0]*n+row[1],row[0])
        need(q==F(2**z['t']*(z['x']-n),3**z['s']), 'gap original evaluation')
        need(core(q.denominator)==1,'gap original native denominator')
        rows.append((z['t'],row))
    pairs=body=cheap=prototype=0
    best=None
    for j,(t,row) in enumerate(rows):
        z=hs[t]
        for tau,old in rows[:j]:
            r=pair(z,old,row)
            if not r:
                continue
            L,O=t-tau,z['s']-hs[tau]['s']
            Dt,Du=hs[tau]['x']-n,z['x']-n
            K=2**L*Du-3**O*Dt
            G=gcd(3**O*Dt,2**L*Du)
            g0=gcd(core(Dt),core(Du))
            omega=core(Dt)*core(Du)//g0**2
            need(core(G)==g0,'gap common content')
            need(r['J']==omega*core(K)*F(G//g0,2**L),'exact source-gap price')
            pairs+=1
            if not r['paid']:
                continue
            body+=1
            cheap+=int(r['subquarter'])
            prototype+=int(r['prototype'])
            if best is None or r['J']/z['x'] < F(best['J_over_X']):
                best=dict(t=t,tau=tau,X=z['x'],row=row,old=old,
                          J=str(r['J']),J_over_X=str(r['J']/z['x']),
                          J_exponent=log2(r['J'])/log2(z['x']),leading=(r['a'],r['c']))
    initial=(133734320049626216811,308396621495008988467)
    initial_checks=[]
    for t in CUTS:
        got=[]
        for tau,row in rows:
            if tau>t:
                break
            r=pair(hs[t],initial,row)
            if r and r['paid'] and r['prototype']:
                got.append(tau)
        initial_checks.append(dict(t=t,initial_to_gap_prototype=got))
    return dict(source=n,end=end,rows=len(rows),pairs=pairs,body_pairs=body,
                subquarter=cheap,prototype=prototype,best=best,initial=initial_checks)


def address_checks():
    hs=orbit(N,149)
    samples=[]
    for L in [1,71,N.bit_length()-1,N.bit_length(),104,112,148,149]:
        z=hs[L]
        residue=(-z['C']*pow(3**z['s'],-1,2**L))%2**L
        need(residue==N%2**L,'actual ordinary address')
        if L>=N.bit_length():
            need(residue==N,'positive address stabilizes')
        # Close with 110 forever: the real and 2-adic sums are the same
        # positive rational, hence its actual infinite address is negative.
        R=F(z['C']+5*2**L,3**z['s'])
        need(R>0 and (R.numerator+N*R.denominator)%2**L==0,
             'positive-real negative-address periodic continuation')
        samples.append(dict(L=L,residue=residue,stabilized=residue==N,
                            periodic_continuation_sum=str(R)))
    # Aperiodic bounded-run formal word: Thue-Morse drives 110 / 1110.
    # This finite screen checks the stated block properties; aperiodicity
    # and the full bound are justified mathematically in the research note.
    blocks=['110' if i.bit_count()%2==0 else '1110' for i in range(256)]
    word=''.join(blocks)
    need(max(map(len,word.split('0')))==3,'bounded formal odd runs')
    for b in blocks:
        P,Q,C=coeff(list(map(int,b)))
        need(8*P>=9*Q,'every formal block expands by at least 9/8')
    return dict(source_bits=N.bit_length(),address_samples=samples,
                formal_blocks=len(blocks),formal_clock_length=len(word),max_odd_run=3)


def gap_repair_witness():
    record=json.loads((OUT/'source_gap_witness.json').read_text())
    n=record['source']
    hs=orbit(n,max(record['deadlines']))
    rows=record['originals']
    tau=record['initial_gap_index']
    q0=F(rows[0][0]*n+rows[0][1],rows[0][0])
    need(q0==F(2**tau*(hs[tau]['x']-n),3**hs[tau]['s']), 'actual initial gap source')
    z=hs[record['initial_payment_cut']]
    a,b=local(z,rows[0])
    need(a*a<=z['x']**3 and 0<a*z['x']+b<=2*a*z['x'],'initial payment')
    outputs=[]
    for i,t in enumerate(record['cuts']):
        old,new=rows[i],rows[i+1]
        need(all(A>0 and gcd(A,B)==1 and A*n+B>0 for A,B in (old,new)), 'primitive source rows')
        r=pair(hs[t],old,new)
        need(r and r['paid'] and r['subquarter'] and r['prototype'],'complete repair price and body')
        qold,qnew=(F(A*n+B,A) for A,B in (old,new))
        ratio=qnew/qold
        U=core(qnew.numerator)
        need(core(qnew.denominator)==core(qold.denominator)==1,'native original denominators')
        need(core(ratio.denominator)>1 and core(qold.numerator)%core(ratio.denominator)==0,
             'genuine source consumption')
        # Explicit finite source-divisor cover, avoiding a factorization oracle.
        remaining=U
        coverage=[]
        for label,x in [('n',n),('n+1',n+1)]+[(str(j),hs[j]['x']-n) for j in range(1,t+1)]:
            while (g:=gcd(remaining,x))>1:
                remaining//=g
                coverage.append((label,g))
        need(remaining==1,'outgoing core supported by accumulated actual gaps/deposits')
        zn=hs[record['deadlines'][i]]
        a,b=local(zn,new)
        need(a*a<=zn['x']**3 and 0<a*zn['x']+b<=2*a*zn['x'],'next deadline')
        outputs.append(dict(t=t,R0=core(ratio.numerator),S0=core(ratio.denominator),
                            J_over_X=str(r['J']/hs[t]['x']),coverage=coverage))
    return dict(initial_gap_index=tau,edges=len(outputs),outputs=outputs)
