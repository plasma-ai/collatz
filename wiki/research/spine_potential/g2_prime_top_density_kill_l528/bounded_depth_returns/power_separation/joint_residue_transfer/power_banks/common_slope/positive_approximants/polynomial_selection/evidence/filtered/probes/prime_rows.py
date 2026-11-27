"""Odd-prime Hankel look-ahead supplies individual integer-nonzero rows."""

from paths import OUTPUT

from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from filtration import fixture
from pairing import hankel, convolution, poly_at, norm1
from flint import fmpz_mat, nmod_mat
from util.nonlinear import digits
from util.pairs import code_lcg
from util.boundary import require


def lookahead(code, p, limit):
    """Exact finite-field principal Hankel normal-index construction."""
    n = 0
    result = []
    while n <= limit:
        if n == 0:
            pi = [1]
            det = 1
        else:
            H = nmod_mat([[code[i + j] for j in range(n)] for i in range(n)], p)
            det = int(H.det())
            require(det, 'look-ahead Hankel block is nonsingular')
            rhs = nmod_mat([[-code[n + i] for _ in range(1)] for i in range(n)], p)
            sol = H.solve(rhs)
            pi = [int(sol[i, 0]) for i in range(n)] + [1]

        def pairing(k):
            return sum(v * code[j + k] for j, v in enumerate(pi)) % p

        require(
            all(pairing(k) == 0 for k in range(n)), 'orthogonality below normal index'
        )
        nu = next((k for k in range(n, len(code) - n) if pairing(k)), None)
        result.append(
            dict(
                n=n,
                orthogonal_polynomial=pi,
                determinant_mod_prime=det,
                first_defect_index=nu,
            )
        )
        if nu is None or nu + 1 > limit:
            break
        nxt = nu + 1
        block = nmod_mat([[code[i + j] for j in range(nxt)] for i in range(nxt)], p)
        r = nu - n
        predicted = det * (-1) ** (r * (r + 1) // 2) * pow(pairing(nu), r + 1, p) % p
        require(
            int(block.det()) == predicted and predicted,
            'anti-triangular look-ahead determinant',
        )
        n = nxt
    return result


def examine(name, code, a, b, M, y0=None, N=None, limit=128):
    prime = 3
    require(
        a % prime == 0 and b % prime and M % prime,
        'nonzero evaluation at the odd prime',
    )
    indices = lookahead(code, prime, limit + 1)
    normals = [r['n'] for r in indices if r['n']]
    out = []
    for n in normals:
        h = n - 1
        m0 = 2 * h + 1
        if h == 0:
            B = [1]
        else:
            H = hankel(code, m0, h)
            K, dim = H.nullspace()
            require(dim == 1, 'rank-one exact integer kernel')
            B = [int(K[i, 0]) for i in range(h + 1)]
            content = gcd(*B)
            B = [v // content for v in B]
        A = [convolution(B, code, j) for j in range(h + 1)]
        first_error = next(
            (k for k in range(m0, len(code)) if convolution(B, code, k)), None
        )
        m = len(code) if first_error is None else first_error
        require(A[-1] % prime, 'primitive numerator leading coefficient is a unit')
        p = int(a**h * poly_at(A, F(b, a)))
        q = int(a**h * poly_at(B, F(b, a)))
        require(M * p % prime, 'source value nonzero for every integer y0')
        rec = dict(
            h=h,
            m=m,
            base_order=m0,
            first_error_certified=first_error is not None,
            A=A,
            B=B,
            p=p,
            q=q,
            norm=norm1(B),
            norm_bits=norm1(B).bit_length(),
            source_value_mod_prime=M * p % prime,
            prime=prime,
            original_prefix_covered=N is not None and m <= 128,
        )
        if rec['original_prefix_covered']:
            modulus = b**m
            numerator = (805 * pow(3, N, 792 * modulus) + 2187) % (792 * modulus)
            require(numerator % 792 == 0, 'exact unchanged original normalization')
            source_residue = numerator // 792
            require(
                (M * p + a * source_residue * q) % modulus == 0,
                'prime-certified value has the forced modulus at the original source',
            )
            rec['original_source_residue'] = source_residue
            rec['original_forced_modulus'] = modulus
        x, r, c = F(b, a), F(a, b), F(M, a - b)
        Bx = poly_at(B, x)
        if Bx and b ** (m - h - 1) > c * norm1(B):
            cap = (b ** (m - h - 1) - c * norm1(B)) / (r ** (h + 1) * abs(Bx)) - c
            cap = (cap.numerator - 1) // cap.denominator
            rec['source_cap'] = cap
            if y0 is not None:
                require(
                    y0 > cap,
                    'no false actual-source exclusion at a prime-certified row',
                )
            if N is not None and rec['original_prefix_covered']:
                require(N > max(0, cap).bit_length(), 'unchanged original power unpaid')
        if y0 is not None:
            value = M * p + a * y0 * q
            require(
                value and value % prime and value % b**m == 0,
                'actual nonzero forced source value',
            )
            rec['actual_value'] = value
        out.append(rec)
    print(
        name,
        'prime-certified ranks',
        len(out),
        'covered',
        sum(r['original_prefix_covered'] for r in out),
        'last h',
        out[-1]['h'],
        'sample',
        [
            (r['h'], r['norm_bits'], max(0, r.get('source_cap', 0)).bit_length())
            for r in out
            if r['h'] in (8, 16, 32, 48, 64, 96, 128)
        ],
        flush=True,
    )
    return dict(
        name=name,
        a=a,
        b=b,
        M=M,
        original_source=y0,
        original_N=N,
        lookahead=indices,
        rows=out,
    )


if __name__ == '__main__':
    out = []
    for name, code in [
        ('Thue_Morse', tuple(i.bit_count() % 2 for i in range(520))),
        ('lcg_1', code_lcg(1, 520)),
    ]:
        held, N = fixture(name, [[2, 3], [3, 2]])
        require(tuple(code[:128]) == held, 'same original 128-digit source asset')
        out.append(examine(name, code, 243, 128, 115, N=N))
    code, _, complete = digits(1, 3, 2, 520, 1)
    require(complete, 'complete-digit source')
    out.append(examine('T1_1', code, 3, 2, 1, y0=1))
    source = 2608289966896035103518189240573311
    code, _, _ = digits(source, 243, 128, 30, 115)
    out.append(examine('GE_bin_root18', code, 243, 128, 115, y0=source, limit=7))
    extra = json.loads((OUTPUT / 'literal_blocks.json').read_text())
    for bank in extra:
        witness = next(
            w for w in bank['witnesses'] if w['code'] == [0, 1, 1, 0, 1, 0, 0, 1]
        )
        code, _, complete = digits(witness['normalized_y'], bank['a'], bank['b'], 8, 1)
        require(
            complete and list(code) == witness['code'],
            'same guarded additional literal source',
        )
        record = examine(
            'literal_' + str(bank['a']) + '_' + str(bank['b']),
            code,
            bank['a'],
            bank['b'],
            1,
            y0=witness['normalized_y'],
            limit=3,
        )
        record['original_literal_x'] = witness['original_x']
        out.append(record)
    (OUTPUT / 'prime_rows.json').write_text(json.dumps(out, indent=1) + '\n')
    print('ALL PRIME-CERTIFIED HANKEL AND HEIGHT CHECKS PASS', flush=True)
