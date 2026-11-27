"""Finite controls and compiled native prefixes; every search scope is explicit."""
from fractions import Fraction
import random

from .core import C0, D, N0, P, JSTAR, check, affine, step, replay


def shadow(d,cap=5000):
    z=Fraction(-C0-2*d*D,D)
    states=[]
    seen={}
    odds=[0]
    word=''
    while z not in seen and len(states)<cap:
        seen[z]=len(states)
        states.append(z)
        odd=z.numerator%2
        word+='O' if odd else 'E'
        odds.append(odds[-1]+odd)
        z=(3*z+1)/2 if odd else z/2
        if z.denominator%2==0:
            raise RuntimeError('shadow left the odd-denominator lattice')
    if z not in seen:
        return None
    start=seen[z]
    return dict(start=start,period=len(states)-start,
                period_odds=odds[-1]-odds[start],states=states,
                odds=odds,word=word)


def at_clock(data,k):
    s,p=data['start'],data['period']
    if k<s:
        return data['states'][k],data['odds'][k]
    cycles,r=divmod(k-s,p)
    a=data['odds'][s]+cycles*data['period_odds']
    a+=data['odds'][s+r]-data['odds'][s]
    return data['states'][s+r],a


def exit_tape(exponent,c,horizon):
    # Return literal native shifted affine data after each suffix clock.
    v=(pow(3,exponent,1<<horizon)-c)%(1<<horizon)
    a,M=0,1-c
    rows=[(a,M)]
    word=''
    for i in range(horizon):
        odd=v%2
        word+='O' if odd else 'E'
        if odd:
            v=(3*v+1)//2
            a+=1
            M*=3
        else:
            v//=2
            M+=1<<i
        rows.append((a,M))
    return rows,word


def nearby(limit,horizon):
    names={'jstar':JSTAR,'jstar+2^256':JSTAR+2**256,
           'jstar+2^1160':JSTAR+2**1160}
    out={}
    for name,j in names.items():
        N=N0+P*j
        A=2*N//3+2
        source,sw=exit_tape(A,10,horizon)
        types={}
        unique={}
        for d in range(1,limit+1):
            if d%3==2:
                continue  # Q not canonical
            data=shadow(d)
            if data is None:
                raise RuntimeError('uncertified rational-shadow continuation')
            z,a=at_clock(data,N+36)
            if z.denominator!=1:
                raise RuntimeError('unremoved original ternary divisor')
            e=a-23
            key=(data['period'],data['period_odds'])
            types[str(key)]=types.get(str(key),0)+1
            delta=e-A
            if data['period']!=3:
                continue
            pair=(delta,-int(z))
            unique.setdefault(pair,d)
        hits=[]
        for (delta,c),d in unique.items():
            donor,dw=exit_tape(A+delta,c,horizon)
            for i,((sa,sm),(da,dm)) in enumerate(zip(source,donor)):
                if sa==delta+da and sm==dm:
                    hits.append(dict(d=d,delta=delta,c=c,tail_clock=i,
                                     source_tail=sw[:i],donor_tail=dw[:i]))
                    break
        out[name]=dict(types=types,unique=[dict(delta=k[0],c=k[1],d=v)
                                         for k,v in sorted(unique.items())],
                       hits=hits)
        print(name,'types',types,'unique',len(unique),'hits',
              [{k:v for k,v in r.items() if 'tail' not in k} |
               {'tail_clock':r['tail_clock']} for r in hits],flush=True)
    return out


def shadow_fraction(z, cap=5000):
    states, seen, odds, word = [], {}, [0], ''
    while z not in seen and len(states) < cap:
        seen[z] = len(states)
        states.append(z)
        odd = z.numerator % 2
        word += 'O' if odd else 'E'
        odds.append(odds[-1]+odd)
        z = (3*z+1)/2 if odd else z/2
        check(z.denominator % 2 == 1, 'shadow denominator')
    if z not in seen:
        return None
    start = seen[z]
    return dict(start=start, period=len(states)-start,
                period_odds=odds[-1]-odds[start], states=states,
                odds=odds, word=word)


def scaled_shadow_test(max_scale=24, offsets=60):
    """Q-1=(2^(N+36-r)-C)/D, with exact integral canonical Q.

    If both shadows enter the negative-five cycle, compare endpoints
    when each track finishes its own binary reserve. An equal endpoint
    is an exact numerical candidate and is tested at an earlier cut.
    """
    out = dict(tested=0, unresolved_shadows=[], types={}, matches=[],
               closest=[])
    A0 = 2*N0//3+2
    source = shadow_fraction(Fraction(-C0, D))
    for r in range(1, max_scale+1):
        residue = pow(2, N0+36-r, 3*D)
        base = residue % D
        if base % 2 == 0:
            base += D
        local = []
        for m in range(offsets):
            C = base+2*D*m
            if ((residue-C)//D+1) % 3 == 0:
                continue
            data = shadow_fraction(Fraction(-C, D))
            out['tested'] += 1
            if data is None:
                out['unresolved_shadows'].append([r, m, C])
                continue
            key = str((data['period'], data['period_odds']))
            out['types'][key] = out['types'].get(key, 0)+1
            if (data['period'], data['period_odds']) != (3, 2):
                continue
            z, a = at_clock(data, N0+36-r)
            delta = a-23-A0
            local.append(dict(r=r, C=C, delta=delta, z=str(z),
                              start=data['start']))
            if delta == 0 and z == -10:
                # Matching exit types must already match within the common
                # periodic region, with clocks differing by r.
                t = max(data['start'], source['start']-r)+6
                while t % 3 != (N0+36-r) % 3:
                    t += 1
                zs, sa = at_clock(source, t+r)
                zd, da = at_clock(data, t)
                check((zs, sa) == (zd, da), 'early affine match')
                out['matches'].append(dict(r=r, C=C, source_clock=t+r,
                                           donor_clock=t, odds=sa))
        if local:
            out['closest'].append(min(local, key=lambda z: abs(z['delta'])))
    check(not out['unresolved_shadows'], 'finite shadow test did not complete')
    return out


def exact_path(x):
    rows, seen, a, w = [], set(), 0, ''
    while x not in seen:
        seen.add(x)
        rows.append((x, a, w))
        if x == 1:
            return rows
        odd = x % 2
        w += 'O' if odd else 'E'
        a += odd
        x = (3*x+1)//2 if odd else x//2
    raise RuntimeError('unexpected finite test cycle')


def intercept_before_descent(limit=4000):
    """Exact finite orbits, and first mergers with all smaller canonical Q.

    No inference is made for untested inputs or uncomputed orbit tails.
    """
    index = {}
    out = dict(tested=0, expanding_before_descent=[], necessary_at_first=[])
    for R in range(2, limit+1, 2):
        if R % 3 == 0:
            continue
        path = exact_path(R-1)
        first = None
        for s, (x, a, sw) in enumerate(path):
            if x < R-1:
                break
            donors = index.get(x, ())
            any_expanding = []
            all_expanding = bool(donors)
            for Q, t, b, dw in donors:
                slope = Fraction(2**t*3**a, 2**s*3**b)
                if slope >= 1:
                    any_expanding.append(dict(R=R, Q=Q, s=s, t=t,
                                               x=x, source=sw, donor=dw,
                                               slope=str(slope)))
                else:
                    all_expanding = False
            if donors and first is None:
                first = s
                if all_expanding:
                    out['necessary_at_first'].append(any_expanding[0])
            if any_expanding:
                out['expanding_before_descent'].append(any_expanding[0])
                break
        for t, (x, b, dw) in enumerate(path):
            index.setdefault(x, []).append((R, t, b, dw))
        out['tested'] += 1
    return out


def first_crossing_intercept_test(limit=200000):
    """Find a genuinely first inverse price crossing before source descent.

    The donor portion after its entrance must stay above the original R.
    Complete finite first-descent excursions supply precisely that test.
    """
    index = {}
    out = dict(limit=limit, tested=0, candidates=0, witnesses=[])
    for R in range(4, limit+1, 2):
        if R % 3 == 0:
            continue
        x, a, word, seen, path = R-1, 0, '', set(), []
        while x >= R-1:
            check(x not in seen, 'nontrivial cycle in finite first-descent panel')
            seen.add(x)
            path.append((x, a, word))
            for Q, t, b, upper, donor in index.get(x, ()):
                if R > upper:
                    continue
                out['candidates'] += 1
                s = len(word)
                if 2**t*3**a >= 2**s*3**b:
                    out['witnesses'].append(dict(R=R, Q=Q, x=x, s=s, t=t,
                                                 source=word, donor=donor))
            odd = x % 2
            word += 'O' if odd else 'E'
            a += odd
            x = (3*x+1)//2 if odd else x//2
        upper = 10**100
        for t, (x, b, w) in enumerate(path[1:], 1):
            index.setdefault(x, []).append((R, t, b, upper, w))
            upper = min(upper, x+1)
        out['tested'] += 1
    return out


def minimum_with_budget(H, R, B, cap=300000):
    """Exact inverse descent search, complete if the finite tree exhausts.

    If r odd divisions remain, all words have value >= (2/3)^r H:
    E increases H, and O multiplies H by 2/3. This is a rigorous
    pruning rule for positive H>=2 until the first price crossing.
    With B fixed, the bound also makes the E runs finite.
    """
    stack = [(H, 0, '')]
    visited = 0
    while stack and visited < cap:
        h, b, w = stack.pop()
        visited += 1
        if h < R and h % 2 == 0 and h % 3 != 0:
            return dict(found=True, complete=True, visited=visited,
                        word=w, Q0=h, odd=b)
        r = B-b
        if (h << r) >= R*3**r or h % 3 == 1:
            continue
        stack.append((2*h-1, b, w+'E'))
        if h % 3 == 0 and b < B:
            stack.append((2*h//3, b+1, w+'O'))
    return dict(found=False, complete=not stack, visited=visited)


def conditional():
    # Exactly enumerate the ternary residues of source n for small words.
    # Forward parity is fixed independently by CRT, never resampled per cut.
    rng = random.Random(7123)
    checks = 0
    for _ in range(200):
        sw = ''.join(rng.choice('OE') for _ in range(rng.randrange(1,9)))
        iw = ''.join(rng.choice('OE') for _ in range(rng.randrange(1,10)))
        a,beta = affine(sw)
        b,delta = affine(iw[::-1])
        s,t = len(sw),len(iw)
        C = 2**t*beta-2**s*delta
        r = max(0,b-a)
        allowed = [n for n in range(3**r)
                   if (2**t*3**a*n+C) % 3**b == 0]
        expected = (1 if C % 3**min(a,b) == 0 else 0)
        check(len(allowed) == expected, 'conditional cylinder count')
        checks += 1
    # A uniform within-reserve success rate is false on arbitrarily long
    # ordinary excursions: R=2^h and its O^k cuts, k<=h.
    powers = []
    for h in (8,16,32,64,128):
        for k in (h//2,h):
            H = 3**k * 2**(h-k)
            result = minimum_with_budget(H,2**h,k)
            check(result['complete'] and not result['found'],
                  'all within-reserve paths excluded at a power cut')
            powers.append(dict(h=h,k=k,lower_bound_R=2**h,
                               complete=result['complete']))
    # Yet the guarded two-E suffix gives a high meeting: no constant-height
    # bound follows even when the source has only risen so far.
    meetings = []
    for h in (8,16,32,64):
        R,Q = 2**h,2**(h-1)
        x = replay(R-1,'O'*h+'EE')
        check(x == replay(Q-1,'O'*(h-1)+'EO'), 'high native donor')
        meetings.append(dict(h=h,R=R,Q=Q,source_clock=h+2,
                             donor_clock=h+1,endpoint=x))
    return dict(cylinder_checks=checks,power_no_reserve=powers,
                high_meetings=meetings)


def long_intercept():
    R,Q=22,20
    source='OEE'
    x=Q-1
    donor=''
    for _ in range(11):
        donor+='O' if x&1 else 'E'
        x=step(x)
    check(replay(R-1,source)==8==x,'intercept-paid native merger')
    a,beta=affine(source)
    b,delta=affine(donor)
    lam=Fraction(2)**(len(donor)-len(source))*Fraction(3)**(a-b)
    check(lam==Fraction(256,243),'strictly expanding leading coefficient')
    check(Q==Fraction(256*R-772,243),'exact numerical intercept')
    check(5*D**2<2**76,'exact long-intercept price threshold constant')
    near=shadow(7)
    check((near['start'],near['period'],near['period_odds'])==(39,1,0),
          'nearby terminating donor shadow')
    check(near['states'][39]==0 and near['odds'][39]==23,
          'Q=R-14 reaches 2^(N-3) at clock 39')
    for j in (0,25,JSTAR,JSTAR+2**256,JSTAR+2**1160):
        N=N0+P*j
        z,a=at_clock(near,N+36)
        check(z==0 and a==23,'full-divisor nearby donor endpoint is 1')
    x=27
    w=''
    while x!=319:
        check(len(w)<100,'known smaller head ancestor')
        w+='O' if x&1 else 'E'
        x=step(x)
    check(28<112<284<320,'Q284 was not a minimum')
    smaller=set()
    for n in range(1,27):
        y=n
        visited=set()
        while y!=1:
            check(y not in visited,'smaller control input has not terminated')
            visited.add(y)
            y=step(y)
        smaller.update(visited)
        smaller.update((1,2))
    y,k=27,0
    while y not in smaller:
        y=step(y)
        k+=1
        check(k<100,'ordinary 27 first meeting')
    check((k,y)==(59,23),'complete smaller-orbit control at 27')
    return dict(expanding_example=dict(R=R,Q=Q,source_word=source,
                donor_word=donor,endpoint=8,lambda_value=str(lam),
                source_beta=beta,donor_beta=delta,
                price_interval='0 < R < 772/13'),
                nearby_zero_shadow=dict(d=7,prefix=near['word'][:39],
                    source_rank='R-14',entry_clock=39,entry='2^(N-3)',
                    clock_to_one='N+36'),
                corrected_head_ancestor=dict(R=320,Q=28,clock=len(w),word=w))
