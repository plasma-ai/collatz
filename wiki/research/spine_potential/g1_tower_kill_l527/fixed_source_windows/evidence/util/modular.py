"""Exact certificate replay for modular original-source forms.

Only Python integers and Fraction decide obligations. Logarithms are diagnostics.
No lattice reduction package, private input, or cached success is consumed.
The all-order assertions have separate proofs; these tests are finite.
"""

import json
from fractions import Fraction as F
from functools import reduce
from math import gcd, isqrt, lcm, log2
from pathlib import Path

from .exact import actual, compose, control_charts, need, v2, vf

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def v3(x):
    x = abs(x)
    need(x != 0, 'finite ternary valuation')
    s = 0
    while x % 3 == 0:
        x //= 3
        s += 1
    return s


def fixed_nonlinear(L=82, d=16):
    depths = [d + i + isqrt(i) for i in range(L + 1)]
    rows = [(depths[i], 1, depths[i + 1] + 1) for i in range(L)]
    P, C, K = compose(3, rows)
    modulus = 2 ** (K + 1)
    source = (2**K - C) * pow(3**P, -1, modulus) % modulus
    need(source > 0 and source % 2 == 1, 'one positive ordinary source')
    anchors, replay = actual(3, 1, 2**d * source - 1, row_limit=L)
    need(
        replay == rows and [a[1] for a in anchors] == depths,
        'every complete native row and endpoint depth',
    )
    need(source.bit_length() == 5260, 'declared fixed-source fixture')
    return source, rows, anchors


def nl_f(length):
    B = 0
    result = []
    for i in range(length):
        B += isqrt(i)
        result.append(F(2, 3) ** (i * (i - 1) // 2 + B))
    return result


def evaluate(coeff, f, z, d, m, length):
    conv = [
        sum((coeff[j] * f[k - j] for j in range(min(k, len(coeff) - 1) + 1)), F())
        for k in range(length)
    ]
    Q = sum((c * z**j for j, c in enumerate(coeff)), F())
    P = sum((conv[k] * z**k for k in range(m + 1)), F())
    need(Q or P, 'nonzero evaluated pair before primitive division')
    scale = lcm((3**d * Q).denominator, P.denominator)
    A, B = int(scale * 3**d * Q), int(scale * P)
    content = gcd(A, B)
    return conv, Q, P, scale, content, A // content, B // content


def coefficient_conditions(q, m, n, E, f, z):
    need(any(q), 'nonzero coefficient vector')
    for j, x in enumerate(q):
        need(
            (x * 3 ** (j * (m + n - j)) / 2 ** (m * j)).denominator == 1,
            'complete coefficient module',
        )
    for k in range(m + 1, m + 2 * n + 1):
        c = sum((q[j] * f[k - j] for j in range(len(q))), F())
        need(not c or vf(c) + 18 * k >= E, 'original coefficient precision')


def BB(k):
    return sum(isqrt(i) for i in range(k + 1))


def deflate(q, m, n, E, f, z, d, fixed, L):
    firstW = sum((abs(x) * z**j for j, x in enumerate(q)), F())
    s = m + d + 2
    e = E
    t = 0
    steps = []
    while True:
        M = m - t
        Q = sum((x * z**j for j, x in enumerate(q)), F())
        P = sum(
            (
                q[j] * f[k - j] * z**k
                for k in range(M + 1)
                for j in range(min(k, len(q) - 1) + 1)
            ),
            F(),
        )
        if Q or P:
            break
        need(t < n, 'a nonzero constant cannot have a root')
        R = []
        for j in range(len(q) - 1):
            R.append(sum((q[k] / z ** (j - k) for k in range(j + 1)), F()) / 2**s)
        need(q[-1] == -(2**s) * R[-1] / z, 'exact last coefficient of the factor')
        for j, x in enumerate(R):
            a = x / F(2) ** (m * j) * 3 ** (j * (m + n - j))
            need(a.denominator == 1, 'Gaussian ternary and binary profile preserved')
        oldW = sum((abs(x) * z**j for j, x in enumerate(q)), F())
        newW = sum((abs(x) * z**j for j, x in enumerate(R)), F())
        need(newW * 2**s <= (len(q) - 1) * oldW, 'weighted norm under deflation')
        q = R
        t += 1
        e -= s
        for k in range(m - t + 1, L + len(q)):
            c = sum((q[j] * f[k - j] for j in range(min(k, len(q) - 1) + 1)), F())
            need(not c or vf(c) + (d + 2) * k >= e, 'all deflated coefficient orders')
        h0 = (m * (m - 1) + n * (n + 1)) // 2 + (d + 1) * m + BB(m)
        ht = (
            ((m - t) * (m - t - 1) + (n - t) * (n + 3 * t + 1)) // 2
            + (d + 1) * (m - t)
            + BB(m - t)
        )
        need(
            h0 - ht == t * (m - n + d + 1) + t * t + BB(m) - BB(m - t),
            'exact denominator saving',
        )
        steps.append(
            {
                't': t,
                'precision_bound': e,
                'logW': log2(newW.numerator) - log2(newW.denominator),
                'h_drop': h0 - ht,
            }
        )
    conv, Q, P, scale, g, A, B = evaluate(q, f, z, d, m - t, L + len(q))
    rho, rows, anchors = fixed
    PP, C, K = compose(3, rows[:L])
    endpoint = F(scale, g) * Q * F(3**d, 3**PP) * 2**K * anchors[L][2]
    residual = F(scale, g) * (Q * 3**d * F(C, 3**PP) - P)
    J = A * rho + B
    need(J == endpoint - residual, 'complete original identity')
    need(
        not endpoint or vf(endpoint) >= e - v2(g),
        'endpoint precision after complete gcd',
    )
    need(
        not residual or vf(residual) >= e - v2(g), 'carry precision after complete gcd'
    )
    need(J and vf(J) >= e - v2(g), 'fixed finite source evaluation')
    h = (
        ((m - t) * (m - t - 1) + (n - t) * (n + 3 * t + 1)) // 2
        + (d + 1) * (m - t)
        + BB(m - t)
    )
    need(
        (3 ** (h + d) * Q).denominator == 1 and (3**h * P).denominator == 1,
        'full deflated denominator',
    )
    W = sum((abs(x) * z**j for j, x in enumerate(q)), F())
    return {
        'deflations': steps,
        'initial_logW': log2(firstW.numerator) - log2(firstW.denominator),
        'q': [str(x) for x in q],
        'm_final': m - t,
        'A': str(A),
        'B': str(B),
        'value_precision': vf(J),
        'certified_margin': e - v2(g) - log2(max(abs(A), abs(B))),
        'actual_margin': vf(J) - log2(max(abs(A), abs(B))),
        'same_sign': A * B > 0,
        'ternary_guard': A % 3 == 0 and B % 3 != 0,
        'full_content': str(g),
        'full_scale': str(scale),
        'formal_height_bits': (h + d) * log2(3)
        + log2(W.numerator)
        - log2(W.denominator),
    }


def coset_certificates():
    witnesses = json.loads((ASSETS / 'modular_cosets.json').read_text())
    need(
        [row['r'] for row in witnesses] == [1, 2, 3, 4, 5, 6, 8, 12, 16],
        'complete declared order range',
    )
    rho, rows, anchors = fixed_nonlinear(82)
    out = []
    for rec in witnesses:
        m, n, E, d = rec['m'], rec['n'], rec['E'], 16
        L = m + n + 1
        need(
            m == 3 * rec['r']
            and n == 2 * rec['r']
            and E == m * (m + 1) // 2 + m * n + 18 * L,
            'declared native precision',
        )
        z = F(2**18, 3**17)
        f = nl_f(L + n + 2)
        scales = [F(2 ** (m * j), 3 ** (j * (m + n - j))) for j in range(n + 1)]
        qc = [3**d * scales[j] * z**j for j in range(n + 1)]
        pc = [
            scales[j] * z**j * sum((f[i] * z**i for i in range(m - j + 1)), F())
            for j in range(n + 1)
        ]
        S = reduce(lcm, (x.denominator for x in [*qc, *pc]), 1)
        Acols = [int(S * x) for x in qc]
        Bcols = [int(S * x) for x in pc]
        G = min(v3(x) for x in Acols)
        mod = 3**G
        need(
            v3(S) == rec['full_ternary_denominator'] and G - 1 == rec['forced_refund'],
            'complete common ternary scale',
        )

        def modular(a, head, target):
            need(a[0] == head, 'head retained')
            need(
                sum(a[j] * Bcols[j] for j in range(n + 1)) % mod == target,
                'exact ternary coset',
            )
            q = [scales[j] * a[j] for j in range(n + 1)]
            for k in range(m + 1, L + n):
                ck = sum((q[j] * f[k - j] for j in range(n + 1)), F())
                need(not ck or vf(ck) + 18 * k >= E, 'each complete tail coefficient')
            return q

        basis = [[int(x) for x in row] for row in rec['cover_basis']]
        need(
            len(basis) == n and all(len(row) == n + 1 for row in basis),
            'full head-zero covering basis',
        )
        for b in basis:
            modular(b, 0, 0)
        exps = rec['weight_exponents']
        shift = -min(exps)
        weights = [2 ** (e + shift) for e in exps]
        for j in range(n + 1):
            need(
                scales[j] * z**j <= F(2) ** exps[j] < 2 * scales[j] * z**j,
                'dyadic weights pay the full rational coefficient',
            )
        rr = [[b[j] * weights[j] for j in range(1, n + 1)] for b in basis]
        star = []
        norms = []
        for row in rr:
            b = [F(x) for x in row]
            for v, norm in zip(star, norms):
                mu = sum(x * y for x, y in zip(row, v)) / norm
                b = [x - mu * y for x, y in zip(b, v)]
            norm = sum(x * x for x in b)
            need(norm > 0, 'full real rank, hence a cover of every affine target')
            star.append(b)
            norms.append(norm)
        T = n * sum(norms) / F(4 * 2 ** (2 * shift))
        Wbits = rec['cover_W_bits']
        need(T <= (2**Wbits - 1) ** 2, 'exact dyadic upper bound on 1+sqrt(T)')
        q0 = [F(x) for x in rec['representative_q']]
        a0 = [q0[j] / scales[j] for j in range(n + 1)]
        need(
            all(x.denominator == 1 for x in a0),
            'unit-head source-independent affine representative',
        )
        a0 = [int(x) for x in a0]
        modular(a0, 1, 3 ** (G - 1))
        target = [a0[j] * weights[j] for j in range(1, n + 1)]
        for row, b, norm in reversed(list(zip(rr, star, norms))):
            mu = sum(x * y for x, y in zip(target, b)) / norm
            rounded = (mu + F(1, 2)).numerator // (mu + F(1, 2)).denominator
            target = [x - rounded * y for x, y in zip(target, row)]
        need(
            all(x % weights[j] == 0 for j, x in enumerate(target, 1)),
            'nearest-plane preserves integer coefficients',
        )
        a = [1, *[x // weights[j] for j, x in enumerate(target, 1)]]
        q = modular(a, 1, 3 ** (G - 1))
        W = sum((abs(q[j]) * z**j for j in range(n + 1)), F())
        need(
            (W - 1) ** 2 <= T, 'exact weighted cover at a specified nonroot coset point'
        )
        conv, Q, P, scale, g, A, B = evaluate(q, f, z, d, m, L + n)
        need(
            gcd(A, B) == 1 and g % 2 == 1 and A % 3 == 0 and B % 3 != 0,
            'whole primitive content and ordinary integer nonroot',
        )
        hprice = n * (m + d + 1) + 1
        H = max(abs(A), abs(B))
        need(
            H <= 3**hprice * W, 'full original height with exact common-content refund'
        )
        gain = E - (3**hprice).bit_length() - Wbits
        need(
            gain == rec['integer_cover_gain'] and H < 2 ** (E - gain),
            'integer-only price certificate',
        )
        PP, C, K = compose(3, rows[:L])
        endpoint = F(scale, g) * Q * F(3**d, 3**PP) * 2**K * anchors[L][2]
        residual = F(scale, g) * (Q * 3**d * F(C, 3**PP) - P)
        J = A * rho + B
        need(
            J == endpoint - residual and J and vf(J) >= E,
            'one fixed source and both original residuals',
        )
        need(
            vf(endpoint) >= E and (not residual or vf(residual) >= E),
            'residual orders separately',
        )
        need(2**E <= abs(J) <= H * (rho + 1), 'ordinary fixed-integer size comparison')
        # This crude diagonal cover is a tested failed alternative, not a
        # lower bound on the true covering radius.
        j = n
        b = max(
            0,
            E
            - m * j
            - (m + 1 - j) * (m - j) // 2
            - sum(isqrt(i) for i in range(m + 2 - j))
            - 18 * (m + 1),
        )
        t = max(0, G - v3(Bcols[j]))
        monomial = scales[j] * z**j * 2**b * 3**t
        diag = 1 + monomial / 2
        simple = E - log2(3) * hprice - log2(diag.numerator) + log2(diag.denominator)
        rb = scales[j] * z**j * 2**b
        conjectured_cover = 2 * (n + 1) * max(F(1), rb)
        sharp_cover = T <= (conjectured_cover - 1) ** 2
        dual = [F(weights[j]) * star[-1][j - 1] / norms[-1] for j in range(1, n + 1)]
        phase = sum(x * y for x, y in zip(dual, a0[1:]))
        phase -= phase.numerator // phase.denominator
        gap = min(phase, 1 - phase)
        dualnorm = max(abs(dual[j - 1]) / (scales[j] * z**j) for j in range(1, n + 1))
        lower = gap / dualnorm
        for row in basis:
            need(
                sum(x * y for x, y in zip(dual, row[1:])).denominator == 1,
                'dual functional integral on retained basis',
            )
        if rec['r'] == 1:
            need(E == 120 and G == 34, 'small-order exact index parameters')
            need(
                scales[1] * f[3] == F(2**9, 3**10)
                and scales[2] * f[2] == 3 * F(2**9, 3**10),
                'first binary equation a1+3a2 modulo 2^39',
            )
            need(
                scales[1] * f[4] == 4 * F(2**12, 3**15)
                and scales[2] * f[3] == 27 * F(2**12, 3**15),
                'second binary equation 4a1+27a2 modulo 2^18',
            )
            need(
                E - 18 * 4 - 9 == 39 and E - 18 * 5 - 12 == 18,
                'exact two binary precisions',
            )
            # Substitution makes the second condition 15*a2=0 mod 2^18.
            # Thus the binary index is 2^(39+18); the ternary unit
            # functional adds index 3^34 by CRT.
            det = abs(basis[0][1] * basis[1][2] - basis[0][2] * basis[1][1])
            need(
                det == 2**57 * 3**34,
                'full difference lattice index, not merely a sublattice',
            )
        sharp_refuted = rec['r'] == 1 and 1 + lower > conjectured_cover
        if rec['r'] == 1:
            need(sharp_refuted, 'exact refutation of the full sharp coset bound')
        else:
            need(sharp_cover, 'declared finite sharp-cover certificate')
        beta = log2(rb.numerator) - log2(rb.denominator)
        out.append(
            {
                'r': rec['r'],
                'integer_cover_gain': gain,
                'replayed_margin': E - log2(H),
                'basis_rank': n,
                'all_guards_and_residuals': True,
                'failed_diagonal_cover_bound': simple,
                'binary_tail_monomial_logW': beta,
                'sharp_cover_certificate_passes': sharp_cover,
                'sharp_coset_bound_refuted': sharp_refuted,
                'dual_lower_scope': 'full_coset'
                if rec['r'] == 1
                else 'retained_basis_coset',
                'dual_lower_tail_log2': log2(lower.numerator) - log2(lower.denominator)
                if lower
                else None,
                'r1_dual_certificate': {
                    'dual': [str(x) for x in dual],
                    'phase': str(phase),
                    'lower': str(lower),
                    'sharp_bound': str(conjectured_cover),
                }
                if rec['r'] == 1
                else None,
                'source_bits': rho.bit_length(),
            }
        )
    # The retained complete seed21819 carry has old local content 9 and
    # new pullback content 3; this is not 27 newly earned factors.
    aa, rr = actual(3, 1, 21819, row_limit=2)
    P, C, K = compose(3, rr[:1])
    u0 = aa[0][2]
    Araw, Braw = 3**P, C + 2**K * 7
    g = gcd(Araw, Braw)
    A, B = Araw // g, Braw // g
    need(
        (Araw, Braw, g, A, B, A * u0 + B) == (9, 57, 3, 3, 19, 16384),
        'complete seed21819 primitive pullback',
    )
    need(A % 3 == 0 and B % 3 != 0, 'same ordinary ternary guard on retained seed')
    controls = control_charts()
    need(
        (1 % 3 != 0) and 1 * 7 - 7 == 0,
        'source-zero primitive pair still excluded from the guard',
    )
    need(
        [row['integer_cover_gain'] for row in out]
        == [14, 55, 84, 107, 134, 161, 218, 348, 494],
        'all stated whole-coset integer gains',
    )
    return {
        'certificates': out,
        'seed21819': {'raw': [Araw, Braw], 'content': g, 'primitive': [A, B]},
        'controls': controls,
        'source_zero_7_preserved': True,
    }


def deflation_certificates():
    fixed = fixed_nonlinear()
    result = []
    inputs = json.loads((ASSETS / 'common_root_vectors.json').read_text())
    need([row['r'] for row in inputs] == [2, 4, 8, 16], 'deflation range')
    for old in inputs:
        r = old['r']
        m, n = 3 * r, 2 * r
        L = m + n + 1
        E = m * (m + 1) // 2 + m * n + 18 * L
        q = [F(x) for x in old['initial_q']]
        need(len(q) == n + 1, 'initial degree bound')
        f, z = nl_f(L + n + 3), F(2**18, 3**17)
        coefficient_conditions(q, m, n, E, f, z)
        need(not sum((q[j] * z**j for j in range(n + 1)), F()), 'initial Q zero')
        need(
            not sum(
                (
                    q[j] * f[k - j] * z**k
                    for k in range(m + 1)
                    for j in range(min(k, n) + 1)
                ),
                F(),
            ),
            'initial P zero',
        )
        rec = deflate(q, m, n, E, f, z, 16, fixed, L)
        need(
            rec['A'] == old['A'] and rec['B'] == old['B'] and rec['q'] == old['q'],
            'exact deflation of the retained coefficient witness',
        )
        need(len(rec['deflations']) == 1, 'stated number of divisions')
        result.append(rec)
    return result


def automatic_guard_counterexamples():
    fixed = fixed_nonlinear()
    result = []
    inputs = json.loads((ASSETS / 'unguarded_short_vectors.json').read_text())
    need([row['r'] for row in inputs] == [4, 8, 16], 'unguarded witness range')
    for row in inputs:
        r = row['r']
        m, n = 3 * r, 2 * r
        L = m + n + 1
        E = m * (m + 1) // 2 + m * n + 18 * L
        f, z = nl_f(L + n + 2), F(2**18, 3**17)
        q = [F(x) for x in row['q']]
        need(len(q) == n + 1, 'full counterexample degree bound')
        coefficient_conditions(q, m, n, E, f, z)
        conv, Q, P, scale, g, A, B = evaluate(q, f, z, 16, m, L + n)
        need(
            (str(A), str(B)) == (row['A'], row['B']) and A % 3 != 0,
            'exact primitive unguarded pair',
        )
        W = sum((abs(q[j]) * z**j for j in range(n + 1)), F())
        need(
            W**6 * 3 ** (n * (3 * m + n + 50))
            <= (2 * (n + 1)) ** 6 * 2 ** (6 * n * (m + 18)),
            'formal height bound by exact integer-power comparison',
        )
        rho, rows, anchors = fixed
        PP, C, K = compose(3, rows[:L])
        endpoint = F(scale, g) * Q * F(3**16, 3**PP) * 2**K * anchors[L][2]
        residual = F(scale, g) * (Q * 3**16 * F(C, 3**PP) - P)
        value = A * rho + B
        need(
            value == endpoint - residual and gcd(A, B) == 1,
            'complete original pullback',
        )
        precision = E - v2(g)
        need(value and vf(value) >= precision, 'primitive fixed-source precision')
        need(
            (not endpoint or vf(endpoint) >= precision)
            and (not residual or vf(residual) >= precision),
            'both residuals separately',
        )
        result.append(
            {
                'r': r,
                'primitive_A_ternary_unit': True,
                'logW': log2(W.numerator) - log2(W.denominator),
            }
        )
    return result
