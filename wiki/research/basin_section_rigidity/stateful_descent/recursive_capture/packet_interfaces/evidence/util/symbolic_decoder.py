"""Symbolic unique decoder for all sufficiently large k, with finite fallback.
No enumeration of non-o patterns; no materialization of 3**k or 2**k.
"""

from coupled_runs import affine, decode, head_query
from fractions import Fraction as F
from functools import cache
from pathlib import Path
import json, time

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
Q = F(2, 3)


def v2(n):
    if n <= 0:
        raise ValueError('positive valuation')
    return (n & -n).bit_length() - 1


def val(word, z):
    a, b, c = affine(word)
    return (3**a * F(z) + c) / 2**b


def mod4(z):
    return z.numerator * pow(z.denominator, -1, 4) % 4


def upper(ratio):
    if ratio <= 0:
        raise ValueError('positive ratio')
    j = 0
    p = F(1)
    while p < ratio:
        j -= 1
        p /= Q
    while p * Q >= ratio:
        j += 1
        p *= Q
    return j


@cache
def eventual(B, alpha0, beta0):
    ab, bb, cB = affine(B)
    A = 2 * F(3) ** alpha0 - F(3) ** ab * F(2) ** (beta0 - bb - 2)
    C = cB * 2 ** (beta0 - bb)
    if not isinstance(C, int) or C <= 0:
        raise ValueError('integer positive C')
    vc = v2(C)
    alpha, beta = (alpha0, beta0)
    prefix = ''
    kmin = 1
    trace = []
    for _ in range(beta0 - alpha0 + 2):
        used = beta0 - beta
        if beta < alpha:
            return dict(
                cutoff=kmin, family=None, reason='negative remaining b-a', trace=trace
            )
        if A < 0:
            ceiling = upper(-A * F(2) ** used / C)
            return dict(
                cutoff=max(kmin, ceiling + 1),
                family=None,
                reason='negative leading coefficient',
                trace=trace,
            )
        if A == 0:
            shift = vc - used
            kmin = max(kmin, 2 - shift)
            ar = alpha - shift
            br = beta - shift
            Dr = C // 2**vc
            suffix = decode(ar, br, Dr)
            if suffix is None:
                return dict(
                    cutoff=kmin, family=None, reason='finite suffix fails', trace=trace
                )
            if prefix.startswith('ou'):
                return dict(
                    cutoff=kmin, family=None, reason='initial ou loop', trace=trace
                )
            row = dict(
                prefix=prefix, shift=shift, suffix=suffix, alpha=alpha0, beta=beta0
            )
            ap, bp, _ = affine(prefix)
            ad, bd, _ = affine(suffix)
            if (ap + ad + shift, bp + bd + shift) != (alpha0, beta0):
                raise ValueError('symbolic counts')
            if val(suffix, 0) != val(B, 0):
                raise ValueError('constant coefficient')
            if F(3**ad, 2**bd) * F(3, 2) ** shift * val(prefix, -2) != -F(
                3**ab, 2 ** (bb + 2)
            ):
                raise ValueError('leading coefficient')
            return dict(cutoff=kmin, family=row, reason='symbolic family', trace=trace)
        if A.denominator % 2 == 0:
            raise ValueError('unexpected even denominator')
        run = v2(A.numerator)
        kmin = max(kmin, used + run + 2 - vc, run + 1 - alpha, run + 2 - beta)
        A /= 2**run
        alpha -= run
        beta -= run
        prefix += 'o' * run
        if beta < alpha:
            raise ValueError('odd run changes b-a')
        if mod4(A - F(3) ** alpha) == 0:
            ch = 'p'
            A = (A - F(3) ** alpha) / 4
            beta -= 2
        elif mod4(A - F(3) ** (alpha - 1)) == 0:
            ch = 'u'
            A = (A - F(3) ** (alpha - 1)) / 4
            alpha -= 1
            beta -= 2
        else:
            raise ValueError('no symbolic last bit guard')
        prefix += ch
        trace.append(
            dict(
                used=beta0 - beta,
                alpha=alpha,
                beta=beta,
                A=str(A),
                prefix=prefix,
                kmin=kmin,
            )
        )
    raise ValueError('remaining non-o rank failed')


@cache
def compile_B(B):
    ab, bb, _ = affine(B)
    rows = []
    for beta in range(bb + 2, bb + 6):
        for alpha in range(ab + 1, beta + 1):
            da, db = (alpha - ab, beta - bb - 2)
            if 2 * db - 3 * da >= 0:
                continue
            ans = eventual(B, alpha, beta)
            ell = (da + 1) // 2
            rows.append(
                dict(
                    alpha=alpha,
                    beta=beta,
                    da=da,
                    db=db,
                    rmin=ell,
                    price=str(F(2) ** (db - 3 * ell) * F(3) ** (2 * ell - da)),
                    **ans,
                )
            )
    return rows


def at_k(B, k):
    out = []
    for row in compile_B(B):
        if k < row['cutoff']:
            f = 'p' + 'o' * k + B
            af, bf, c = affine(f)
            z = F(c - 2 * 3**af, 2**bf)
            a, b = (k + row['alpha'], k + row['beta'])
            D = z * 2**b + 2 * 3**a
            h = decode(a, b, D.numerator) if D.denominator == 1 else None
            if h is not None and (not h.startswith('ou')):
                out.append(dict(row, head=h, actual_k=k))
        elif row['family']:
            out.append(dict(row, actual_k=k))
    return out


def materialize(row, k):
    if 'head' in row:
        return row['head']
    f = row['family']
    return f['prefix'] + 'o' * (k + f['shift']) + f['suffix']


if __name__ == '__main__':
    start = time.monotonic()
    results = []
    checked = 0
    for B in ('p', 'u', 'uu', 'uop', 'uou', 'uoop', 'uoou', 'uoppu', 'upppppu'):
        compiled = compile_B(B)
        cutoff = max((x['cutoff'] for x in compiled))
        for k in range(1, max(130, cutoff + 4)):
            got = {(r['da'], r['db'], materialize(r, k)) for r in at_k(B, k)}
            want = {(r['da'], r['db'], r['h']) for r in head_query('p' + 'o' * k + B)}
            if got != want:
                raise ValueError(('complete comparison', B, k, got, want))
            checked += 1
        results.append(
            dict(
                B=B,
                cutoff=cutoff,
                queries=len(compiled),
                families=[
                    {k: v for k, v in r.items() if k != 'trace'}
                    for r in compiled
                    if r['family']
                ],
            )
        )
    out = dict(
        results=results,
        complete_fixed_count_comparisons=checked,
        seconds=time.monotonic() - start,
    )
    (HERE / 'symbolic_decoder.json').write_text(json.dumps(out, indent=2))
    print(json.dumps(out))
