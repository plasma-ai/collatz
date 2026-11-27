"""Exact checks: native prime layers, fixed-source offset controls,
and the fully refunded real/odd inverse problem. Author evidence only.

All checks remain active with python -O. No cached output is an input.
"""
from fractions import Fraction as F
import json
import math

from flint import fmpq, fmpq_mat, fmpz_mat

from util.modules import native
from util.lattices import normalize
from util.full_conductor import unit_hankel, poly_product, exact_odd_minimum
from util.checks import require as _require


def check(ok, message):
    _require(message, ok)


def vp(n, p):
    n = F(n)
    if not n:
        return math.inf
    a, b = abs(n.numerator), n.denominator
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def norm(q):
    return sum(abs(x) * 2**j for j, x in enumerate(q))


def evaluate(q):
    return sum(x * 2**j for j, x in enumerate(q))


def native_data(n, a, b, m):
    x, _, e = native(n, a, b, m)
    y, f, o = normalize(n, a, b, m)
    return dict(source=n, a=a, b=b, x=x, e=e, y=y, f=f, o=o)


def high_rows(data, d, unit_offset=False):
    a, e, o, f = data['a'], data['e'], data['o'], data['f']
    rows = []
    for k in range(d+1, 2*d):
        row = []
        for j in range(d+1):
            i = k-j
            q = F(e[i], a**o[i+1]) if unit_offset else f[i]
            q *= a**o[k+1]
            check(q.denominator == 1, "entire native row clearing")
            row.append(q.numerator)
        rows.append(row)
    return rows


def smith_profile(rows, p):
    h = fmpz_mat(rows).snf()
    diag = [abs(int(h[i, i])) for i in range(h.nrows())]
    check(all(diag), "full high-row rank")
    check(all(y % x == 0 for x, y in zip(diag, diag[1:])), "Smith divisibility")
    return dict(values=list(map(str, diag)), valuations=[vp(x, p) for x in diag])


def inverse_test(data, d):
    n, x, f, y = data['source'], data['x'], data['f'], data['y']
    m, T = 2*d, 4**d
    check(unit_hankel(x, d), "unit parity order")
    matrix = [[f[k-j] for j in range(d+1)] for k in range(d+1, m)]
    matrix += [[F(2**j) for j in range(d+1)], [y[m-j] for j in range(d+1)]]
    inv = fmpq_mat([[fmpq(q.numerator, q.denominator) for q in row] for row in matrix]).inv()
    Q = []
    for col, image in [(d-1, (1, 0)), (d, (0, 1))]:
        A = [F(str(inv[j, col])) for j in range(d+1)]
        prod = poly_product(A, f[:m])
        check(all(prod[k] == 0 for k in range(d+1, m)), "exact high contact")
        P = prod[:d+1]
        check((evaluate(A), (n*evaluate(A)+evaluate(P))/T) == image,
              "complete unchanged-source image")
        check(all(q.denominator % 2 for q in A+P), "odd coefficient clearing")
        Q.append(A+P)
    weights = [n*2**j for j in range(d+1)]+[2**j for j in range(d+1)]
    price = lambda u, v: sum(w*abs(u*q+v*r) for w, q, r in zip(weights, *Q))
    roots = {-r/q for q, r in zip(*Q) if q}
    check(roots, "nonconstant convex price")
    real_min, real_u = min((price(u, 1), u) for u in roots)
    odds = set()
    for u in roots:
        lower = 2*((u-1)//2)+1
        odds.update([lower, lower+2])
    odd_one, odd_u = min((price(u, 1), u) for u in odds)
    source_zero = price(1, 0)
    check(T <= real_min <= odd_one <= real_min+source_zero, "real minimizer and odd rounding")
    opt = exact_odd_minimum(Q[0], Q[1], weights)
    check(real_min <= opt['norm'] <= odd_one, "full odd minimum and real envelope")
    one_forced = odd_one < 3*real_min
    if one_forced:
        check(opt['v'] == 1 and opt['norm'] == odd_one, "v=1 forced below the next odd floor")
    coeff = opt['row']
    D = math.lcm(*(q.denominator for q in coeff))
    raw = [int(D*q) for q in coeff]
    alpha, beta = evaluate(raw[:d+1]), evaluate(raw[d+1:])
    check(math.gcd(*raw) == 1, "least clearing has primitive polynomial vector")
    check(math.gcd(alpha, beta) == D, "entire original content equals clearing")
    check((alpha//D, beta//D) == (opt['u'], T*opt['v']-n*opt['u']), "primitive source pair")
    check(F(n*norm(raw[:d+1])+norm(raw[d+1:]), D) == opt['norm'], "full coefficient price refunded once")
    carry_max = 0
    carry_nonzero = 0
    for k in range(d+1, m):
        carry = 0
        rank = 0
        for j in range(d+1):
            i = k-j
            if data['e'][i]:
                offset = f[i]*data['a']**data['o'][i+1]
                check(offset.denominator == 1, "ordinary offset in each carry column")
                check(data['o'][k+1]-data['o'][i+1] == rank, "successive native powers have no gaps")
                value = carry+raw[j]*int(offset)
                check(value % data['a'] == 0, "exact integer carry division")
                carry = value//data['a']
                carry_max = max(carry_max, abs(carry))
                carry_nonzero += bool(carry)
                rank += 1
        check(carry == 0, "entire high-row carry closes")
    t = [2**j*y[j] for j in range(m+1)]
    pole_bound = None
    sign_bound = None
    if all(q >= 0 for q in f[:m]):
        delta = t[m]-t[d]
        check(delta > 0, "unit order has nonconstant terminal boundary")
        pole_bound = 2*n*t[m]/delta
        check(source_zero >= pole_bound, "source-zero inverse must pay inverse tail variation")
        g = [2**i*f[i] for i in range(m)]
        r = [sum(g[k-j] for k in range(d+1, m)) for j in range(d+1)]
        if min(r) > 0:
            sign_bound = 2*n*min(r)/(max(r)*t[m])
            check(real_min >= T*(1+sign_bound), "continuous image also pays signed excess")
    return dict(d=d, Q=[[str(q) for q in row] for row in Q],
                real_u=str(real_u), real_min=str(real_min), odd_u=str(odd_u),
                odd_one=str(odd_one), mu=str(opt['norm']), u=opt['u'], v=opt['v'],
                clearing=str(D), original_content=str(D),
                primitive_pair=[str(alpha//D), str(beta//D)],
                source_zero=str(source_zero), pole_bound=str(pole_bound),
                sign_bound=str(sign_bound), boundary=[str(t[d]), str(t[m])],
                prime_clearance=vp(D, data['a']), one_forced=one_forced,
                carry_max=str(carry_max), nonzero_carries=carry_nonzero,
                prime_to_native_clearing_bits=(D//data['a']**vp(D,data['a'])).bit_length(),
                rounding_below_ternary_benchmark=source_zero/T < F(4,9)**d,
                real_active_zeros=[j for j,(q,r) in enumerate(zip(*Q)) if real_u*q+r == 0])


def bounded_offset_control(n, K, H, blocks):
    """One fixed ordinary source, all odd offsets 1 mod 2**K*3**H.

    First K parity steps agree with the literal map. Subsequent blocks
    consist of K odd steps and an optional even step, chosen by Thue-Morse.
    """
    check(n > 0 and n % 2 and K >= 2 and H >= 1, "control parameters")
    modulus = 2**K * 3**H
    literal, _, first = native(n, 3, 1, K)
    initial_odds = sum(first)
    shift = 3**(initial_odds-1+H)
    bootstrap = ((-1-literal[-1])*pow(shift, -1, 2**K)) % 2**K
    x, offsets, e, counts = [n], [], [], [0]

    def step(b):
        old = x[-1]
        bit = old % 2
        check((b > 0 and b % 2 == 1 and (b-1) % modulus == 0) if bit else b == 0,
              "literal parity and simultaneous local congruences")
        nxt = (3*old+b)//2 if bit else old//2
        check(nxt > 0, "positive ordinary endpoint")
        x.append(nxt)
        offsets.append(b)
        e.append(bit)
        counts.append(counts[-1]+bit)

    for j in range(K):
        step(1+modulus*bootstrap if j == 0 else (1 if x[-1] % 2 else 0))
    check(e == first, "unchanged-source first K parity letters")
    check(x[-1] == literal[-1]+shift*bootstrap, "entire bootstrap endpoint")
    check(x[-1] % 2**K == 2**K-1, "bootstrap reaches the block chart")
    chart_start = len(e)
    block_ends = [chart_start]
    choices = []
    for r in range(blocks):
        optional_even = r.bit_count() % 2
        choices.append(optional_even)
        start = x[-1]
        check(start % 2**K == 2**K-1, "native start of each block")
        natural_end = (3**K*(start+1)-2**K)//2**K
        unit = 3**(K-1+H)
        target = -2 if optional_even else -1
        k = ((target-natural_end)*pow(unit, -1, 2**(K+1))) % 2**(K+1)
        begin = len(e)
        for j in range(K):
            check(x[-1] % 2, "all K steps really odd")
            step(1+modulus*k if j == 0 else 1)
        check(x[-1] == natural_end+unit*k, "entire chosen block endpoint")
        check(x[-1] % 2**(K+1) == target % 2**(K+1), "chosen endpoint chart")
        if optional_even:
            step(0)
        check(e[begin:] == [1]*K+[0]*optional_even, "actual coded parity block")
        check(x[-1] % 2**K == 2**K-1, "next block starts in same chart")
        check(F(x[-1], start) >= F(3**K, 2**(K+1)), "each block expands")
        block_ends.append(len(e))
    B = 1+modulus*(2**(K+1)-1)
    check(max(offsets) <= B, "fixed finite offset bound")
    y = [F(v, 3**o) for v, o in zip(x, counts)]
    f = [F(b, 3**counts[j+1]) for j, b in enumerate(offsets)]
    t = [2**j*y[j] for j in range(len(x))]
    check(all(2*y[j+1] == y[j]+f[j] for j in range(len(e))), "complete normalized endpoint recurrence")
    check(all(t[j+1]-t[j] == 2**j*f[j] for j in range(len(e))), "positive boundary increments")
    q = F(2**(K+1), 3**K)
    block_sum = sum(F(2**s, 3**(s+1)) for s in range(K))
    bound = t[chart_start] + F(2**chart_start, 3**counts[chart_start])*B*block_sum/(1-q)
    check(t[-1] <= bound, "uniform infinite-series boundary majorant")
    return dict(source=n, a=3, b='variable', K=K, H=H, x=x, e=e, y=y, f=f, o=counts,
                offsets=offsets, B=B, boundary_bound=bound, block_ends=block_ends, choices=choices)


def serial(data):
    return {k: list(map(str, v)) if k in ['y', 'f'] else str(v) if isinstance(v, F) else v
            for k, v in data.items()}


def high_layer_detection():
    """Test the repair that keeps *all* prime layers, not a bounded truncation.

    A single positive offset change at the same source leaves every parity
    letter of this prefix unchanged. Search for a changed higher Smith layer.
    """
    found = []
    attempts = 0
    for H in [1, 2, 3]:
        witness = None
        for n in [27, 871]:
            for d in range(3, 19):
                m = 2*d
                base = native_data(n, 3, 1, m)
                if not unit_hankel(base['x'], d):
                    continue
                original = smith_profile(high_rows(base, d), 3)
                if max(original['valuations']) <= H:
                    continue
                for i in range(1, m):
                    if not base['e'][i]:
                        continue
                    for multiplier in [1, 2]:
                        offsets = [int(bit) for bit in base['e']]
                        offsets[i] += multiplier*2**m*3**H
                        x = [n]
                        for j, b in enumerate(offsets):
                            bit = x[-1] % 2
                            check(bit == base['e'][j], "same source and full parity prefix after one twist")
                            x.append((3*x[-1]+b)//2 if bit else x[-1]//2)
                        o = base['o']
                        modified = dict(source=n, a=3, b='one twist', x=x, e=base['e'], o=o,
                                        y=[F(q, 3**r) for q,r in zip(x,o)],
                                        f=[F(b, 3**o[j+1]) for j,b in enumerate(offsets)])
                        changed = smith_profile(high_rows(modified, d), 3)
                        attempts += 1
                        if original['valuations'] != changed['valuations']:
                            witness = dict(source=n, d=d, H=H, offset_position=i, offsets=offsets,
                                           multiplier=multiplier, original=original, changed=changed,
                                           data=serial(modified), inverse=inverse_test(modified, d))
                            break
                    if witness:
                        break
                if witness:
                    break
            if witness:
                break
        if witness:
            found.append(witness)
            print(json.dumps(dict(kind='higher_layer', source=witness['source'], d=witness['d'],
                                  H=H, position=witness['offset_position'],
                                  original=witness['original']['valuations'],
                                  changed=witness['changed']['valuations'])), flush=True)
    return dict(attempts=attempts, witnesses=found)


def run():
    actual = []
    for n, a, b, limit in [(27,3,1,40), (871,3,1,40), (63728127,3,1,40),
                            (5,3,-1,16), (17,3,-1,16), (13,5,1,16), (17,5,1,16)]:
        data = native_data(n, a, b, 2*limit)
        unit_orders = [d for d in range(2, limit+1) if unit_hankel(data['x'], d)]
        chosen = sorted(set(unit_orders[:2]+unit_orders[-3:]))
        for d in chosen:
            profile = smith_profile(high_rows(data, d), a)
            price = inverse_test(data, d)
            entry = dict(source=n, a=a, b=b, smith=profile, inverse=price)
            actual.append(entry)
            print(json.dumps(dict(kind='native', source=n, a=a, b=b, d=d,
                                  smith=profile['valuations'], mu_over_floor=float(F(price['mu'])/4**d),
                                  zero_over_floor=float(F(price['source_zero'])/4**d))), flush=True)
    controls = []
    for n, K, H in [(27,2,32), (27,4,32), (27,8,32), (871,2,32), (27,8,64)]:
        data = bounded_offset_control(n, K, H, 128)
        unit_orders = [d for d in range(3, 41) if unit_hankel(data['x'], d)]
        chosen = sorted(set(unit_orders[:2]+unit_orders[-3:]))
        checks = []
        for d in chosen:
            native_rows = high_rows(data, d, unit_offset=True)
            actual_rows = high_rows(data, d)
            check(all((u-v) % 3**H == 0 for r,s in zip(native_rows,actual_rows) for u,v in zip(r,s)),
                  "all full row entries agree at the specified ternary depth")
            base = smith_profile(native_rows, 3)
            actual_smith = smith_profile(actual_rows, 3)
            stable = max(base['valuations']) < H
            if stable:
                check(base['valuations'] == actual_smith['valuations'], "entire Smith valuation profile stable")
            price = inverse_test(data, d)
            checks.append(dict(d=d, native_smith=base, actual_smith=actual_smith,
                               stable=stable, inverse=price))
            print(json.dumps(dict(kind='offset', source=n, K=K, H=H, d=d,
                                  smith=actual_smith['valuations'], stable=stable,
                                  mu_over_floor=float(F(price['mu'])/4**d))), flush=True)
        controls.append(dict(data=serial(data), tests=checks))
    detection = high_layer_detection()
    payload = dict(native=actual, controls=controls, detection=detection)
    print(json.dumps(dict(native_spaces=len(actual), fixed_source_controls=len(controls),
                          offset_spaces=sum(len(c['tests']) for c in controls),
                          smith_stable=sum(t['stable'] for c in controls for t in c['tests']),
                          layer_detection_attempts=detection['attempts'],
                          layer_detection_witnesses=len(detection['witnesses']))), flush=True)

    check(len(actual)==28 and len(controls)==5 and sum(len(c["tests"]) for c in controls)==25, "53 native and offset spaces")
    check(detection["attempts"]==991 and len(detection["witnesses"])==1, "complete higher-layer detection domain")
    all_tests=[r["inverse"] for r in actual]+[t["inverse"] for c in controls for t in c["tests"]]+[r["inverse"] for r in detection["witnesses"]]
    check(len(all_tests)==54 and sum(r["one_forced"] for r in all_tests)==21, "54 inverse spaces and 21 endpoint selection certificates")
    witness=detection["witnesses"][0]
    check((witness["source"],witness["d"],witness["H"],witness["offset_position"],witness["offsets"][5])==(871,4,1,5,769), "specified offset-detection witness")
    return payload
