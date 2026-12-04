"""Exact phase-language, sparse-return, and finite original-source checks.

Finite fixtures assert no infinite ordinary native history.
"""

from fractions import Fraction as F
from itertools import product
from math import gcd

from .checks import require as checked_require

FAMILIES = [(9, 8, 5, 7), (243, 128, 251, 287), (2187, 2048, 2363, 2491), (5, 4, 1, 2)]
checks = 0


def require(test, message):
    global checks
    checks += 1
    checked_require(test, message)


def admissible(P, Q, s, t, H):
    """All words whose initial and final phases stay in half-open [s,s+t)."""
    states = [(s, s + t, '')]
    counts = []
    for n in range(1, H + 1):
        nxt = []
        for lo, hi, word in states:
            for e in (0, 1):
                a = max(lo, (Q * s + (P - Q) * e) / P)
                b = min(hi, (Q * (s + t) + (P - Q) * e) / P)
                if a < b:
                    nxt.append(
                        (
                            (P * a - (P - Q) * e) / Q,
                            (P * b - (P - Q) * e) / Q,
                            word + str(e),
                        )
                    )
        states = nxt
        words = [w for _, _, w in states]
        require(len(words) <= n + 1, 'linear language at every tested depth')
        if words:
            require(
                max(w.count('1') for w in words) - min(w.count('1') for w in words)
                <= 1,
                'balanced counts',
            )
        counts.append(len(words))
    return counts


def det(a, b, c):
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def primitive(v):
    g = gcd(gcd(abs(v[0]), abs(v[1])), abs(v[2]))
    return tuple(x // g for x in v), g


def ceil_log_power(base, num):
    p, n = 1, 0
    while p < num:
        p *= base
        n += 1
    return n


def native_fixture(P, Q, c0, c1, gaps):
    tape = [e for k in gaps for e in [1] + [0] * (k - 1)] + [1, 0]
    H, C = len(tape), [0]
    for n, e in enumerate(tape):
        C.append(P * C[-1] + Q**n * (c0 + (c1 - c0) * e))
    m = (-C[-1] * pow(P**H, -1, Q**H)) % Q**H
    if m == 0:
        m += Q**H
    xs = [m]
    for e in tape:
        num = P * xs[-1] + c0 + (c1 - c0) * e
        require(num % Q == 0, 'one unchanged original source')
        xs.append(num // Q)
    # Formal continuation after H: all zeros, explicitly not an actual tail.
    rs = [F(0)] * (H + 1)
    rs[-1] = F(c0, P - Q)
    for n in range(H - 1, -1, -1):
        rs[n] = (Q * rs[n + 1] + c0 + (c1 - c0) * tape[n]) / P
    theta = m + rs[0]
    ts, normals = [], []
    for n, e in enumerate(tape):
        require(xs[n] + rs[n] == theta * F(P, Q) ** n, 'terminal phase retained')
        a = P**n * (P - Q)
        b = (P - Q) * C[n] + Q**n * (c0 + (c1 - c0) * e)
        normal, content = primitive((b, -(P**n) * (c0 + (c1 - c0) * e), a))
        require(
            normal[0] + normal[2] * m == Q ** (n + 1) * (xs[n + 1] - xs[n]) // content,
            'full primitive original-source value',
        )
        normals.append(normal)
        ts.append(F(b, a))
    positions = [n for n, e in enumerate(tape) if e]
    signed_banks = []
    for j in positions[1:]:
        require(
            ts[j + 1] - ts[j - 1] == F(c1 - c0, P - Q) * F(Q, P) ** j * (1 - F(Q, P)),
            'paired low-high-low pole increment',
        )
        require(normals[j + 1] != normals[j - 1], 'return changes plane')
    if (P, Q, c0, c1) == (9, 8, 5, 7):
        z = [(x + 5) // 2 for x in xs]
        require(
            all(2 * v == x + 5 for v, x in zip(z, xs)), 'integer shifted coordinate'
        )
        for i in range(len(gaps) - 1):
            k, l = gaps[i : i + 2]
            p, pp = positions[i : i + 2]
            require(z[p + 1] % 8 ** (k - 1) == 0, 'full zero run')
            h, hp = z[p + 1] // 8 ** (k - 1), z[pp + 1] // 8 ** (l - 1)
            require(h % 8 == hp % 8 == 7, 'next one residues')
            require(8**l * hp == 9**k * h + 1, 'exact gap return')
            # Local event row after a high carry, then two complete gaps.
            y0 = (1, 1, 0)
            y1 = (9**k, 8**k, -(8 ** (k - 1)))
            y2 = (9 ** (k + l), 8 ** (k + l), -(9**l) * 8 ** (k - 1) - 8 ** (k + l - 1))
            require(
                det(y0, y1, y2) == 8 ** (k - 1) * (9**k * 8**l - 8**k * 9**l),
                'whole return-row determinant',
            )
            signed_banks.append(
                dict(
                    k=k,
                    next_k=l,
                    sign=(hp > h) - (hp < h),
                    h_bits=h.bit_length(),
                    next_bits=hp.bit_length(),
                )
            )
    # Check every interval in a finite exact subcritical window, when one occurs.
    # The proof's one-residue bound is checked without logarithm rounding.
    alpha = F(c1 - c0, P)
    confinement_checks = 0
    for start in range(min(H, 120)):
        lo = hi = rs[start]
        for end in range(start + 1, min(H, start + 60) + 1):
            lo, hi = min(lo, rs[end - 1]), max(hi, rs[end - 1])
            if hi - lo >= alpha:
                break
            N = end - start
            L = ceil_log_power(Q, theta * F(P, Q) ** end)
            require(N <= 2 * L + 1, 'finite PC bound using exact powers')
            if L < N:
                factors = {}
                for j in range(start, end - L):
                    w = tuple(tape[j : j + L])
                    residue = xs[j] % Q**L
                    if w in factors:
                        require(factors[w][0] == residue, 'factor gives one residue')
                        require(factors[w][1] == xs[j], 'one value below Q^L')
                    factors[w] = residue, xs[j]
                require(len(factors) <= L + 1, 'actual window complexity')
            confinement_checks += 1
    return dict(
        P=P,
        Q=Q,
        source=str(m),
        source_bits=m.bit_length(),
        H=H,
        gaps=gaps,
        terminal_phase=str(rs[-1]),
        phase_role='formal all-zero continuation; finite realized history only',
        confinement_checks=confinement_checks,
        banks=signed_banks,
    )


def finite_source_band(B, t):
    """Exhaust all 1<=m<=B via exact cylinders, rather than a B-term census.

    Covers finite native histories with SOME compatible phase in [0,t).
    The actual infinite native centre is not assumed to exist.
    """
    P, Q, d = 9, 8, 1
    states = [(0, F(0), t, '')]
    depth, seen, counts = 0, 1, []
    last = states
    while states:
        nxt = []
        mod = Q ** (depth + 1)
        pinv = pow(P ** (depth + 1), -1, mod)
        for C, lo, hi, word in states:
            for e in (0, 1):
                a, b = max(lo, F(Q, P) * 0 + F(d * e, P)), min(hi, (Q * t + d * e) / P)
                if a >= b:
                    continue
                Cn = P * C + Q**depth * (5 + 2 * e)
                r = -Cn * pinv % mod
                first = r if r > 0 else mod
                if first > B:
                    continue
                nxt.append(
                    (Cn, (P * a - d * e) / Q, (P * b - d * e) / Q, word + str(e))
                )
        if nxt:
            last = nxt
        states = nxt
        depth += 1
        seen += len(states)
        counts.append(len(states))
        require(depth < 200, 'finite source fixture ends within declared cap')
    H = depth - 1
    return dict(
        source_upper=B,
        phase_upper=str(t),
        max_native_blocks=H,
        max_phase_positions=H + 1,
        visited_cylinders=seen,
        depth_counts=counts,
        extremal_words=[w for _, _, _, w in last],
    )


def brute_source_band(B, t):
    best = 0
    for m in range(1, B + 1):
        x, lo, hi, H = m, F(0), t, 0
        while True:
            es = [e for e in (0, 1) if (9 * x + 5 + 2 * e) % 8 == 0]
            if not es:
                break
            require(len(es) == 1, 'arithmetic carry uniquely determined')
            e = es[0]
            a, b = max(lo, F(e, 9)), min(hi, (8 * t + e) / 9)
            if a >= b:
                break
            lo, hi = (9 * a - e) / 8, (9 * b - e) / 8
            x = (9 * x + 5 + 2 * e) // 8
            H += 1
        best = max(best, H)
    return best


def run():
    global checks
    checks = 0
    result = {'balance': [], 'positive_entropy': [], 'native': [], 'fixed_sources': []}
    for P, Q, c0, c1 in FAMILIES:
        alpha = F(P - Q, P)
        for ratio in (F(1, 2), F(9, 10), F(99, 100)):
            t = ratio * alpha
            for i in range(9):
                s = F(i, 8) * (1 - t)
                counts = admissible(P, Q, s, t, 32)
                result['balance'].append(
                    dict(
                        P=P, Q=Q, ratio=str(ratio), placement=i, final_count=counts[-1]
                    )
                )
        # Rigorous sparse-subshift inclusion, hence a positive entropy lower bound.
        t = alpha + (F(P - Q, Q) - alpha) / 20
        K = 1
        while alpha / (1 - F(Q, P) ** K) >= t:
            K += 1
        bound = alpha / (1 - F(Q, P) ** K)
        require(bound < t < F(P - Q, Q), 'sparse alphabet fits deterministic band')
        # Every binary sequence of gap choices K or K+1 has its whole phase in band.
        # Check all 64 periodic six-gap choices directly, independently of the bound.
        worst = F(0)
        for choices in product((K, K + 1), repeat=6):
            word = [e for k in choices for e in [1] + [0] * (k - 1)]
            q = F(Q, P)
            phi0 = (
                alpha
                * sum((q**n for n, e in enumerate(word) if e), F(0))
                / (1 - q ** len(word))
            )
            phi = phi0
            for e in word:
                require(
                    0 <= phi <= bound < t, 'periodic sparse formal phase in narrow band'
                )
                worst = max(worst, phi)
                phi = (P * phi - (P - Q) * e) / Q
            require(phi == phi0, 'exact periodic formal phase closure')
        result['positive_entropy'].append(
            dict(
                P=P,
                Q=Q,
                t=str(t),
                K=K,
                bound=str(bound),
                worst=str(worst),
                entropy_lower=f'log(2)/{K + 1}',
            )
        )
        # Include both bank signs using gaps selected by an exact power comparison.
        low = K
        high = low + 1
        while Q**high <= P**low:
            high += 1
        gaps = [low, high, high, low, low + 1, low, high, low]
        result['native'].append(native_fixture(P, Q, c0, c1, gaps))
    # The K=10..40 test uses ONE additional fixed source
    # for its complete mixed-gap tape, not a new lift at every depth.
    gaps = []
    for K in (10, 20, 40):
        high = K + 1
        while 8**high <= 9**K:
            high += 1
        gaps.extend((K, high, high, K))
    result['gap_10_40'] = native_fixture(9, 8, 5, 7, gaps)
    alpha, beta_cut = F(1, 9), F(1, 8)
    result['finite_source_bands'] = [
        finite_source_band(2**30, alpha + eta * (beta_cut - alpha))
        for eta in (F(-1, 10), F(1, 20), F(1, 10), F(1, 2), F(1))
    ]
    for B in (256, 4096):
        for eta in (F(-1, 10), F(1, 20), F(1)):
            t = alpha + eta * (beta_cut - alpha)
            require(
                finite_source_band(B, t)['max_native_blocks']
                == brute_source_band(B, t),
                'compressed cylinder search matches direct finite census',
            )
    # First test for the return-basis repair: retain the full determinant divisor.
    unit_rows = []
    for k in (10, 20, 40, 44):
        for l in (k - 1, k, k + 1):
            D = 8 ** (k - 1) * (9**k * 8**l - 8**k * 9**l)
            div = 8 ** (k + min(k, l) - 1) * 9 ** min(k, l)
            R = D // div
            require(
                D % div == 0 and R in (-1, 0, 1),
                'unit residual for adjacent gap lengths',
            )
            unit_rows.append(
                dict(
                    k=k,
                    next_k=l,
                    residual=R,
                    dyadic_exponent=3 * (k + min(k, l) - 1),
                    ternary_exponent=2 * min(k, l),
                )
            )
    result['unit_return_residuals'] = unit_rows
    # Required fixed sources: independently check all native 9/8 segments.
    for m in (27, 31):
        x = m
        xs, es = [x], []
        for n in range(400):
            e = x % 2
            es.append(e)
            x = (3 * x + 1) // 2 if e else x // 2
            xs.append(x)
        matches = 0
        for n in range(398):
            w = tuple(es[n : n + 3])
            if w in ((1, 1, 0), (1, 0, 1)):
                c = 5 if w == (1, 1, 0) else 7
                require(8 * xs[n + 3] == 9 * xs[n] + c, '27/31 original endpoint')
                matches += 1
        result['fixed_sources'].append(
            dict(
                source=m,
                horizons=[22, 55, 100, 200, 400],
                native_segments=matches,
                endpoints={str(h): xs[h] for h in (22, 55, 100, 200, 400)},
            )
        )
    # Translation control: each source changes with H; no fixed-source asymptotic.
    for H in (22, 55, 100):
        m, x = 2**H - 1, 2**H - 1
        for n in range(H):
            require(x % 2 == 1, 'translated all-odd prefix')
            x = (3 * x + 1) // 2
        require(x == 3**H - 1, 'translated terminal source kept')
    # General kappa equivalence correction has an exact witness.
    require(3**3 > 5**2 and not 3**4 > 5**3, 'Q^3>P^2 is not kappa<1/3')
    # Minus control: repeated fixed points remove the distinct-value premise.
    require((9 * 5 - 5) // 8 == 5, '3x-1 native fixed cycle')
    result['checks'] = checks
    return result
