"""Exact finite checks of integral_cycle_bound.md.

Run from the repository root with:
    uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/integral_cycle.py
The owning main.py calls the same check_integral_cycles in full and quick
modes. No assets, randomness or output files. Runtime: a few seconds;
Python integers/Fractions and tools.Checker only. Failure exits nonzero,
including under python -O. Finite checks do not prove the infinite theorem.

Domain: seven base circuits, r=1..6 and eight deterministic offsets give
336 patterns, with positive total repeated runs. The 208 positive whole
conductors (176 positive base, 32 negative base) give 707 cyclic readings.
The code reconstructs carries and fixed points by separate formulas,
checks normalization and the R/Q recurrences, and constructs actual finite
integer segments for every positive-conductor pattern. The segments check
the entrance depths but are not cycles. It also tests 2048 odd entrances,
three realized negative-conductor runs, mixed exponents and cap constants
for r=1..17, the symbolic all-r cap induction constants, and the six-defect
magnitude-relaxation witnesses k=200,400. Controls reject the wrong affine
constant, an extra dyadic depth, the numerical r=18 extension, and dropping
nonempty-run or distinct-circuit hypotheses. The two relaxation witnesses
have no claimed divisibility. The cited source computation is not checked.
"""

from fractions import Fraction as F
from tools import Checker, evidence_parser


def depth(n):
    if n <= 0:
        raise ValueError('positive input required')
    return (n & -n).bit_length() - 1


def circuit(c):
    k, h = c
    return [1] * (k - 1) + [h + 1]


def literal(es):
    rho = A = 0
    for e in es:
        rho = 3 * rho + 2**A
        A += e
    return rho, 2**A - 3 ** len(es)


def suffix_sums(us):
    out = []
    for i in range(len(us)):
        f = prod = F(1)
        for j in range(1, len(us)):
            prod *= us[(i - j) % len(us)]
            f += prod
        out.append(f)
    return out


def cyclic_data(base, defects, runs):
    k, h = base
    N, T = 2 ** (k + h), 3**k
    p, c = F(T, N), 1 - F(1, 2**h)
    r = len(defects)
    pis = [F(3**a, 2 ** (a + b)) for a, b in defects]
    cis = [1 - F(1, 2**b) for a, b in defects]
    qs = [pis[i] * p ** runs[i] for i in range(r)]
    ds = [
        cis[i] * p ** runs[i] + c * sum((p**j for j in range(runs[i])), F(0))
        for i in range(r)
    ]
    prod, add = F(1), F(0)
    for q, d in zip(qs, ds):
        prod, add = q * prod, q * add + d
    if prod >= 1:
        return None
    B = 1 / (1 - prod)
    ys = [add * B]
    for i in range(r - 1):
        ys.append(qs[i] * ys[-1] + ds[i])
    return N, T, p, qs, ds, B, ys, pis


def realized_segment(word, defects, runs, base):
    """Choose an actual integer in the itinerary cylinder, then check each step.

    The endpoint is odd by the defining residue modulo 2^(A+1). Its value
    is generally different from the initial value: this constructs a finite
    orbit segment, never an alleged cycle.
    """
    rho, _ = literal(word)
    total_a = sum(word)
    modulus = 2 ** (total_a + 1)
    start = ((2**total_a - rho) * pow(3 ** len(word), -1, modulus)) % modulus
    value = start
    for defect, run in zip(defects, runs, strict=True):
        for block in [defect] + [base] * run:
            k, h = block
            if value <= 0 or value % 2 != 1 or depth(value + 1) != k:
                return False
            old_y = value + 1
            for exponent in circuit(block):
                numerator = 3 * value + 1
                if depth(numerator) != exponent:
                    return False
                value = numerator // 2**exponent
            if value + 1 != F(3**k, 2 ** (k + h)) * old_y + 1 - F(1, 2**h):
                return False
    return 2**total_a * value == 3 ** len(word) * start + rho and value % 2 == 1


def check_integral_cycles(c):
    bases = [(1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (3, 3), (4, 1)]
    counts = {'positive': 0, 'negative': 0, 'readings': 0}
    for base in bases:
        choices = [a for a in bases if a != base]
        for r in range(1, 7):
            for shift in range(8):
                defects = [choices[(2 * i + shift) % len(choices)] for i in range(r)]
                runs = [(i + shift) % 4 for i in range(r)]
                if sum(runs) == 0:
                    runs[0] = 1
                data = cyclic_data(base, defects, runs)
                if data is None:
                    continue
                N, T, p, qs, ds, B, ys, pis = data
                countkey = 'positive' if N > T else 'negative'
                counts[countkey] += 1
                blocks = [
                    circuit(defects[i]) + circuit(base) * runs[i] for i in range(r)
                ]
                literal_ok = True
                for i in range(r):
                    es = sum(blocks[i:] + blocks[:i], [])
                    rho, delta = literal(es)
                    literal_ok &= ys[i] == 1 + F(rho, delta)
                c.check('literal cyclic fixed points', literal_ok)
                c.check('no integral hit in the sampled family', rho % delta != 0)
                word = sum(blocks, [])
                c.check(
                    'realized finite integer segment',
                    realized_segment(word, defects, runs, base),
                )
                c.check('cyclic normalization', min(suffix_sums(qs)) <= r)
                if N > T:
                    a0 = F(N - 2 ** base[0], N - T)
                    c.check('positive affine bound', all(0 < d < a0 for d in ds))
                    c.check('positive small entrance', min(ys) < r * B * a0)
                else:
                    ell = [runs[(i - 1) % r] for i in range(r)]
                    us = [pis[i] * p ** ell[i] for i in range(r)]
                    fs = suffix_sums(us)
                    rs = [B * T * f for f in fs]
                    tau = F(T, T - N)
                    Q = [v / (T - N) for v in rs]
                    c.check('negative normalization', min(fs) <= r)
                    c.check(
                        'exact R recursion',
                        all(rs[(i + 1) % r] == T + us[i] * rs[i] for i in range(r)),
                    )
                    c.check(
                        'exact Q recursion',
                        all(Q[(i + 1) % r] == tau + us[i] * Q[i] for i in range(r)),
                    )
                    c.check(
                        'negative entrance upper bound',
                        all(ys[i] < Q[i] * p ** ell[i] for i in range(r)),
                    )
                    c.check(
                        'R constant mutation rejected',
                        all(rs[(i + 1) % r] != B * T + us[i] * rs[i] for i in range(r)),
                    )
                counts['readings'] += r

    local_ok = True
    for x in range(1, 4096, 2):
        k = depth(x + 1)
        z = x
        es = []
        for _ in range(k):
            v = 3 * z + 1
            e = depth(v)
            es.append(e)
            z = v // 2**e
        h = es[-1] - 1
        local_ok &= es[:-1] == [1] * (k - 1) and h >= 1
        local_ok &= F(3**k, 2 ** (k + h)) * (x + 1) + 1 - F(1, 2**h) == z + 1
        local_ok &= 2**k <= x + 1
    c.check('2048 integer circuit entrances', local_ok)
    c.check('false extra depth rejected', not 2 ** (depth(4) + 1) <= 4)
    for k, h, ell in [(2, 1, 1), (3, 1, 2), (4, 1, 3)]:
        es = circuit((k, h)) * ell
        rho, _ = literal(es)
        A = sum(es)
        K = len(es)
        mod = 2 ** (A + 1)
        x = ((2**A - rho) * pow(3**K, -1, mod)) % mod
        y = x + 1
        p = F(3**k, 2 ** (k + h))
        z = x
        ok = True
        for e in es:
            v = 3 * z + 1
            ok &= depth(v) == e
            z = v // 2**e
        c.check(
            'realized negative repeated run', ok and z + 1 > p**ell * 2**k and y >= 2**k
        )

    x = F(8, 5)
    gamma = x * x
    M = 2**36
    L = 514
    for r in range(1, 18):
        h = sum(x**j for j in range(r))
        g = sum(gamma**j for j in range(r))
        d = (r - 1).bit_length()
        U = 2 * L + d
        plus = (2 * r * x**r + h - r) * U + r * L
        minus = F(13, 5) * (g * (L + d) + x**r * h * U)
        slope = F(13, 5) * (g + 2 * x**r * h)
        c.check('finite r cap', plus < M and minus < M and 28 * slope < M)
        for q in range(r):
            mix = sum(x**j for j in range(q + 1)) + sum(
                x**q * gamma ** (j - q) for j in range(q + 1, r)
            )
            c.check(
                'mixed run exponent bound', mix <= g and x ** (q + 1) * mix <= x**r * h
            )
    r = 18
    h = sum(x**j for j in range(r))
    g = sum(gamma**j for j in range(r))
    c.check(
        'r=18 is outside this numerical certificate',
        F(13, 5) * (g * (L + 5) + x**r * h * (2 * L + 5)) > M,
    )
    c.check(
        'coarse negative r=17 constants',
        F(13, 5)
        * (sum(gamma**j for j in range(17)) + 2 * x**17 * sum(x**j for j in range(17)))
        < 89990448,
    )
    c.check('coarse negative endpoint', 89990448 * 514 + 261272901 < M < 72 * 10**9)
    c.check('monotonic derivative certificate', 28 * 89990448 < M)
    c.check(
        'universal negative coefficient',
        F(13, 5) * (F(15, 14) / F(39, 25) + F(29, 14) / F(3, 5)) == F(226, 21) < 11,
    )
    c.check(
        'universal positive coefficient', F(11, 3) * F(29, 14) + 1 == F(361, 42) < 11
    )
    c.check('universal r=17 coefficient', 11 * gamma**17 < 95823515)
    c.check(
        'universal endpoint and monotonicity',
        95823515 * 514 == 49253286710 < M and 28 * 95823515 == 2683058420 < M,
    )

    for k in [200, 400]:
        ell = [0, 1, 3, 9, 23, 50]
        ks = [3 * k // 2, 3 * k, 13 * k // 2, 15 * k, 75 * k // 2, 2 * k]
        K = 86 * k + sum(ks)
        A = (3**K).bit_length()
        hs = [1] * 5 + [A - K - 91]
        defects = list(zip(ks, hs))
        runs = ell[1:] + ell[:1]
        data = cyclic_data((k, 1), defects, runs)
        if data is None:
            c.check('ray positive conductor', False)
            continue
        N, T, p, qs, ds, B, ys, pis = data
        fs = suffix_sums([pis[i] * p ** ell[i] for i in range(6)])
        rs = [B * T * f for f in fs]
        c.check(
            f'ray k={k} keeps valuation-strengthened magnitude bounds',
            all(
                2**k * N ** ell[i] < rs[i] and 2 ** ks[i] < rs[i] * p ** ell[i]
                for i in range(6)
            ),
        )
        c.check(f'ray k={k} fails actual integral entrance bound', ys[0] < 2 ** ks[0])

    c.check(
        'integral-bound sample coverage',
        counts == {'positive': 176, 'negative': 32, 'readings': 707},
    )
    c.check('explicit all-r cap endpoint', 11 * gamma * (10 + 14 * 13) < 2**13)
    c.check('explicit all-r cap induction ratio', gamma * F(220, 192) < 4)
    c.check('explicit all-r cap derivative margin', 28 < 192)
    alpha_low = F(79, 50)
    beta_low = alpha_low - 1
    ray_prefix = [F(0), F(3, 2), F(11, 2), F(15), F(39), F(199, 2)]
    ray_ell = [0, 1, 3, 9, 23, 50]
    ray_k = [F(3, 2), F(3), F(13, 2), F(15), F(75, 2), F(2)]
    c.check(
        'strict limiting margins of the relaxation ray',
        all(
            alpha_low + beta_low * ray_prefix[i] > ray_ell[i] + 1
            and alpha_low + beta_low * (ray_prefix[i] + ray_ell[i]) > ray_k[i]
            for i in range(6)
        ),
    )
    c.check(
        'ray omitted defect height is eventually positive', beta_low * F(303, 2) > 0
    )
    rho, delta = literal(circuit((1, 1)))
    c.check(
        'omitting the positive-run hypothesis admits a trivial hit', rho == delta == 1
    )
    rho, delta = literal(circuit((1, 1)) * 2)
    c.check('allowing every defect to equal C admits a trivial hit', rho == delta == 7)
    print('INTEGRAL-BOUND SAMPLE:', counts)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    c = Checker()
    check_integral_cycles(c)
    return c.finish()


if __name__ == '__main__':
    raise SystemExit(main())
