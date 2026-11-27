"""First test of the negative-root/positive-source binary separation repair."""

from fractions import Fraction as F

from source_mass import make, need, literal_data


def val2(v):
    v = F(v)
    need(v != 0, 'nonzero valuation argument')
    a = abs(v.numerator)
    b = v.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def one(m, h, K):
    rec = make(m, h, K)
    X, O, lam, gamma, hs = literal_data(m, 3, h + K)
    roots = []
    for row in rec['source_rows']:
        J = row['J']
        c = row['primitive_vector']
        S = row['actual_source']
        P = sum((v * lam[j] for v, j in zip(c, J)), F(0))
        if not P:
            roots.append(dict(J=J, homogeneous_zero=True))
            continue
        root = F(m) - S / P
        ell = val2(F(S) / P)
        need(
            ell >= 4 * h - val2(P),
            'binary precision follows from actual source divisibility',
        )
        N, D = root.numerator, root.denominator
        bound_usable = m > 0 and root < 0 and ell >= 0
        if bound_usable:
            need(D % 2 == 1, 'binary-integral fitted root has odd denominator')
            need(
                (m * D - N) % 2**ell == 0,
                'fitted source agrees with original at full binary precision',
            )
            need(D >= F(2**ell) / (m - root), 'complete negative-root denominator toll')
        roots.append(
            dict(
                J=J,
                homogeneous_zero=False,
                root=str(root),
                root_float=float(root),
                denominator_bits=D.bit_length(),
                binary_precision=ell,
                toll_usable=bound_usable,
                exact_toll=(m * D - N) // 2**ell if bound_usable else None,
            )
        )
    active = [r for r in roots if not r['homogeneous_zero']]
    eligible = [r for r in active if r['toll_usable']]
    return dict(
        m=m,
        h=h,
        K=K,
        roots=roots,
        total=len(roots),
        negative=sum(F(r['root']) < 0 for r in active),
        positive=sum(F(r['root']) > 0 for r in active),
        homogeneous_zero=len(roots) - len(active),
        min_root=min(r['root_float'] for r in active),
        max_root=max(r['root_float'] for r in active),
        min_denominator_bits=min(r['denominator_bits'] for r in eligible)
        if eligible
        else None,
        max_binary_precision=max(r['binary_precision'] for r in eligible)
        if eligible
        else None,
        smallest_exact_toll=min(r['exact_toll'] for r in eligible)
        if eligible
        else None,
    )


def main():
    out = [
        one(*c)
        for c in (
            (31, 5, 6),
            (31, 5, 7),
            (31, 6, 7),
            (27, 5, 8),
            (63728127, 5, 8),
            (63728127, 6, 10),
            (-17, 3, 5),
            (41727, 2, 2),
            (41727, 2, 3),
        )
    ]
    return out
