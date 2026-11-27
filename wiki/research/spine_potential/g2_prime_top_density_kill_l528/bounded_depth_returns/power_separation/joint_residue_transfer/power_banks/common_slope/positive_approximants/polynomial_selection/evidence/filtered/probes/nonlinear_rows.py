"""Specialize low-degree nonlinear rows before testing irreducibility and price.

The source is fixed. Original power states are kept symbolically; small roots
used in other tests are not substituted for them.
"""

from paths import OUTPUT

from pathlib import Path
from math import gcd
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from filtration import fixture, kernel, norm1
from flint import fmpz_poly
from util.joint_images import matrix
from util.nonlinear import ev, digits
from util.boundary import require
from util import boundary


def primitive(poly):
    content = gcd(*poly) if any(poly) else 0
    return content, [v // content for v in poly] if content else []


def examine(name, code, cuts, orders, d, K, a, b, M, y0=None, N=None):
    width = d + 1
    H = matrix(code, cuts, orders, d, K)
    rows = kernel(H, width * (K + 1))
    m = orders[0]
    result = []
    paid = []
    common = None
    actual_cuts = []
    if N is not None:
        for cut, order in zip(cuts, orders):
            word = sum(((2, 3) if e else (3, 2) for e in code[:cut]), ())
            S, O, E = boundary.data(word)
            modulus = b**order
            z = boundary.source_mod(N, S, O, E, 36 * modulus)
            numerator = M * z + 136
            require(numerator % 36 == 0, 'actual normalized source division')
            y = numerator // 36 % modulus
            actual_cuts.append(
                dict(cut=cut, order=order, modulus=modulus, source_residue=y)
            )
    for row in rows:
        p = [ev(row[j * width : (j + 1) * width], a, b, d) for j in range(K + 1)]
        content, q = primitive(p)
        Q = fmpz_poly(q)
        factors = (
            [] if not q else [(list(map(int, f)), int(e)) for f, e in Q.factor()[1]]
        )
        irreducible = bool(Q.degree() >= 2 and len(factors) == 1 and factors[0][1] == 1)
        coefficients = [p[j] * M ** (K - j) * (-a) ** j for j in range(K + 1)]
        J = fmpz_poly(coefficients)
        degree = J.degree()
        # Beyond D, the leading monomial dominates all lower terms by >=1/2.
        D = (
            0
            if degree <= 0
            else 2
            * sum(abs(coefficients[j]) for j in range(degree))
            // abs(coefficients[degree])
            + 2
        )
        rec = dict(
            coefficients=row,
            coordinate_norms=[
                norm1(row[j * width : (j + 1) * width]) for j in range(K + 1)
            ],
            specialized_coefficients=p,
            specialized_content=content,
            primitive_specialization=q,
            factors=factors,
            irreducible=irreducible,
            source_polynomial=coefficients,
            dominance_threshold=D,
        )
        if q:
            common = Q if common is None else common.gcd(Q)

        # Price all evaluated coefficients, including their integer content.
        def absolute_price(y):
            return sum(abs(v) * y**j for j, v in enumerate(coefficients))

        cap = None
        if degree >= 1 and absolute_price(0) < b**m:
            lo, hi = 0, 1
            while absolute_price(hi) < b**m:
                hi *= 2
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if absolute_price(mid) < b**m:
                    lo = mid
                else:
                    hi = mid
            cap = lo
        rec['absolute_source_cap'] = cap
        if y0 is not None:
            value = int(J(y0))
            price = absolute_price(y0)
            rec.update(
                actual_source=y0,
                actual_value=value,
                actual_absolute_price=price,
                paid=price < b**m,
            )
            require(value % b**m == 0, 'actual original source divisibility')
            if price < b**m:
                require(value == 0, 'paid rows are source-zero')
                require(not irreducible, 'paid specialization cannot be irreducible')
                if q:
                    paid.append(Q)
        if N is not None and degree >= 1:
            # The unchanged source y0=(805*3^N+2187)/792 exceeds 3^N.
            # At cut i it is still larger. Both comparisons use small integers
            # to avoid materializing the original 3^N.
            require(
                N > max(D, b ** max(orders)).bit_length(),
                'actual power exceeds dominance and every modulus',
            )
            rec['original_source_fully_canceled_value_above_modulus'] = True
        for source in actual_cuts:
            require(
                int(J(source['source_residue'])) % source['modulus'] == 0,
                'fully specialized value at every original cut',
            )
        result.append(rec)
    paid_gcd = None
    for Q in paid:
        paid_gcd = Q if paid_gcd is None else paid_gcd.gcd(Q)
    record = dict(
        name=name,
        cuts=cuts,
        orders=orders,
        d=d,
        K=K,
        a=a,
        b=b,
        M=M,
        original_N=N,
        actual_cut_residues=actual_cuts,
        rank=len(rows),
        rows=result,
        full_specialized_gcd=None if common is None else list(map(int, common)),
        paid_nonzero_specializations=len(paid),
        paid_specialized_gcd=None if paid_gcd is None else list(map(int, paid_gcd)),
    )
    print(
        name,
        'cuts',
        cuts,
        'orders',
        orders,
        'd,K',
        d,
        K,
        'rank',
        len(rows),
        'irreducible',
        sum(r['irreducible'] for r in result),
        'paid',
        len(paid),
        'paid gcd',
        record['paid_specialized_gcd'],
        flush=True,
    )
    return record


def main():
    output = []
    for name in ('Thue_Morse', 'lcg_1'):
        code, N = fixture(name, [[2, 3], [3, 2]])
        for m, d, K in [(32, 10, 2), (48, 16, 2), (64, 21, 2), (32, 8, 3), (48, 12, 3)]:
            output.append(examine(name, code, [0], [m], d, K, 243, 128, 115, N=N))
        output.append(
            examine(name, code, [0, 24, 48], [8, 12, 16], 12, 2, 243, 128, 115, N=N)
        )
        if name == 'Thue_Morse':
            output.append(
                examine(name, code, [0, 48], [32, 32], 10, 2, 243, 128, 115, N=N)
            )
        else:
            output.append(
                examine(
                    name, code, [23, 27, 46, 94], [32] * 4, 19, 3, 243, 128, 115, N=N
                )
            )
    code, states, complete = digits(1, 3, 2, 140, 1)
    require(complete, 'actual complete-digit source')
    for m, d, K in [(32, 10, 2), (48, 16, 2), (64, 21, 2), (32, 8, 3), (48, 12, 3)]:
        output.append(examine('T1_1', code, [0], [m], d, K, 3, 2, 1, y0=1))
    source = 2608289966896035103518189240573311
    code, states, complete = digits(source, 243, 128, 30, 115)
    output.append(
        examine('GE_bin_root18', code, [0], [16], 5, 2, 243, 128, 115, y0=source)
    )
    (OUTPUT / 'nonlinear_rows.json').write_text(json.dumps(output, indent=1) + '\n')
    print('ALL NONLINEAR SPECIALIZATION CHECKS PASS', flush=True)


if __name__ == '__main__':
    main()
