"""Exact fractional-balance, signed carry-ideal, and bank-gcd controls.

The synthesis identities preserve one actual source for each finite word.
Different finite realizers do not witness a fixed-source infinite orbit.
Universal claims rest on the accompanying proofs; all guards survive -O.
"""
import itertools
import json
import math
import random
from checks import require
from chain import out, v2, v3, lg
from positive_compression import fixture, actual, normalized

def balance_data(ys, R):
    g = math.gcd(*ys)
    ys = [y // g for y in ys]
    H = sum(ys)
    W = out(H) * math.prod((out(y) for y in ys))
    m = min(ys)
    if R == 2:
        require(W >= m, 'fractional carry: W >= m')
    if R == 3:
        require(m * m <= W * (H - m), 'fractional carry: m * m <= W * (H - m)')
    return dict(ys=ys, H=H, W=W, gain=H / W, kappa=H / m, ratio=m ** (R - 1) / (W * H ** (R - 2)), fails=m ** (R - 1) > W * H ** (R - 2))

def balance_controls():
    for R, maxv in [(2, 300), (3, 110)]:
        count = 0
        best = None
        for ys in itertools.combinations_with_replacement(range(1, maxv + 1), R):
            d = balance_data(ys, R)
            if best is None or d['ratio'] > best['ratio']:
                best = d
            count += 1
            if d['fails']:
                print(json.dumps(dict(test='integer_box', R=R, count=count, counter=d)), flush=True)
                break
        else:
            print(json.dumps(dict(test='integer_box', R=R, count=count, best=best)), flush=True)
    rng = random.Random(3780)
    for R in (3,):
        count = 0
        best = None
        for bits in (10, 20, 40, 80, 160):
            low = 1 << bits
            high = low << 3
            smooth = []
            for a in range(bits + 4):
                for b in range((bits + 4) * 2 // 3 + 3):
                    for c in (1, 5, 7, 11):
                        z = (1 << a) * 3 ** b * c
                        if low <= z < high:
                            smooth.append(z)
            for _ in range(80000):
                ys = rng.choices(smooth, k=R)
                d = balance_data(ys, R)
                if best is None or d['ratio'] > best['ratio']:
                    best = d
                count += 1
                if d['fails']:
                    print(json.dumps(dict(test='balanced_smooth', R=R, bits=bits, count=count, counter=d)), flush=True)
                    break
            else:
                continue
            break
        else:
            print(json.dumps(dict(test='balanced_smooth', R=R, count=count, best=best)), flush=True)

def weak_compositions(L, R):
    if R == 1:
        yield (L,)
    else:
        for a in range(L + 1):
            for tail in weak_compositions(L - a, R - 1):
                yield (a, *tail)

def data(ys):
    total = sum(ys)
    g = math.gcd(*ys)
    prim = [y // g for y in ys]
    H = total // g
    W = out(H) * math.prod((out(y) for y in prim))
    return (H, W, g)

def fractional_test(name, ch, R, L):
    ts, N = normalized(ch)
    X = sum(ts)
    lam = lg(X) - lg(ts[0])
    columns = list(weak_compositions(L, R))
    source = [w for w in columns if all(w)]
    best = None
    count = over = sep = 0
    for a0 in source:
        for cols in itertools.product(columns, repeat=len(ts) - 1):
            weights = (a0, *cols)
            ys = [sum((w[r] * t for w, t in zip(weights, ts))) for r in range(R)]
            H, W, g = data(ys)
            if R == 2:
                require(H * ts[0] <= W * L * X, 'two fractional outputs retain the source floor')
            if R == 3:
                require(H * ts[0] ** 2 <= W * L ** 2 * X ** 2, 'three fractional outputs retain the source floor')
            phi = lg(H) - lg(W)
            mins2 = {r for r, y in enumerate(ys) if v2(y) == v2(g)}
            mins3 = {r for r, y in enumerate(ys) if v3(y) == v3(g)}
            separated = not mins2.intersection(mins3)
            if separated:
                sep += 1
            else:
                require(H * ts[0] <= W * L * X, 'fractional carry: H * ts[0] <= W * L * X')
            if H * ts[0] > W * L * L * X:
                over += 1
            if best is None or phi > best['phi']:
                best = dict(phi=phi, H=H, W=W, g=g, ys=ys, weights=weights, separated=separated)
            count += 1
    print(json.dumps(dict(name=name, R=R, L=L, N=N, n=len(ts), cases=count, lambda_=lam, over_lambda_2logL=over, separated=sep, best=best)), flush=True)

def fractional_controls():
    for name, ch in [('ramp', fixture([5, 6, 7, 8, 9], [[0]] * 4)), ('burst', fixture([7, 8, 9, 10, 11], [[0], [0, 1, 1, 0], [0, 1, 1, 0, 1, 1, 0], [0]])), ('M1', fixture([17, 1, 1, 5, 2], [[0]] * 4, 1)), ('seed7', actual(7, 1, 4))]:
        fractional_test(name, ch, 2, 3)
        fractional_test(name, ch, 3, 3)
        fractional_test(name, ch, 3, 4)

def nearest_congruence(r, Q, numerator, denominator):
    base = (numerator - r * denominator) // (Q * denominator)
    return min((r + Q * base, r + Q * (base + 1)), key=lambda c: (abs(numerator - c * denominator), c))

def digits(ts, T):
    n = len(ts)
    hs = [0] * n
    for i in range(n - 1, -1, -1):
        hs[i] = math.gcd(ts[i], hs[i + 1] if i + 1 < n else 0)
    require(T % hs[0] == 0, 'fractional carry: T % hs[0] == 0')
    residual = T
    cs = []
    local = []
    for i, t in enumerate(ts[:-1]):
        Q = hs[i + 1] // hs[i]
        r = residual // hs[i] * pow(t // hs[i], -1, Q) % Q if Q > 1 else 0
        c = nearest_congruence(r, Q, residual, t)
        require(2 * abs(c * t - residual) <= Q * t, 'fractional carry: 2 * abs(c * t - residual) <= Q * t')
        residual -= c * t
        require(residual % hs[i + 1] == 0, 'fractional carry: residual % hs[i + 1] == 0')
        cs.append(c)
        local.append(Q)
    require(residual % ts[-1] == 0, 'fractional carry: residual % ts[-1] == 0')
    cs.append(residual // ts[-1])
    require(sum((c * t for c, t in zip(cs, ts))) == T, 'fractional carry: sum((c * t for c, t in zip(cs, ts))) == T')
    for i, c in enumerate(cs):
        if i == 0:
            require(2 * abs(c) * ts[0] <= 2 * abs(T) + local[0] * ts[0], 'fractional carry: 2 * abs(c) * ts[0] <= 2 * abs(T) + local[0] * ts[0]')
        elif i == n - 1:
            require(2 * abs(c) * ts[i] <= local[i - 1] * ts[i - 1], 'fractional carry: 2 * abs(c) * ts[i] <= local[i - 1] * ts[i - 1]')
        else:
            require(2 * abs(c) * ts[i] <= local[i - 1] * ts[i - 1] + local[i] * ts[i], 'fractional carry: 2 * abs(c) * ts[i] <= local[i - 1] * ts[i - 1] + local[i] * ts[i]')
    return (cs, hs, local)

def signed_test(name, ch):
    terms, N = normalized(ch)
    if len(terms) < 3:
        return
    absorbed_clock = ch['K'] - N
    J = prefix_clock = 0
    while prefix_clock < absorbed_clock:
        prefix_clock += ch['Kl'][J]
        J += 1
    require(prefix_clock == absorbed_clock, 'the signed map retains the exact absorbed prefix')
    require(v3(terms[0]) - v3(terms[1]) <= ch['Dl'][J] + v3(ch['banks'][J]),
            'the first phase gap is paid by a bounded original prefix')
    X = sum(terms)
    B = out(X)
    ts = terms[1:]
    content = math.gcd(*ts)
    T = B * content
    if T >= X:
        return
    cs, hs, qs = digits(ts, T)
    Y = sum((c * t for c, t in zip(cs, ts)))
    Z = X - Y
    require(Y > 0 and Z > 0, 'fractional carry: Y > 0 and Z > 0')
    g = math.gcd(Y, Z)
    prim = [Y // g, Z // g]
    H = sum(prim)
    W = out(H) * math.prod((out(y) for y in prim))
    outside_content = out(content)
    require(prim == [outside_content, (1 << N) - outside_content], 'fractional carry: prim == [outside_content, (1 << N) - outside_content]')
    if outside_content == 1:
        require(v3((1 << N) - 1) == (0 if N % 2 else 1 + v3(N)), 'fractional carry: v3((1 << N) - 1) == (0 if N % 2 else 1 + v3(N))')
        require(H * (((1 << N) - 1) // 3 ** v3((1 << N) - 1)) == W * (1 << N), 'fractional carry: H * (((1 << N) - 1) // 3 ** v3((1 << N) - 1)) == W * (1 << N)')
    targets = [1, (1 << N) // 3, (1 << N) // 2, (1 << N) - 1]
    p3 = 1
    while 3 * p3 < 1 << N:
        p3 *= 3
    targets.append(p3)
    interval_height = 0
    for r in targets:
        coeffs, _, _ = digits(ts, B * content * r)
        interval_height = max(interval_height, lg(max(map(abs, coeffs))))
        value = sum((c * t for c, t in zip(coeffs, ts)))
        complement = outside_content * X - value
        require(value == B * content * r and complement == B * content * ((1 << N) - r), 'fractional carry: value == B * content * r and complement == B * content * ((1 << N) - r)')
        gg = math.gcd(value, complement)
        rr = math.gcd(r, (1 << N) - r)
        require([value // gg, complement // gg] == [r // rr, ((1 << N) - r) // rr], 'fractional carry: [value // gg, complement // gg] == [r // rr, ((1 << N) - r) // rr]')
    three_targets = [1, 3, (1 << N) - 4]
    if three_targets[-1] > 0:
        rows = [digits(ts, B * content * r)[0] for r in three_targets[:-1]]
        last = [outside_content - sum(row[i] for row in rows) for i in range(len(ts))]
        outputs = [sum(c * t for c, t in zip(row, ts)) for row in rows]
        outputs.append(outside_content * terms[0] + sum(c * t for c, t in zip(last, ts)))
        require(outputs == [B * content * r for r in three_targets], 'three signed output rows retain the original source')
        require(math.gcd(*outputs) == B * content, 'three signed outputs have exact full content')
    if p3 > 1:
        require(out((1 << N) - p3) == (1 << N) - p3, 'fractional carry: out((1 << N) - p3) == (1 << N) - p3')
    print(json.dumps(dict(name=name, k=ch['k'], N=N, log_source=lg(ch['banks'][0]), log_endpoint_content=lg(B), log_row_height=lg(max(map(abs, cs))), height_over_N=lg(max(map(abs, cs))) / N, log_first_primitive=lg(prim[0]), log_second_coefficient=lg(out(prim[1])), gain=lg(H) - lg(W), content=outside_content, sampled_interval_row_height=interval_height, ternary_target_height=lg(p3), ternary_target_coefficient_height=lg((1 << N) - p3), coefficients=cs if len(cs) <= 9 else None)), flush=True)

def signed_controls():
    for k in (4, 8, 16, 32, 64):
        ds = list(range(5, 6 + k))
        signed_test('ramp', fixture(ds, [[0]] * k))
        sts = [[0] + [1, 1, 0] * (i % 3) for i in range(k)]
        signed_test('burst', fixture(ds, sts))
    for k in (4, 8, 16, 32):
        ds = [7 + 6 * j for j in range(k + 1)]
        sts = [[0] + [1, 1, 0] * ((d + 8) // 3) for d in ds[:-1]]
        signed_test('pd_shallow_burst', fixture(ds, sts))
    signed_test('M1', fixture([17, 1, 1, 5, 2], [[0]] * 4, 1))
    signed_test('seed7', actual(7, 1, 6))
    signed_test('seed27', actual(27, 2, 7))

def toll(ch, i, j):
    E = K = 0
    for h in range(i, j):
        E = 3 ** ch['Dl'][h] * E + (ch['A'][h] << K)
        K += ch['Kl'][h]
    return E

def transport_controls():
    checks = 0
    for name, ch in [('ramp', fixture(list(range(5, 14)), [[0]] * 8)), ('burst', fixture(list(range(7, 16)), [[0] + [1, 1, 0] * (j % 3) for j in range(8)])), ('seed27', actual(27, 1, 8)), ('seed7', actual(7, 1, 8))]:
        ms = ch['banks']
        for i, j in itertools.combinations(range(len(ms)), 2):
            E = toll(ch, i, j)
            require(E % math.gcd(out(ms[i]), out(ms[j])) == 0, 'fractional carry: E % math.gcd(out(ms[i]), out(ms[j])) == 0')
        for i in range(len(ms)):
            ends = [j for j in range(len(ms)) if j != i]
            for take in itertools.combinations(ends, min(3, len(ends))):
                product = math.prod((math.gcd(out(ms[i]), out(ms[j])) for j in take))
                pair = math.prod((math.gcd(out(ms[j]), out(ms[k])) for j, k in itertools.combinations(take, 2)))
                require(out(ms[i]) * pair % product == 0, 'fractional carry: out(ms[i]) * pair % product == 0')
                checks += 1
    print(json.dumps(dict(test='gcd_inventory', cases=checks)), flush=True)
    for theta, q in [(2, 3), (4, 5), (8, 8), (16, 12)]:
        a = 3 ** theta
        b = 1 << theta + 1
        E = (a ** q - b ** q) // (a - b)
        require(E == out(E), 'fractional carry: E == out(E)')
        base = fixture([theta] * (q + 1), [[0]] * q)
        modulus = 1 << base['K'] + 1
        c = base['banks'][0] * pow(E, -1, modulus) % modulus
        M = E * c
        ch = fixture([theta] * (q + 1), [[0]] * q, M)
        require(math.gcd(M, ch['banks'][-1]) == E, "fractional carry: math.gcd(M, ch['banks'][-1]) == E")
        require(all((math.gcd(x, y) == 1 for x, y in zip(ch['banks'], ch['banks'][1:]))), "fractional carry: all((math.gcd(x, y) == 1 for x, y in zip(ch['banks'], ch['banks'][1:])))")
        require(toll(ch, 0, q) == E, 'fractional carry: toll(ch, 0, q) == E')
        print(json.dumps(dict(test='long_range_transport', theta=theta, resets=q, clock=ch['K'], log_gcd=lg(E), log_M=lg(M), all_local_tolls=1)), flush=True)

def unrestricted_control():
    """Greedy positive smooth sums remain a growing-dimensional control."""
    records=[]
    for N in (32,64,128):
        remaining=(1<<N)-1
        terms=[1]
        while remaining:
            best=1
            p3=1
            while p3<=remaining:
                exponent=(remaining//p3).bit_length()-1
                candidate=p3<<exponent
                best=max(best,candidate)
                p3*=3
            terms.append(best)
            remaining-=best
        require(sum(terms)==1<<N,'unrestricted smooth sum')
        require(all(out(t)==1 for t in terms),'unrestricted outside parts')
        carry_gcd=math.gcd(*terms[1:])
        coefficients,_,_=digits(terms[1:],carry_gcd)
        require(sum(c*t for c,t in zip(coefficients,terms[1:]))==carry_gcd,'unrestricted carry image')
        records.append(dict(N=N,terms=len(terms),raw_margin=N))
    require(16*3>16,'the exponent-one three-output extension fails')
    require(6**2>32-6,'the three-output quadratic bound fails at four outputs')
    print(json.dumps(dict(test='unrestricted_controls',records=records)),flush=True)


def main():
    balance_controls()
    fractional_controls()
    signed_controls()
    transport_controls()
    unrestricted_control()

if __name__ == '__main__':
    main()
