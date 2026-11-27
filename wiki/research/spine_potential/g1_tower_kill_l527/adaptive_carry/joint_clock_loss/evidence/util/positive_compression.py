"""Exact finite positive-compression, change-of-basis, and auxiliary-point controls.

All fixtures retain one original bank. Universal conclusions rest on the
written arguments, not these samples. Runtime is a few seconds.
"""
import itertools
import json
import math
import random
from fractions import Fraction
from checks import require
from chain import chain, lg, out, realizer, set_partitions, v2, v3, word_from_blocks
from orbit import anchors_stretches, orbit_chain, select_chain

def fixture(ds, stretches, M=None):
    word = word_from_blocks(ds, stretches + [[0]])
    if M is None:
        M = realizer(word) + 1 >> ds[0]
    x = (M << ds[0]) - 1
    for bit in word:
        require(x % 2 == bit, 'positive_compression: x % 2 == bit')
        x = (3 * x + 1) // 2 if bit else x // 2
    return chain(ds, stretches, M)

def actual(seed, threshold, kmax=7):
    word = orbit_chain(seed) + [1, 0] * 10
    anchors = anchors_stretches(word)
    sel = [i for i, (_, d) in enumerate(anchors) if d >= threshold][:kmax + 1]
    ds, stretches, _ = select_chain(word, sel)
    x = seed
    for bit in word[:anchors[sel[0]][0]]:
        x = (3 * x + 1) // 2 if bit else x // 2
    return fixture(ds, stretches, x + 1 >> ds[0])

def normalized(ch):
    stack = []
    for term in ch['terms'][1:]:
        stack.append(term)
        while len(stack) >= 2 and v3(stack[-2]) <= v3(stack[-1]):
            right = stack.pop()
            stack[-1] += right
    source = ch['terms'][0]
    source_phase = v3(source)
    high = 0
    while high < len(stack) and v3(stack[high]) >= source_phase:
        source += stack[high]
        high += 1
    q = v2(source)
    vals = [source >> q] + [t >> q for t in stack[high:]]
    require(all((t % (1 << q) == 0 for t in [source] + stack[high:])), 'positive_compression: all((t % (1 << q) == 0 for t in [source] + stack[high:]))')
    require(all((v3(a) > v3(b) for a, b in zip(vals, vals[1:]))), 'positive_compression: all((v3(a) > v3(b) for a, b in zip(vals, vals[1:])))')
    require(sum(vals) == ch['X'] >> q, "positive_compression: sum(vals) == ch['X'] >> q")
    for j in range(1, len(vals)):
        require(v2(sum(vals[:j])) == v2(vals[j]), 'positive_compression: v2(sum(vals[:j])) == v2(vals[j])')
    return (vals, ch['K'] - q)

def partition_checks(name, ch):
    terms, N = normalized(ch)
    count = late = 0
    max_phi = -math.inf
    max_late_phi = -math.inf
    R_counts = {}
    X = sum(terms)
    endpoint = X >> N
    B = out(endpoint)
    b = [v2(t) for t in terms]
    p = [v3(t) for t in terms]
    for R in range(2, min(4, len(terms)) + 1):
        R_counts[R] = 0
        for groups in set_partitions(list(range(len(terms))), R):
            src = next((i for i, g in enumerate(groups) if 0 in g))
            j = next((i for i in range(1, len(terms)) if i not in groups[src]))
            ys = [sum((terms[i] for i in g)) for g in groups]
            g = math.gcd(*ys)
            gs = out(g)
            cs = [out(y // g) for y in ys]
            raw = math.prod((out(y) for y in ys))
            require(v2(g) == b[j], 'positive_compression: v2(g) == b[j]')
            require(v3(g) == p[-1] == v3(endpoint), 'positive_compression: v3(g) == p[-1] == v3(endpoint)')
            require(B % gs == 0, 'positive_compression: B % gs == 0')
            mesh = sorted(set(b[j:]))
            gaps = sorted((v - u for u, v in zip(mesh, mesh[1:])), reverse=True)
            span = b[-1] - b[j] - sum(gaps[:R - 2])
            if span >= 0:
                require(raw >= 1 << span, 'positive_compression: raw >= 1 << span')
            pm = sorted(set([p[j - 1]] + p[j:]))
            gaps3 = sorted((v - u for u, v in zip(pm, pm[1:])), reverse=True)
            span3 = p[j - 1] - p[-1] - sum(gaps3[:R - 1])
            require(raw >= 3 ** max(0, span3), 'positive_compression: raw >= 3 ** max(0, span3)')
            pow_residual = 1 << N - v2(g)
            coeffprod = math.prod(cs)
            phi = lg(pow_residual) - lg(coeffprod)
            max_phi = max(max_phi, phi)
            source_last = max(groups[src])
            ell = p[source_last] - p[-1]
            tailcoeff = math.prod((cs[i] for i in range(R) if i != src))
            require(pow_residual * terms[0] * (B // gs) * tailcoeff <= X * 3 ** ell * coeffprod, 'positive_compression: pow_residual * terms[0] * (B // gs) * tailcoeff <= X * 3 ** ell * coeffprod')
            H = X // g
            W = out(X // g) * coeffprod
            require(H * coeffprod == W * pow_residual, 'positive_compression: H * coeffprod == W * pow_residual')
            if source_last == len(terms) - 1:
                late += 1
                I = math.gcd(*(out(ys[i]) for i in range(R) if i != src))
                require(I % gs == 0, 'positive_compression: I % gs == 0')
                require(pow_residual * terms[0] * B * I <= X * gs ** 2 * coeffprod, 'positive_compression: pow_residual * terms[0] * B * I <= X * gs ** 2 * coeffprod')
                require(gs ** 2 <= B * I, 'positive_compression: gs ** 2 <= B * I')
                require(pow_residual * terms[0] <= X * coeffprod, 'positive_compression: pow_residual * terms[0] <= X * coeffprod')
                max_late_phi = max(max_late_phi, phi)
            count += 1
            R_counts[R] += 1
    return dict(name=name, terms=len(terms), K=N, partitions=count, by_R=R_counts, source_last=late, max_Phi=max_phi, max_late_Phi=max_late_phi if late else None, log_carry_ratio=math.log1p((X - terms[0]) / terms[0]) / math.log(2))

def cloud_check(name, ch, R):
    """Every partition has a small group, giving a proper homogeneous hyperplane."""
    terms, _ = normalized(ch)
    n = len(terms)
    X = sum(terms)
    q = n // R
    used = set()
    total = 0
    for groups in set_partitions(list(range(n)), R):
        i = min(range(R), key=lambda j: len(groups[j]))
        require(len(groups[i]) <= q, 'positive_compression: len(groups[i]) <= q')
        A = sum((terms[t] for t in groups[i]))
        row = [sum((terms[t] for t in g)) for g in groups]
        coeff = [-A] * R
        coeff[i] += X
        require(any(coeff), 'positive_compression: any(coeff)')
        require(sum((c * y for c, y in zip(coeff, row))) == 0, 'positive_compression: sum((c * y for c, y in zip(coeff, row))) == 0')
        used.add((i, tuple(groups[i])))
        total += 1
    cover_bound = R * sum((math.comb(n, s) for s in range(1, q + 1)))
    return dict(name=name, n=n, R=R, partitions=total, covering_hyperplanes_used=len(used), cover_bound=cover_bound)

def polynomial_root_check():
    """One-point polynomial congruence lattice: exact root or paid nonzero value."""
    cases = roots = 0
    for M, K in [(1, 16), (7, 30), (23, 38), (103, 48)]:
        for degree in (1, 2, 3, 4):
            modulus = 1 << K
            for tail in itertools.product(range(-3, 4), repeat=degree):
                constant = -sum((c * M ** i for i, c in enumerate(tail, 1)))
                for z in (-1, 0, 1):
                    coeff = [constant + z * modulus, *tail]
                    value = sum((c * M ** i for i, c in enumerate(coeff)))
                    require(value == z * modulus, 'positive_compression: value == z * modulus')
                    H = max(map(abs, coeff))
                    S = sum((M ** i for i in range(degree + 1)))
                    if H * S < modulus:
                        require(value == 0, 'positive_compression: value == 0')
                        roots += 1
                    if value:
                        require(H * S >= modulus, 'positive_compression: H * S >= modulus')
                    cases += 1
    return dict(name='polynomial_root', cases=cases, short_roots=roots)

def source_copy_check(name, ch):
    terms, N = normalized(ch)
    X = sum(terms)
    cases = nonzero_clock = 0
    max_phi = -math.inf
    for L in range(2, 13):
        if 3 ** (v3(terms[0]) - v3(terms[-1])) <= L:
            continue
        for a in range(1, L):
            for mask in range(1 << len(terms) - 1):
                ys = [a * terms[0], (L - a) * terms[0]]
                for i, term in enumerate(terms[1:]):
                    ys[mask >> i & 1] += L * term
                g = math.gcd(*ys)
                residual = N + v2(L) - v2(g)
                cs = [out(y // g) for y in ys]
                final = mask >> len(terms) - 2 & 1
                weight = a if final == 0 else L - a
                require(v3(ys[final]) == v3(L) + v3(terms[-1]), 'positive_compression: v3(ys[final]) == v3(L) + v3(terms[-1])')
                require((1 << residual) * weight * terms[0] <= L * X * math.prod(cs), 'positive_compression: (1 << residual) * weight * terms[0] <= L * X * math.prod(cs)')
                if residual:
                    require(v2(ys[0]) == v2(ys[1]) == v2(g), 'positive_compression: v2(ys[0]) == v2(ys[1]) == v2(g)')
                    nonzero_clock += 1
                max_phi = max(max_phi, residual - sum((lg(c) for c in cs)))
                cases += 1
    return dict(name=name, mechanism='two_source_copies', cases=cases, nonzero_clock=nonzero_clock, max_Phi=max_phi)

def primitive(v):
    g = math.gcd(*v)
    return [x // g for x in v]

def height(v):
    return max(map(abs, primitive(v)))

def local_proximity(c, u):
    value = sum((a * b for a, b in zip(c, u)))
    require(value, 'positive_compression: value')
    return v2(abs(value)) - min((v2(abs(x)) for x in c if x)) - min((v2(abs(x)) for x in u if x))

def signed_change_check(name, ch):
    terms, _ = normalized(ch)
    ys = [terms[0], sum(terms[1:])]
    g = math.gcd(*ys)
    products = [y // g for y in ys]
    c = [out(y) for y in products]
    u = [y // a for y, a in zip(products, c)]
    rng = random.Random(3783)
    count = 0
    for _ in range(500):
        B = primitive([rng.randint(-16, 16) for _ in range(4)])
        a, b, d, e = B
        det = a * e - b * d
        if not det:
            continue
        up = [a * u[0] + b * u[1], d * u[0] + e * u[1]]
        cp = [e * c[0] - d * c[1], -b * c[0] + a * c[1]]
        HB = max(map(abs, B))
        require(height(c) <= 2 * height(cp) * HB, 'positive_compression: height(c) <= 2 * height(cp) * HB')
        require(height(up) <= 2 * height(u) * HB, 'positive_compression: height(up) <= 2 * height(u) * HB')
        require(height(u) <= 2 * height(up) * HB, 'positive_compression: height(u) <= 2 * height(up) * HB')
        require(abs(local_proximity(cp, up) - local_proximity(c, u)) <= v2(abs(det)), 'positive_compression: abs(local_proximity(cp, up) - local_proximity(c, u)) <= v2(abs(det))')
        count += 1
    collapse = [c[0] * u[0] + (c[1] - 1) * u[1], u[1]]
    require(sum(collapse) == sum(products), 'positive_compression: sum(collapse) == sum(products)')
    require(all((x > 0 for x in collapse)), 'positive_compression: all((x > 0 for x in collapse))')
    return dict(name=name, mechanism='signed_GL2', matrices=count, old_target_bits=lg(height(c)), change_bits=lg(max(c[0], abs(c[1] - 1), 1)), new_point_outside_bits=[lg(out(x)) for x in collapse], new_target_bits=0)

def three_source_copy_check(name, ch):
    terms, N = normalized(ch)
    X = sum(terms)
    cases = 0
    max_excess = -math.inf
    for L in range(3, 8):
        if len(terms) < 3 or 1 << v2(terms[2]) <= L:
            continue
        if 3 ** (v3(terms[0]) - v3(terms[-1])) <= L:
            continue
        for a in range(1, L - 1):
            for b in range(1, L - a):
                weights = [a, b, L - a - b]
                for labels in itertools.product(range(3), repeat=len(terms) - 1):
                    ys = [w * terms[0] for w in weights]
                    for label, term in zip(labels, terms[1:]):
                        ys[label] += L * term
                    for r in range(3):
                        coef = (L if labels[0] == r else 0) - weights[r]
                        require(v2(ys[r]) == v2(abs(coef)), 'positive_compression: v2(ys[r]) == v2(abs(coef))')
                    g = math.gcd(*ys)
                    q = v2(g)
                    cs = [out(y // g) for y in ys]
                    residual = N + v2(L) - q
                    f = labels[-1]
                    delta = v2(ys[f]) - q
                    require((1 << residual) * weights[f] * terms[0] <= L * X * (1 << delta) * math.prod(cs), 'positive_compression: (1 << residual) * weights[f] * terms[0] <= L * X * (1 << delta) * math.prod(cs)')
                    require((1 << residual) * terms[0] <= L * L * X * math.prod(cs), 'positive_compression: (1 << residual) * terms[0] <= L * L * X * math.prod(cs)')
                    max_excess = max(max_excess, residual - sum((lg(c) for c in cs)) - 2 * lg(L))
                    cases += 1
    return dict(name=name, mechanism='three_source_copies', cases=cases, max_Phi_minus_2logL=max_excess)

def rank(rows):
    a = [[Fraction(x) for x in row] for row in rows]
    r = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = (a[pivot], a[r])
        a[r] = [x / a[r][col] for x in a[r]]
        for i in range(r + 1, len(a)):
            t = a[i][col]
            a[i] = [x - t * y for x, y in zip(a[i], a[r])]
        r += 1
    return r

def bank_forms_check(name, ch):
    cases = 0
    ratios = []
    for r in (1, 2, 3):
        for i in range(ch['k'] - r + 1):
            point = [1] + ch['banks'][i:i + r + 1]
            rows = []
            for l in range(r):
                row = [-ch['A'][i + l]] + [0] * (r + 1)
                row[l + 1] = -3 ** ch['Dl'][i + l]
                row[l + 2] = 1 << ch['Kl'][i + l]
                require(sum((a * b for a, b in zip(row, point))) == 0, 'positive_compression: sum((a * b for a, b in zip(row, point))) == 0')
                rows.append(row)
            require(rank(rows) == r, 'positive_compression: rank(rows) == r')
            max_toll_valuation = 0
            for left in range(i, i+r):
                E, total_K = 0, 0
                for right in range(left, i+r):
                    E = 3**ch['Dl'][right]*E + (1 << total_K)*ch['A'][right]
                    total_K += ch['Kl'][right]
                    nu = v3(E)
                    require(min(v3(ch['banks'][left]), v3(ch['banks'][right+1])) <= nu,
                            'two banks cannot both exceed the intervening toll valuation')
                    max_toll_valuation = max(max_toll_valuation, nu)
            bank_nus = [v3(m) for m in ch['banks'][i:i+r+1]]
            require(sum(bank_nus) <= max(bank_nus)+r*max_toll_valuation,
                    'at most one macroscopic ternary bank valuation in a short window')
            if i:
                prefix_D = sum(ch['Dl'][:i])
                prefix_K = sum(ch['Kl'][:i])
                E = (1 << prefix_K) * ch['banks'][i] - 3 ** prefix_D * ch['banks'][0]
                join = [-(3 ** prefix_D * ch['banks'][0] + E), 1 << prefix_K]
                require(primitive(join) == [-ch['banks'][i], 1], "positive_compression: primitive(join) == [-ch['banks'][i], 1]")
                require(height(join) == ch['banks'][i], "positive_compression: height(join) == ch['banks'][i]")
            if height(point) > 1:
                ratios.append(max((lg(height(row)) for row in rows)) / lg(height(point)))
            cases += 1
    return dict(name=name, mechanism='local_bank_forms', windows=cases, min_coefficient_to_bank_height=min(ratios) if ratios else None, relations='rank r, kernel dimension 2; original-source join has bank height')

def bank_nonzero_repair():
    """Deleting constant toll coefficients gives nonzero forms at a sharp height budget."""
    ds, stretches = [5, 6, 7, 8], [[0]]*3
    base = fixture(ds, stretches)
    modulus = 1 << (base['K']+1)
    records = []
    for t in [100, 1000, 10000]:
        multiplier = (base['banks'][0]*pow(pow(3, t, modulus), -1, modulus)) % modulus
        ch = fixture(ds, stretches, 3**t*multiplier)
        require(all(v3(m) == 0 for m in ch['banks'][1:]),
                'one ternary-heavy source, later banks ternary units')
        H = lg(max(ch['banks']))
        coefficient_sum = sum(lg(max(3**D, 1 << K)) for D, K in zip(ch['Dl'], ch['Kl']))
        # At infinity: all three nonzero reset forms, X_0, and the smallest bank.
        # At 3: all coordinates, with only the source bank contributing.
        proximity = 5*H-lg(min(ch['banks']))+coefficient_sum+lg(3)*v3(ch['banks'][0])
        records.append(dict(t=t, natural_basis_proximity_over_H=proximity/H,
                            subspace_threshold=5))
    return dict(mechanism='nonzero_bank_forms', records=records)

def main():
    fixtures = []
    for label, ds, sts in [('ramp', list(range(5, 13)), [[0]] * 7), ('burst110', list(range(7, 15)), [[0] + [1, 1, 0] * (j % 3) for j in range(7)]), ('burst10', list(range(7, 15)), [[0] + [1, 0] * (j % 3) for j in range(7)])]:
        fixtures.append((label, fixture(ds, sts)))
    fixtures += [('seed7', actual(7, 1, 6)), ('seed27', actual(27, 2, 7)), ('seed2^64-1', actual((1 << 64) - 1, 2, 7)), ('seed45', fixture([1, 1, 1], [[0, 0], [0]], 23)), ('interleaved_M1', fixture([17, 1, 1, 5, 2], [[0]] * 4, 1))]
    for name, ch in fixtures:
        print(json.dumps(partition_checks(name, ch)), flush=True)
    for name, ch in fixtures[:3]:
        print(json.dumps(cloud_check(name, ch, 3)), flush=True)
    for name, ch in fixtures:
        print(json.dumps(source_copy_check(name, ch)), flush=True)
    for name, ch in fixtures:
        print(json.dumps(signed_change_check(name, ch)), flush=True)
    for name, ch in fixtures[:3]:
        print(json.dumps(three_source_copy_check(name, ch)), flush=True)
    for name, ch in fixtures:
        print(json.dumps(bank_forms_check(name, ch)), flush=True)
    print(json.dumps(bank_nonzero_repair()), flush=True)
    print(json.dumps(polynomial_root_check()), flush=True)
if __name__ == '__main__':
    main()
