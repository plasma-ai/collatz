"""Exact author checks for value checks."""
from fractions import Fraction as F
import projection_checks as projection
import json
import math

from common import OUTPUT, check


def v2(n):
    check(n != 0, 'finite valuation')
    n = abs(n)
    return (n & -n).bit_length() - 1


def cost(k, z, A, B):
    return (abs(k * B - z) + abs(z - k * A)) / (B - A)


def pin(A, B, M):
    x = F(M) / B
    candidates = [(cost(k, M, A, B), k) for k in {math.floor(x), math.ceil(x)}]
    return min(candidates)


def independent_minimum(A, B, M, upper):
    # D >= |k| and B D >= |j M| give complete finite bounds.
    umax = math.floor(upper)
    jmax = math.floor(B * upper / M)
    best = None
    for k in range(-umax, umax + 1):
        for j in range(1, jmax + 1):
            value = cost(k, j * M, A, B)
            if best is None or value < best:
                best = value
    check(best is not None, 'independent minimum has a candidate')
    return best


def pins():
    count, small_M = 0, 0
    for den in (1, 3, 7):
        for aa in range(1, 15):
            for bb in range(aa + 1, 20):
                A, B = F(aa, den), F(bb, den)
                for e in range(0, 7):
                    M = 2 ** e
                    if math.ceil(F(M) / B) > F(M) / A:
                        continue
                    D, _ = pin(A, B, M)
                    brute = independent_minimum(A, B, M, D)
                    check(D == brute, 'pin formula equals full bounded enumeration')
                    check(M <= B * D < M + B, 'positive endpoint pin')
                    count += 1
                    small_M += M < B
    # At this fixed source cut the exact primitive optimum stabilizes.
    effective = []
    Y, A, B = 28, F(28), F(256, 9)
    for e in (8, 16, 40, 100):
        M = 2 ** e
        D, k = pin(A, B, M)
        value = M - Y * k
        g = math.gcd(k, value)
        check(D * B == M, 'actual seed 27 attains the ceiling')
        check((k // g, value // g) == (9, 4), 'same primitive optimum')
        check(e - v2(g) == 8, 'raw precision does not force effective precision')
        effective.append(dict(e=e, gcd=str(g), effective=e-v2(g)))
    # Signed 17-cycle, full prefix through odd ordinal four and its gap one.
    Y, A, B, full_price = 16, F(1280, 81), F(16), F(1312, 81)
    signed_word, _, _ = orbit(17, 3, -1)
    signed_f, _ = projection.source(signed_word, 3, -1)
    signed_s = [sum(F(signed_f[i]*2**i, 3**i) for i in range(m+1))
                for m in range(5)]
    check((Y+min(signed_s), Y+max(signed_s), Y-signed_s[-1])
          == (A, B, full_price), 'signed pin uses the regenerated full source')
    M = 2 ** 16
    D, k = pin(A, B, M)
    check(B * D == M and full_price / B == F(82, 81), 'signed exact support price')
    check(full_price * D > M + B, 'verbatim full-price pin fails on signed control')
    return dict(enumerated=count, M_below_B=small_M, effective=effective,
                signed=dict(Y=Y, A=str(A), B=str(B), full_price=str(full_price),
                            e=16, support_paid=str(B*D), full_paid=str(full_price*D)))


def initial_ratio_counterexample():
    # Seed seven has full source f_0=f_1=f_2=0, f_3=1, S_3=8/27.
    # The direct family uses longer actual prefixes for every larger e.
    Y, A, B, Delta = 8, F(8), F(224, 27), F(8, 27)
    word, _, _ = orbit(7)
    f, _ = projection.source(word)
    check(f[:4] == [0, 0, 0, 1], 'initialization witness retains the full seed-seven source')
    K, e0 = 20, 8
    rows = []
    for j in range(K + 1):
        e = e0 + j
        M, h = 2 ** e, 4 ** (K - j)
        u = M * h + 1
        v = M - Y * u
        g = math.gcd(u, v)
        check(g == 1, 'certificate primitive, including its two-part')
        check(Y*u+v == M, 'certificate has exact nonzero integer value')
        c3 = F(v, 1) / Delta
        c0 = u - c3
        D = abs(c0) + abs(c3)
        check(D == cost(u, M, A, B), 'complete endpoint lift')
        # Degree three polynomial P=c3/27+c0*q^3/8.
        den = math.lcm((c3 / 27).denominator, (c0 / 8).denominator)
        check(math.gcd(den*u, den*v) == den, 'full cleared image content')
        check(e+v2(den)-v2(den*g) == e, 'effective precision retained')
        ratio = F(M) / (B * D)
        rows.append(dict(j=j, e=e, u=str(u), v=str(v), paid=str(B*D),
                         ratio=str(ratio), clearing=den, effective=e))
        if j:
            check(ratio / F(rows[-2]['ratio']) > 4, 'each fully paid block gains more than four')
        check(ratio < 1, 'all certificates remain below the integer ceiling')
    claimed_lower = Delta / (2 * B)
    check(F(rows[0]['ratio']) < claimed_lower / 4 ** 18, 'arbitrary certificate lacks best-family initialization')
    check(4 ** K > 2 * B / Delta, 'claimed uniform count bound is violated')
    return dict(Y=Y, n=3, K=K, claimed_initial_lower=str(claimed_lower),
                claimed_count_bound=math.log(float(2*B/Delta),4), rows=rows)


def orbit(seed, a=3, eta=1, cap=10000):
    x, seen, word, states = seed, {}, [], []
    while x not in seen and len(word) < cap:
        seen[x] = len(word)
        states.append(x)
        b = x % 2
        word.append(b)
        x = (a*x+eta)//2 if b else x//2
    check(x in seen, 'finite orbit census reached a repeated state')
    cycle = seen[x]
    return word, states, cycle


def anchors(word):
    rows, t = [], 0
    while t < len(word):
        if word[t]:
            r = t
            while t < len(word) and word[t]:
                t += 1
            if t < len(word):
                rows.append((r, t-r))
        else:
            t += 1
    return rows


def clearance_counts(seed, D0=3):
    w, states, cyc = orbit(seed)
    # The known one/two terminal cycle has decreasing anchor scores.
    check(set(states[cyc:]) == {1, 2}, 'positive-three census uses terminal one/two cycle')
    w += w[cyc:] * 3
    an = anchors(w)
    future_max = None
    qualified = []
    for r, d in reversed(an):
        Q = max(0, future_max+2*(r+d)) if future_max is not None else 0
        if d >= D0 and Q > 3*D0:
            qualified.append((r, d, Q))
        B = 3*d-2*r
        future_max = B if future_max is None else max(future_max, B)
    return list(reversed(qualified))


def censuses():
    best = (0, None)
    for seed in range(3, 1 << 15, 2):
        q = clearance_counts(seed)
        ratio = len(q) / math.log2(seed+1)
        old = best[1]
        # Compare count/log2(Y) by integer powers, not rounded logarithms.
        if old is None or (old['seed']+1)**len(q) > (seed+1)**old['count']:
            best = (ratio, dict(seed=seed, count=len(q), anchors=q))
    signed = []
    w, _, cyc = orbit(17, 3, -1)
    check(cyc == 0 and ''.join(map(str,w)) == '11110111000', 'signed seventeen cycle')
    for repeats in (2, 4, 8):
        an = anchors(w * repeats)
        q = []
        for r, d in an:
            Q = max([0] + [3*dd-2*(rr-r-d) for rr,dd in an if rr > r])
            if d >= 2 and Q > 6:
                q.append((r,d,Q))
        signed.append(dict(repeats=repeats, count=len(q), qualified=q))
    check([r['count'] for r in signed] == [2,4,8], 'D0=2 signed qualifying count unbounded')
    return dict(D0=3, positive_seed_limit=1 << 15, max_count_per_bit=best[0],
                maximizer=best[1], signed_D0_2=signed)


def gap_one_and_slack():
    # The gap-one map is partial: exact next even gap must equal one.
    cases = []
    for d in range(1, 13):
        for m in range(1, 40, 2):
            X = 3 ** d * m
            g = v2(X - 1)
            dpartial = v2(X + 1) - 1
            oddpartial = (X + 1) >> (dpartial + 1)
            actual_next = (X - 1) >> g
            dactual = v2(actual_next + 1)
            mactual = (actual_next + 1) >> dactual
            check((g == 1) == (X % 4 == 3), 'partial map domain')
            if g == 1:
                check((dpartial, oddpartial) == (dactual, mactual), 'partial map equals actual hop')
            else:
                check(dpartial == 0, 'outside domain the proposed depth is not an anchor')
            cases.append((d,m,g,dpartial,oddpartial,dactual,mactual))
    # Formal P9 slack retains the one original chart, with no integer claim.
    R, Y, rows = F(8), 8, []
    for d in range(2, 19):
        check(R >= 2 ** d, 'complete P9 start envelope')
        slack = R / 2 ** d
        rows.append(dict(d=d, m=str(slack), log2_m=math.log2(slack)))
        for _ in range(8):
            R = F(3 ** d, 2 ** (d+1))*R + F(1,2)
    check(rows[-1]['log2_m'] > rows[-1]['d']**2, 'large P9 slack, finite supporting check')
    witness = next(row for row in cases if row[:2] == (2,1))
    return dict(exact_hops=len(cases), outside_domain_witness=witness, P9=rows)


def transverse():
    module = projection
    out = [module.test_transverse(seed,n) for seed,n in ((27,8),(27,12),(97,10),(4095,12),(77031,10))]
    return dict(exact_states=sum(len(row['rows']) for row in out), cases=out)


def ordered_value_projection():
    # The same old current values do not mean the same projected value.
    Y = 58
    y = [F(Y), F(Y)+F(2,3), F(Y)+F(2,3)]
    rows = []
    for gap in (1,2,3):
        t = 2*(2**gap-1)
        h = [F(1,4), F(0), F(t,9)]
        yy = sum(v*v for v in y) - sum(x*z for x,z in zip(y,h))**2/sum(v*v for v in h)
        BB = 2+3*Y
        alpha = F(BB*BB+9*Y*Y,4)-F(27*Y*BB,8*t)+F(81*BB*BB,32*t*t)
        detQ = F(9,4)+F(729,64*t*t)
        check(yy*detQ == alpha, 'ordered projected value equals inverse transverse scale')
        rows.append(dict(gap=gap, projected_value_squared=str(yy), alpha=str(alpha),
                         detQ=str(detQ), metric_ratio=str(alpha**2/detQ)))
    check(rows[0]['projected_value_squared'] != rows[1]['projected_value_squared'],
          'the transverse value identity retains ordered source information')
    # The contact rows are differences of full shifted current windows.
    module = projection
    counts = 0
    for a,eta,seed in ((3,1,27),(3,1,4095),(3,-1,17),(5,1,7)):
        x, w = seed, []
        for _ in range(400):
            bit = x % 2
            w.append(bit)
            x = (a*x+eta)//2 if bit else x//2
        f, _ = module.source(w,a,eta)
        n, depth = 8, 7
        S, s = [], F(0)
        for m in range(n+depth+1):
            s += F(f[m]*2**m, a**m)
            S.append(s)
        for j in range(1,depth+1):
            for m in range(n+1):
                contact = F(f[m+j],2**(n-m)*a**m)
                difference = S[m+j]-S[m+j-1]
                check(contact == F(a**j,2**(n+j))*difference, 'full-current window difference identity')
                counts += 1
    return dict(bank58=rows, shifted_current_entries=counts)


def multiplier_valuation(n, a):
    if n == 0:
        return None
    n, exponent = abs(n), 0
    while n % a == 0:
        n //= a
        exponent += 1
    return exponent


def moving_fixed_point_forms():
    """All-gap full-prefix filters and their exact content, with actual controls."""
    checked, changing, moving, examples = 0, 0, 0, []
    for seed,a,eta in ((27,3,1),(35,3,1),(751,3,1),(4095,3,1),(17,3,-1),(7,5,1)):
        Y = (a-2)*seed+eta
        x, u, v, O = seed, 1, 0, 0
        states, words, rows = [], [], []
        for t in range(600):
            states.append(x)
            rows.append((u,v,O))
            b = x % 2
            words.append(b)
            if b:
                x = (a*x+eta)//2
                u,v,O = a*u,a*v,O+1
            else:
                x //= 2
                v += eta*2**t
        an = anchors(words)
        for ii in range(len(an)-2):
            t,d = an[ii]
            tt,dd = an[ii+1]
            ttt,ddd = an[ii+2]
            gap, nextgap = tt-t-d, ttt-tt-dd
            u,v,O = rows[t]
            up,vp,Op = rows[tt]
            A, B, c = a**d, 2**(d+gap), a**d-2**(d+gap)
            H = eta*2**d*(2**gap-1)
            slope, intercept = c*u, c*v+H*2**t
            G = math.gcd(slope,intercept)
            outside = math.gcd(abs(a**d-2**d),2**gap-1)
            ka = multiplier_valuation(intercept,a)
            ka = O if ka is None else min(O,ka)
            check(G == outside*a**ka, 'complete general-block coefficient gcd')
            source_image = a**(O+d)*F(vp,up)-2**(d+gap)*a**O*F(v,u)
            check(source_image == intercept, 'full source two-term polynomial lift')
            R, RR = (a-2)*states[t]+eta, (a-2)*states[tt]+eta
            value = slope*Y+intercept
            check(value == 2**tt*(RR-R), 'fixed-point form measures actual chart change')
            if d != dd:
                E = tt+min(d,dd)
                check(v2(value)==E, 'exact nonzero primitive precision across unequal depths')
                price = abs(Y)+abs(F(vp,up))
                paid = F(a**O*(A+B),G)*price
                check(paid >= 2**E, 'full paid actual-integer ceiling')
                changing += 1
            # Moving chart fixed-point numerator, with no discarded old bank.
            cp = a**dd-2**(dd+nextgap)
            Hp = eta*2**dd*(2**nextgap-1)
            U, Up = c*R+H, cp*RR+Hp
            check(B*c*Up == A*cp*U+B*(c*Hp-cp*H), 'signed moving-root carry identity')
            moving += 1
            checked += 1
            if seed in (35,751) and ii == 0:
                examples.append(dict(seed=seed,Y=Y,d=d,gap=gap,next_depth=dd,
                                     next_chart=RR,coefficients=[slope,intercept],gcd=G,
                                     away_multiplier_content=outside,odd_part=R//2**d,
                                     next_odd_part=RR//2**dd))
            if gap==nextgap==1 and d!=dd:
                error = eta*(a**d*2**(dd+1)-a**dd*2**(d+1))
                check(v2(error)==min(d,dd)+1, 'unit-gap normalized carry two-valuation')
                check(multiplier_valuation(error,a)==min(d,dd), 'unit-gap normalized carry multiplier valuation')
    check(next(z for z in examples if z['seed']==35)['gcd']==5, 'non-multiplier content example retained')
    witness = next(z for z in examples if z['seed']==751)
    check((witness['d'],witness['gap'],witness['next_depth'],witness['odd_part'],
           witness['next_odd_part'])==(4,1,4,47,119), 'local odd-part decline counterexample')
    return dict(full_content_forms=checked,unequal_depth_precisions=changing,
                moving_root_identities=moving,examples=examples)


def run():
    out = dict(pin=pins(), initial_ratio=initial_ratio_counterexample(),
               transverse=transverse(), ordered_values=ordered_value_projection(),
               moving_forms=moving_fixed_point_forms(), gap_one=gap_one_and_slack(), census=censuses())
    target = OUTPUT/'value_checks.json'
    target.write_text(json.dumps(out, indent=2)+'\n')
    print('exact pin grid:', out['pin']['enumerated'], 'including M<B:', out['pin']['M_below_B'])
    print('full-source primitive gain blocks:', out['initial_ratio']['K'])
    print('transverse identity states:', out['transverse']['exact_states'])
    print('signed full-price witness:', out['pin']['signed'])
    print('gap-one outside-domain witness:', out['gap_one']['outside_domain_witness'])
    print('general-block complete-content tests:', out['moving_forms'])
    print('actual H1-forced qualifier census:', out['census']['maximizer'])
    print('maximum qualifier count per bit:', out['census']['max_count_per_bit'])
    print('all exact obligations passed; no all-H1 supplier asserted')
