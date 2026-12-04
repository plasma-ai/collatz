"""Exact obligations for L9763-L9768; no generated result is an input.

The unrestricted numeric inverse search uses a source bound derived from
the all-one tail. Failure to exhaust its finite domain raises even under -O.
The native family panels are tests of the symbolic proofs, not substitutes
for all-parameter arguments.
"""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

from .blocks import block, prefix_data, require, v2

WORDS = ((1, 2, 1, 1, 2), (1, 1, 2, 1, 2))
INCOMING = ((1, 1, 1, 2, 1, 1, 3, 1, 2), (1, 1, 1, 2, 1, 1, 1, 3, 2))
ORIGINALS = (1723519, 1224961663, 2081751768559,
             6852539645233079741799, 7219136416377236271195,
             2**3000-1, 4934522710657)
CONTROLS = ((3, -1, 5), (3, -1, 17), (5, 1, 5),
            (5, 1, 13), (5, 1, 17), (5, 1, 27))


def coeff(word, d=3, c=1):
    return prefix_data(word, len(word), d, c)


def replay(x, word, d=3, c=1):
    require(x > 0 and x % 2 == 1, 'positive odd replay source')
    for a in word:
        z = d*x+c
        require(a >= 1 and v2(z) == a, 'exact native valuation')
        x = z >> a
    return x


def walk(x, length, d=3, c=1):
    word = []
    for _ in range(length):
        a = v2(d*x+c)
        word.append(a)
        x = (d*x+c) >> a
    return x, tuple(word)


def native_source(word, lift=0):
    A, C = coeff(word)
    modulus = 1 << (A+1)
    return ((1 << A)-C)*pow(3**len(word), -1, modulus) % modulus + lift*modulus


def inverse_below(y, depth, threshold, d=3, c=1, node_cap=2_000_000):
    """All positive odd incoming sources below threshold within depth.

    I(m)=(2m-c)/d is the lower inverse edge. Its R-fold iterate is
    ((2/d)^R*((d-2)*m+c)-c)/(d-2). Monotonicity bounds every tail
    of length at most R once the current m>=threshold has been checked.
    """
    require(depth >= 0 and threshold > 0, 'inverse query domain')
    stack = [(y, depth, ())]
    nodes = 0
    while stack:
        m, R, rev = stack.pop()
        nodes += 1
        require(nodes <= node_cap, 'inverse query exhausted node cap')
        if m < threshold:
            word = tuple(reversed(rev))
            require(replay(m, word, d, c) == y, 'inverse hit native replay')
            return m, word, nodes
        if R == 0:
            continue
        ceiling = d**R*((d-2)*threshold+c)
        if (1 << R)*((d-2)*m+c) >= ceiling:
            continue
        b = 1
        while (1 << (R-1))*((d-2)*(1 << b)*m+2*c) < ceiling:
            p, rem = divmod((1 << b)*m-c, d)
            if rem == 0 and p > 0 and p % 2 == 1:
                stack.append((p, R-1, rev+(b,)))
            b += 1
    return None, (), nodes


def guarded(word):
    Q = F(0)
    peak = F(0)
    for a in reversed(word):
        require(a in (1, 2), 'binary reference word')
        if a == 2:
            peak = max(peak, Q)
        Q = ((1 << a)*Q+1)/3
    return peak <= F(9, 2), peak


def minimality_checks(quick=False):
    ge_cases = generic_words = generic_cases = nodes = 0
    for k in range(1, 4 if quick else 6):
        for bs in product((0, 1), repeat=k):
            word = sum((WORDS[b] for b in bs), ())
            ok, peak = guarded(word)
            require(ok and peak < 3, 'binary language suffix guard')
            for lift in (0, 1, 7, 1 << 128):
                x = native_source(word, lift)
                y = replay(x, word)
                require(y > x, 'expanding native prefix')
                found, _, count = inverse_below(y, len(word), x)
                require(found is None, 'full inverse minimum on binary word')
                ge_cases += 1
                nodes += count
    for T in range(1, 7 if quick else 10):
        for word in product((1, 2), repeat=T):
            if not guarded(word)[0]:
                continue
            generic_words += 1
            for lift in (0, 1, 7):
                x = native_source(word, lift)
                n, minimum = x, x
                for a in word:
                    n = replay(n, (a,))
                    minimum = min(n, minimum)
                found, _, count = inverse_below(n, T, minimum)
                require(found is None, 'guarded reference path minimum')
                generic_cases += 1
                nodes += count
    if not quick:
        require((ge_cases, generic_words, generic_cases) == (248, 976, 2928),
                'complete native minimality test domain')
    counterword = (1,1,1,2,1,2,1,2,1,2,1,2,2,2,2,1,2,1,2,2,1)
    ok, peak = guarded(counterword)
    require(not ok and peak == F(104605, 19683), 'unguarded counterexample retained')
    endpoint = replay(10294074479, counterword)
    p, word, count = inverse_below(endpoint, len(counterword), 10294074479)
    require(p == 8685625343 and len(word) == 18, 'native counterexample recovered')
    phase_bounds = []
    for w in WORDS:
        Q, points = F(287, 115), []
        for a in reversed(w):
            if a == 2:
                points.append(Q)
                require(Q < 3, 'symbolic phase guard')
            Q = ((1 << a)*Q+1)/3
        require(Q <= F(287, 115), 'letter invariant interval')
        phase_bounds.append(points)
    require(phase_bounds == [[F(287,115), F(251,115)],
                             [F(287,115), F(319,115)]], 'exact invariant bounds')
    return dict(ge_cases=ge_cases, generic_words=generic_words,
                generic_cases=generic_cases, nodes=nodes,
                counterexample_nodes=count, phase_bounds=[[str(q) for q in r] for r in phase_bounds])


def fold(y, c, which):
    s = v2(y+c)
    v = (y+c) >> s
    beta = v2(3**s*v-c)
    require(beta >= 2, 'unit-fold terminal guard')
    target = (3**s*v-c) >> beta
    original = (1,)*(s-1)+(beta+1,)
    require(replay(y, original, c=c) == target, 'complete native run')
    if which == 2:
        require(s >= 2, 'half-fold run guard')
        p = (y-c)//2
        incoming = (1,)*(s-2)+(2, beta-1)
    else:
        require((y+c) % 3 == 0, 'third-fold integrality guard')
        p = (y-2*c)//3
        incoming = (1,)*(s-1)+(2, beta-1)
    require(replay(p, incoming, c=c) == target, 'unit-fold native word')
    return p, target, s, incoming


def guarded_run_source(prefix, s, beta, lift):
    """CRT constructs a positive native prefix followed by the chosen run."""
    A, C = coeff(prefix)
    power = 3**len(prefix)
    target_y = C*pow(1 << A, -1, power) % power
    target_v = (target_y+1)*pow(1 << s, -1, power) % power
    modulus = 1 << (beta+1)
    low = (1+(1 << beta))*pow(3**s, -1, modulus) % modulus
    v = low+modulus*((target_v-low)*pow(modulus, -1, power) % power)
    v += modulus*power*lift
    y = (1 << s)*v-1
    x, rem = divmod((1 << A)*y-C, power)
    require(rem == 0 and x > 1, 'native CRT source positivity')
    require(replay(x, prefix) == y, 'native CRT prefix')
    return x, y


def meeting_boundary(x, original_depth, p, saving, boundary_cap):
    n, T = x, 0
    for j in range(1, boundary_cap+1):
        b = block(n)
        n, T = b.end, T+b.t
        if T >= original_depth or n == 1:
            require(walk(p, max(0, T-saving))[0] == n, 'shared actual-boundary tail')
            return j, n, T
    raise ValueError('run meeting not reached by claimed boundary')


def unit_checks(quick=False):
    limit = 1 << (10 if quick else 15)
    signed = []
    for c in (1, -1):
        half = third = 0
        for y in range(3, limit, 2):
            s = v2(y+c)
            if v2(3**s*((y+c) >> s)-c) < 2:
                continue
            if s >= 2:
                fold(y, c, 2)
                half += 1
            if (y+c) % 3 == 0:
                fold(y, c, 3)
                third += 1
        signed.append((half, third))
    if not quick:
        require(signed == [(4096, 2731), (4095, 2730)], 'signed unit-fold domain')
    for x, p, endpoint, original_cost, companion_cost in (
            (283, 159, 911, 8, 6), (359, 303, 577, 8, 5)):
        b = block(x)
        require((b.end, b.t) == (endpoint, original_cost), 'two-run boundary witness')
        require(walk(p, companion_cost)[0] == endpoint and p < x < endpoint,
                'two-run original price and native merger')
    y = walk(239, 4)[0]
    p, z, _, _ = fold(y, 1, 2)
    require((y, p, z) == (607, 303, 577) and p > 239, 'unqualified price counterexample')
    require(walk(75, 3)[0] == 1 and walk(7, 3)[0] == 13,
            'fixed oddpart companion counterexample')
    for x in ORIGINALS:
        r = v2(x+1)
        first_numerator = 3**r*((x+1) >> r)-1
        b = v2(first_numerator)
        y = first_numerator >> b
        s = v2(y+1)
        beta = v2(3**s*((y+1) >> s)-1)
        require(not (r in (2,3) and b == 1 and s >= 2 and beta >= 2),
                'seven originals outside the two-run subclass')
    rows = ((2,), (3,), (2,2), (2,3), (3,2), (2,2,2), (2,2,2,2), (2,2,2,2,2))
    expected = ((3,5,'-3/7',11), (4,19,'3/5',7), (6,85,'21/47',123),
                (7,287,'159/13',91), (7,251,'123/13',167),
                (9,1085,'573/295',1019), (12,12325,'8229/1631',8187),
                (15,131405,'98637/6487',65531))
    half_cases = third_cases = 0
    for rr, exp in zip(rows, expected, strict=True):
        prefix = sum(((1,)*(r-1)+(2,) for r in rr), ())
        A, C = coeff(prefix)
        threshold = F(C-(1 << A), (1 << (A+1))-3**len(prefix))
        residue = native_source(prefix)
        require((A, C, str(threshold), residue) == exp and residue > threshold,
                'complete half-prefix price table')
        for s, beta, lift in product((2,3,8,31,128), (2,3,9), (0,1,1 << 128)):
            x, y = guarded_run_source(prefix, s, beta, lift)
            p, _, _, _ = fold(y, 1, 2)
            require(0 < p < x and p % 3 == 0, 'half-prefix original price')
            meeting_boundary(x, len(prefix)+s, p, len(prefix), len(rr)+1)
            half_cases += 1
    constants = []
    for bs in product((0, 1), repeat=2):
        prefix = sum((WORDS[b] for b in bs), ())+(1,3)
        A, C = coeff(prefix)
        K = (C-(1 << (A+1)))//3
        constants.append(K)
        for s, beta, lift in product((1,2,3,7,31,128,511), (2,3,5,16), (0,1,1 << 256)):
            x, y = guarded_run_source(prefix, s, beta, lift)
            p, _, _, _ = fold(y, 1, 3)
            require(262144*p == 177147*x+K and p < x, 'third-prefix original price')
            meeting_boundary(x, len(prefix)+s, p, len(prefix)-1, 6)
            third_cases += 1
    require(constants == [171975,158151,145731,131907], 'four third-prefix constants')
    require((half_cases, third_cases) == (360, 336), 'large native parameter domains')
    b1 = block(479835)
    b2 = block(b1.end)
    require((b1.end, b1.t, b2.end, b1.t+b2.t) == (1459151,13,1109297,26),
            'third-fold actual boundary witness')
    require(walk(324255, 15)[0] == b2.end and 324255 < 479835 < b2.end,
            'third-fold incoming tail')
    return dict(signed_panels=signed, half_cases=half_cases, third_cases=third_cases)


def reserve_checks():
    rows, unpaid = 0, 0
    require([coeff(w) for w in INCOMING] == [(13,26387),(13,24083)],
            'reserve incoming carries')
    for i, base in enumerate((9051, 20391)):
        for k in tuple(range(65))+(1 << 128, 1 << 512):
            x = base+20736*k
            p = (7151 if i == 0 else 16111)+16384*k
            y = (17185 if i == 0 else 38713)+39366*k
            require(81*p == 64*x-33 and 0 < p < x, 'reserve original price')
            require(replay(x, WORDS[i]) == replay(p, INCOMING[i]) == y,
                    'two full native reserve words')
            b = block(x)
            require(b.t > 5 and x.bit_length() >= 14, 'strict interior meeting')
            require(walk(p, b.t+4)[0] == b.end, 'reserve actual-boundary merger')
            rows += 1
            unpaid += b.end >= x
    require((rows, unpaid) == (134, 43), 'reserve family test domain')
    for x, p, y, T in ((20391,16111,36749,10), (29787,23535,161041,11)):
        b = block(x)
        require((b.end,b.t) == (y,T) and y > x, 'reserve separation boundary')
        require(walk(p,T+4)[0] == y, 'reserve separation incoming witness')
        require(inverse_below(y,T,x)[0] is None, 'complete original-depth exclusion')
    controls = []
    for d, c, x in CONTROLS:
        b = block(x,d,c)
        p, word, nodes = inverse_below(b.end,b.t+4,x,d,c)
        if x in (5,17):
            require(p is None, 'native control minimum survives')
        else:
            require(p == (5 if x == 13 else 17), 'control smaller original retained')
        controls.append(dict(d=d,c=c,x=x,endpoint=b.end,T=b.t,p=p,
                             incoming=list(word),nodes=nodes))
    for x in ORIGINALS:
        _, w = walk(x,5)
        require(not (w in WORDS and x % 81 == 60), 'seven originals outside reserve class')
    return dict(cases=rows, unpaid=unpaid, controls=controls)


def endpoint_limit_checks():
    require(replay(423,WORDS[1]) == 805 and block(423).end == 151,
            'first-letter obstruction literal path')
    steps = 0
    for p in range(1,423,2):
        n, seen = p, set()
        while n != 1:
            require(n != 805, 'smaller source visits excluded endpoint')
            require(n not in seen and len(seen) < 100000, 'smaller orbit did not terminate')
            seen.add(n)
            n = (3*n+1) >> v2(3*n+1)
            steps += 1
    require(steps == 4122, 'complete smaller-source orbit domain')
    for x,j,y,T in ((603,1,1291,7), (2215,1,10651,9), (2215,2,115181,20)):
        n, count = x, 0
        for _ in range(j):
            b = block(n)
            n, count = b.end, count+b.t
        require((n,count) == (y,T), 'early boundary and depth')
        require(inverse_below(y,T+4,x)[0] is None, 'complete four-reserve exclusion')
    require(block(115181).end == 961, 'third boundary descent')
    rows = []
    for x in range(3,4096,2):
        if not any(native_source(w) == x % 256 for w in WORDS):
            continue
        n, T, first_unpaid = x, 0, False
        for j in range(1,4):
            b = block(n)
            n, T = b.end, T+b.t
            p, _, _ = inverse_below(n,T+4,x)
            if j == 1:
                first_unpaid = p is None
            if p is not None:
                rows.append(dict(x=x,j=j,first_unpaid=first_unpaid))
                break
        else:
            raise ValueError('finite later-boundary continuation test failed')
    require(len(rows) == 32 and max(r['j'] for r in rows) == 3,
            'all native binary starts below 4096')
    require([r['x'] for r in rows if r['first_unpaid']] == [603,1959,2215,3931],
            'exact first-boundary survivors')
    return dict(smaller_sources=211,smaller_orbit_edges=steps,continuation=rows)


def interface_checks(quick=False):
    cases = 0
    for m in range(1, 4 if quick else 7):
        for bs in product((0,1),repeat=m):
            period = sum((WORDS[b] for b in bs), ())
            _, C = coeff(period)
            p,q = 243**m,128**m
            D = p-q
            require(0 < C < 3*D, 'period carry interval')
            for N in (1,2,4,8):
                word = period*N
                x = native_source(word)
                replay(x,word)
                require((D*x+C) % q**N == 0, 'period exact divisibility')
                require(q**N <= D*x+C < p*(x+3), 'period bound')
                cases += 1
    require(cases == (56 if quick else 504), 'period test domain')
    collisions = 0
    for j in range(1, 5 if quick else 9):
        for bs in product((0,1),repeat=j):
            word = sum((WORDS[b] for b in bs), ())
            A,C = coeff(word)
            power = 3**len(word)
            residue = C*pow(1 << A,-1,power) % power
            for following in (0,1):
                nr = native_source(WORDS[following])
                Y = residue+power*((nr-residue)*pow(power,-1,256) % 256)
                x = ((1 << A)*Y-C)//power
                while x <= 0:
                    Y += 256*power
                    x += 256*(1 << A)
                require(replay(x,word) == Y, 'fixed suffix native realization')
                replay(Y,WORDS[following])
            collisions += 1
    for x,Y,b in ((21083,40027,0),(5211,9895,1)):
        require(replay(x,WORDS[0]) == Y, 'named suffix collision')
        replay(Y,WORDS[b])
    # Retain the exact counterexample to the proposed shortcut-length ratio 1.21.
    x = 1990154519345679494715849383
    bs = '1001101011000100'
    n, points = x, [x]
    for b in bs:
        for bit in ('1101110','1110110')[int(b)]:
            require(n % 2 == int(bit), 'shortcut ratio witness native bit')
            n = (3*n+1)//2 if n % 2 else n//2
        points.append(n)
    require(F(7*len(bs),x.bit_length()) == F(16,13) > F(121,100),
            'shortcut ratio exact counterexample')
    for i in range(1,len(bs)-1):
        left,right = points[i],points[i+1]
        require(left % 36 == right % 36 == 31, 'floor-map native coordinates')
        u,v = (left+5)//36,(right+5)//36
        require(243*u == 128*v+8+int(bs[i]), 'floor-map exact remainder')
    return dict(periods=cases,suffixes=collisions,ratio_witness=str(x),ratio='16/13')


def reconstruction_checks():
    cases = [(3,1,x) for x in ORIGINALS]+[(3,1,27)]+list(CONTROLS)
    rows = []
    for d,c,x in cases:
        n,T,A,C = x,0,0,0
        vals = []
        first_descent = None
        for j in range(1,22):
            if n == 1:
                break
            beforeR = F(C,d**T*x)
            b = block(n,d,c)
            start = n
            C = d**b.t*C+(1 << A)*b.C
            T,A,n = T+b.t,A+b.A,b.end
            vals.extend(b.vals)
            P,R = F(d**T,1 << A),F(C,d**T*x)
            require(x*P*(1+R) == n, 'full relative-carry identity')
            require(P*(1 << b.A)*x*(1+beforeR) == d**b.t*start,
                    'reset identity with original source')
            q = x*R
            denominator,rt = q.denominator,0
            while denominator > 1:
                require(denominator % d == 0, 'relative-carry denominator')
                denominator //= d
                rt += 1
            require(rt == T and q.numerator == C, 'count and carry reconstruction')
            total = d**rt*x+q.numerator
            ra = v2(total)
            require((ra,total >> ra) == (A,n), 'valuation and endpoint reconstruction')
            cur,parsed,power = C*c,[],d**(T-1)
            for _ in range(T-1):
                tail = cur-power
                require(tail > 0, 'native carry parser positivity')
                a = v2(tail)
                parsed.append(a)
                cur = tail >> a
                power //= d
            require(cur == 1, 'native carry parser terminal')
            parsed.append(A-sum(parsed))
            require(parsed == vals, 'full native word reconstruction')
            if n < x and first_descent is None:
                first_descent = j
        rows.append(dict(d=d,c=c,source_bits=x.bit_length(),T=T,
                         first_descent=first_descent))
    require([r['first_descent'] for r in rows[:7]] == [7,8,12,3,3,4,14],
            'seven unchanged original thresholds')
    return rows


def phases(quick=False):
    out = Path(__file__).resolve().parents[1]/'output'/'native_selection'

    def save(name, operation):
        result = operation()
        out.mkdir(parents=True,exist_ok=True)
        (out/(name+'.json')).write_text(json.dumps(result,indent=2)+'\n')
        print(f'  rebuilt {name}',flush=True)

    operations = (
        ('guarded inverse minimality', lambda: minimality_checks(quick)),
        ('native unit folds and prefix prices', lambda: unit_checks(quick)),
        ('fixed reserve native families and controls', reserve_checks),
        ('complete early endpoint exclusions', endpoint_limit_checks),
        ('integer remainder and periodic interfaces', lambda: interface_checks(quick)),
        ('exact relative carry reconstruction', reconstruction_checks),
    )
    return [(name,lambda name=name,operation=operation: save(name,operation))
            for name,operation in operations]
