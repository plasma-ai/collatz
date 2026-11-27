"""Construct consecutive balanced/near-balanced rows and check their exact determinant."""

from paths import OUTPUT

from fractions import Fraction as F
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pairing import kernel, hankel, convolution, poly_at, norm1, valuation
from flint import fmpz_mat, fmpz_poly
from util.nonlinear import digits
from util.pairs import code_lcg
from util.boundary import require


def conv(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, c in enumerate(a):
        for j, e in enumerate(b):
            out[i + j] += c * e
    return out


def run_chain(name, code, a, b, M, y0=None):
    h = 0
    previous = None
    out = []
    while 2 * h + 1 < len(code) and h <= 128:
        m = 2 * h + 1
        H = hankel(code, m, h)
        G = kernel(H, h + 1)
        require(len(G) == 1, 'one near-balanced direction')
        B = G[0]
        A = [convolution(B, code, j) for j in range(h + 1)]
        require(fmpz_poly(A).gcd(fmpz_poly(B)).degree() == 0, 'polynomial pair coprime')
        error = next((n for n in range(m, len(code)) if convolution(B, code, n)), None)
        E = convolution(B, code, m)
        p = int(a**h * poly_at(A, F(b, a)))
        q = int(a**h * poly_at(B, F(b, a)))
        J = None if y0 is None else M * p + a * y0 * q
        rec = dict(
            name=name,
            h=h,
            m=m,
            A=A,
            B=B,
            error=error,
            next_h=None if error is None else error - h,
            norm=norm1(B),
            norm_bits=norm1(B).bit_length(),
            p=p,
            q=q,
            J=J,
            first_defect=E,
            first_defect_v2=valuation(E),
        )
        if previous is not None:
            degree = previous['error']
            D = [v - w for v, w in zip(conv(previous['A'], B), conv(A, previous['B']))]
            require(
                len(D) == degree + 1 and D[-1] != 0 and not any(D[:-1]),
                'adjacent determinant is nonzero constant times X^(h+k)',
            )
            require(
                previous['p'] * q - p * previous['q'] == D[-1] * b**degree,
                'evaluated determinant retains exact coefficient and modulus',
            )
            if y0 is not None:
                require(previous['J'] or J, 'adjacent source values cannot both vanish')
            rec['determinant_coefficient'] = D[-1]
        if h:
            j = next(j for j, v in enumerate(B) if v)
            minor = fmpz_mat(
                [[int(H[r, c]) for c in range(h + 1) if c != j] for r in range(h)]
            )
            cofactor = (-1) ** j * int(minor.det())
            require(cofactor % B[j] == 0, 'primitive cofactor content division')
            content_signed = cofactor // B[j]
            last = [code[m - i] for i in range(h + 1)]
            augmented = fmpz_mat(
                [[int(H[r, c]) for c in range(h + 1)] for r in range(h)] + [last]
            )
            det = int(augmented.det())
            require(
                det == (-1) ** h * content_signed * E,
                'first defect equals content-cleared determinant',
            )
            rec.update(
                cofactor_content=abs(content_signed),
                cofactor_content_bits=abs(content_signed).bit_length(),
                cofactor_content_v2=valuation(content_signed),
                augmented_det=det,
                augmented_det_v2=valuation(det),
            )
        out.append(rec)
        previous = rec
        if error is None:
            break
        h = error - h
    print(
        name,
        'normal orders',
        len(out),
        'last h',
        out[-1]['h'],
        'source-zero',
        sum(r['J'] == 0 for r in out if r['J'] is not None),
        'source-nonzero',
        sum(r['J'] != 0 for r in out if r['J'] is not None),
        flush=True,
    )
    print(
        'first links', [(r['h'], r['error'], r['next_h']) for r in out[:12]], flush=True
    )
    return out


if __name__ == '__main__':
    length = 520
    result = []
    result += run_chain(
        'Thue_Morse', tuple(i.bit_count() % 2 for i in range(length)), 243, 128, 115
    )
    result += run_chain('lcg_1', code_lcg(1, length), 243, 128, 115)
    result += run_chain('T1_1', digits(1, 3, 2, length, 1)[0], 3, 2, 1, 1)
    source = 2608289966896035103518189240573311
    result += run_chain(
        'GE_bin_root18', digits(source, 243, 128, 30, 115)[0], 243, 128, 115, source
    )
    (OUTPUT / 'normal_chain.json').write_text(json.dumps(result, indent=1) + '\n')
    print('ALL NORMAL-CHAIN CHECKS PASS', flush=True)
