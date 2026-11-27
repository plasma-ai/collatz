"""Exact source staircases, paid radial divisions and first/second Taylor pairs."""

from __future__ import annotations

import json
import math
from pathlib import Path

from flint import fmpq, fmpq_poly

from util import scalar_common as Q, scalar_deformation as S
from util.asymmetric_windows import expected

ASSETS = Path(__file__).resolve().parent.parent / 'assets/taylor_quotient'


def need(ok, why):
    if not ok:
        raise ValueError(why)


def logceil(x):
    n, d = int(x.p), int(x.q)
    need(n > 0, 'positive norm')
    b = n.bit_length() - d.bit_length()
    if b >= 0:
        return b + int(n > d * (1 << b))
    return b + int(n * (1 << (-b)) > d)


def order(p, at_one=False):
    z = p(fmpq_poly([1, 1])) if at_one else p
    return next((i for i, c in enumerate(z) if c), None)


def radial(p, a, d):
    need(p, 'nonzero polynomial')
    need(all(c.q == 1 for c in p), 'integer radial polynomial')
    k = order(p)
    for n, c in enumerate(p):
        if c:
            need(
                S.v2(c) >= max(0, (13 * (n - d)) // 10),
                'complete dyadic coefficient staircase',
            )
    b = max(0, (13 * (k - d)) // 10)
    stripped = p.right_shift(k) / 2**b
    need(stripped[0] and all(c.q == 1 for c in stripped), 'paid common dyadic divisor')
    norm = sum(
        (abs(c) * fmpq(2) ** (-(13 * i // 10)) for i, c in enumerate(stripped)), fmpq(0)
    )
    bound = logceil(norm)
    # Root v=1/a corresponds to u=1, and the primitive factor is av-1.
    jet_order = order(p(fmpq_poly([fmpq(1, a), 1])), False)
    need(
        a ** (10 * jet_order) <= (1 << (13 * jet_order + 10 * max(bound, 0))),
        'exact rational-power consequence of the radial Mahler bound',
    )
    return dict(
        degree=p.degree(),
        initial_order=k,
        removed_v2=b,
        root_order=jet_order,
        radial_norm_upper_bits=bound,
        radial_norm_p_hex=hex(int(norm.p)),
        radial_norm_q_hex=hex(int(norm.q)),
    )


def run(checker):
    h, a = 6, 3
    m, D = 18 * h // 5, h // 6
    B = 11 * (m + D + 1) + 10
    den = 2**10 * a**B
    Emax = max(expected(h, m, z)[5] for z in range(-D, D + 2))
    normal = 2 * a**Emax
    cs, outs = S.columns(h, a)
    base = ASSETS.parent / 'scalar_fibers'
    zero = json.loads((base / 'zero_counterexample.json').read_text())
    selected = json.loads((base / 'selected_witnesses.json').read_text())
    cases = [('zero_counterexample', zero['d'], zero['polynomial_hex'])]
    for group in selected:
        if group.get('h') == h and group.get('a') == a:
            cases += [
                (group['name'] + '_' + str(i), group['d'], row)
                for i, row in enumerate(group['rows'][:1])
            ]
            if len(cases) >= 3:
                break
    records = []
    for name, d, row in cases:
        ints = [int(x, 16) for x in row]
        U = [fmpq_poly(ints[j * (d + 1) : (j + 1) * (d + 1)]) for j in range(len(cs))]
        need(
            all(
                not sum((u * c[k] for u, c in zip(U, cs)), fmpq_poly([]))
                for k in range(5)
            ),
            'all formal descent equations',
        )
        F = sum((u * o[0] for u, o in zip(U, outs)), fmpq_poly([]))
        G = sum((u * o[1] for u, o in zip(U, outs)), fmpq_poly([]))
        BF = F(fmpq_poly([0, a])) * den
        BG = G(fmpq_poly([0, a])) * den
        W = BF * BG.derivative() - BF.derivative() * BG
        certF = radial(BF, a, d)
        certG = radial(BG, a, d)
        certW = radial(W, a, 2 * d + 2) if W else None
        FF, GG = F * normal, G * normal
        need(
            all(c.q == 1 for p in (FF, GG) for c in p),
            'complete original source normalizer',
        )
        AJ = FF(fmpq_poly([1, 1]))
        CJ = GG(fmpq_poly([1, 1]))
        j = order(FF, True)
        need(
            j is not None and all(not CJ[k] for k in range(j)),
            'first common zero order in this witness',
        )
        p0 = (int(AJ[j]), int(CJ[j]))
        j1 = next(
            (
                k
                for k in range(j + 1, max(AJ.degree(), CJ.degree()) + 1)
                if p0[0] * CJ[k] - p0[1] * AJ[k]
            ),
            None,
        )
        pairs = []
        for k in [j] + ([j1] if j1 is not None else []):
            pair = (int(AJ[k]), int(CJ[k]))
            content = math.gcd(*pair)
            primitive = [x // content for x in pair]
            ht = (abs(primitive[0]) + abs(primitive[1])).bit_length()
            precision = max(4096, ht + 512)
            rho = Q.bank(a, 1, 10, precision)
            val = (pair[0] * rho - pair[1]) % (1 << precision)
            need(val, 'nonzero finite bank value')
            raw = Q.vp_int(val, 2)
            pairs.append(
                dict(
                    j=k,
                    pair_hex=[hex(x) for x in pair],
                    content_hex=hex(content),
                    raw_value=raw,
                    primitive_value=raw - Q.vp_int(content, 2),
                    primitive_height=ht,
                    margin=raw - Q.vp_int(content, 2) - ht,
                )
            )
        rec = dict(
            name=name,
            h=h,
            a=a,
            d=d,
            coefficient_l1_bits=sum(abs(x) for x in ints).bit_length(),
            denominator_exponent=B,
            normalizer_exponent=Emax,
            A=certF,
            C=certG,
            W=certW,
            jets=pairs,
        )
        records.append(rec)
        checker.check(name + ': complete first and second Taylor prices', True)

    pair0, pair1 = [
        tuple(int(x, 16) for x in r['jets'][0]['pair_hex']) for r in records[:2]
    ]
    need(
        pair0[0] * pair1[1] - pair0[1] * pair1[0] != 0,
        'two separate formal inputs have independent first pairs in this finite test',
    )

    # The same termwise denominator and dyadic staircase are checked on actual
    # source polynomials, before choosing any kernel vector, at both controls.
    source_checks = []
    for h, a in ((6, 3), (6, 5), (12, 3)):
        m, D = 18 * h // 5, h // 6
        B = 11 * (m + D + 1) + 10
        for delta in (-D, D + 1):
            E = expected(h, m, delta)[5]
            for field in S.source(h, a, delta):
                for p in field:
                    for k, c in enumerate(p):
                        if not c:
                            continue
                        need((c * a**E).q == 1, 'termwise safe a denominator')
                        b = c * (2**10) * a ** (B + k)
                        need(
                            b.q == 1 and S.v2(b) >= 13 * k // 10,
                            'unshifted source coefficient staircase',
                        )
            source_checks.append(dict(h=h, a=a, delta=delta, safe_exponent=E))
            S.source.cache_clear()
        checker.check(
            f'h={h}, a={a}: both endpoint source staircases and denominators', True
        )
    need(
        records == json.loads((ASSETS / 'jets.json').read_text()),
        'all retained Taylor pairs and exact radial data',
    )
    S.columns.cache_clear()
    S.source.cache_clear()
