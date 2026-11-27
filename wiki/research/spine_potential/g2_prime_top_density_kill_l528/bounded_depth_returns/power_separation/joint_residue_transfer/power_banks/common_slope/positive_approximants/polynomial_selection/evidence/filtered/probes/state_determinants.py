"""Pay source-state determinant content and replay the positivity counterexample."""

from paths import OUTPUT

from pathlib import Path
from fractions import Fraction as F
from math import gcd
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pairing import hankel, poly_at, norm1
from filtration import fixture
from flint import fmpz_mat, fmpq_mat, fmpz_poly
from util.nonlinear import digits
from util.boundary import require


def fraction_data(q):
    q = F(q)
    return [q.numerator, q.denominator]


def signed_content(H, B):
    h = len(B) - 1
    j = next(i for i, v in enumerate(B) if v)
    cofactor = (-1) ** j * int(
        fmpz_mat(
            [[int(H[r, c]) for c in range(h + 1) if c != j] for r in range(h)]
        ).det()
    )
    require(
        gcd(*B) == 1 and cofactor and cofactor % B[j] == 0, 'primitive cofactor content'
    )
    return cofactor // B[j]


def actual_determinants(rows):
    out = []
    for name, a, b, M, y0, cap in [
        ('T1_1', 3, 2, 1, 1, 520),
        ('GE_bin_root18', 243, 128, 115, 2608289966896035103518189240573311, 30),
    ]:
        code, states, _ = digits(y0, a, b, cap, M)
        for R in rows:
            h = R['h']
            ell = R['error']
            if R['name'] != name or h == 0 or h > 64 or ell is None or ell > len(code):
                continue
            if name == 'T1_1' and h not in (4, 8, 14, 16, 23, 32, 48, 64):
                continue
            B = R['B']
            H = hankel(code, 2 * h + 1, h)
            g = signed_content(H, B)
            V = fmpz_mat(
                [[states[h + 1 + i - j] for j in range(h + 1)] for i in range(h + 1)]
            )
            delta = int(V.det())
            J = M * R['p'] + a * y0 * R['q']
            require(J % b**ell == 0, 'original value has full normal contact order')
            require(
                b ** (2 * h + 1) * delta == g * M**h * J,
                'exact state determinant identity',
            )
            divisor = g * M**h * b ** (ell - 2 * h - 1)
            require(
                delta % divisor == 0 and delta // divisor == J // b**ell,
                'same exact integer quotient, with every content retained',
            )
            require(
                norm1(B) ** 2 * 4**h * g * g <= (h + 1) ** (h + 3),
                'content-cleared Hadamard upper bound',
            )
            out.append(
                dict(
                    name=name,
                    h=h,
                    ell=ell,
                    B=B,
                    signed_content=g,
                    source=y0,
                    state_determinant=delta,
                    source_value=J,
                    determinant_divisor=divisor,
                    integer_quotient=J // b**ell,
                )
            )
    print('actual state determinant checks', len(out), flush=True)
    return out


def symbolic_originals(rows):
    out = []
    a, b, M = 243, 128, 115
    for name in ('Thue_Morse', 'lcg_1'):
        code, N = fixture(name, [[2, 3], [3, 2]])
        for h in (3, 8, 16):
            R = next(r for r in rows if r['name'] == name and r['h'] == h)
            H = hankel(code, 2 * h + 1, h)
            g = signed_content(H, R['B'])
            dets = []
            for start in (0, 1):
                states = [F(start)]
                for e in code[: 2 * h + 1]:
                    states.append((a * states[-1] + M * e) / b)
                V = fmpq_mat(
                    [
                        [str(states[h + 1 + i - j]) for j in range(h + 1)]
                        for i in range(h + 1)
                    ]
                )
                dets.append(F(str(V.det())))
            multiplier = F(g * M**h, b ** (2 * h + 1))
            require(
                dets[0] == multiplier * M * R['p']
                and dets[1] - dets[0] == multiplier * a * R['q'],
                'symbolic affine original source coefficient',
            )
            require(
                R['q'] and N > max(abs(M * R['p']), b ** R['error']).bit_length(),
                'original source fully above cancellation and forced modulus',
            )
            out.append(
                dict(
                    name=name,
                    h=h,
                    original_N=N,
                    original_source_formula='(805*3^N+2187)/792',
                    state_determinant_constant=fraction_data(dets[0]),
                    state_determinant_source_coefficient=fraction_data(
                        dets[1] - dets[0]
                    ),
                    source_value_constant=M * R['p'],
                    source_value_coefficient=a * R['q'],
                    signed_content=g,
                    ell=R['error'],
                )
            )
    print('unchanged original symbolic determinant checks', len(out), flush=True)
    return out


def positivity_witness():
    a, b, M = 243, 128, 115
    code = [0, 0, 0, 1, 0, 1, 1, 0, 0]
    guarded = code + [0]
    A = [0, 0, 0, -1, 2]
    B = [-1, 2, 1, -1, -3]
    h = 4
    p = int(a**h * poly_at(A, F(b, a)))
    q = int(a**h * poly_at(B, F(b, a)))
    require((p, q) == (27262976, -160919697), 'literal negative Pade value')
    require(fmpz_poly(A).gcd(fmpz_poly(B)).degree() == 0, 'normal primitive pair')
    H = hankel(code, 9, h)
    require(
        H.rank() == h and H * fmpz_mat([[v] for v in B]) == fmpz_mat(h, 1),
        'exact unique normal denominator',
    )
    modulus = b ** len(guarded)
    rho = (
        -M
        * sum(e * b**j * pow(a, -j - 1, modulus) for j, e in enumerate(guarded))
        % modulus
    )
    y0 = rho + modulus * ((106 - rho) * pow(modulus, -1, M) % M)
    require(y0 > 4 and y0 % M == 106, 'literal positive ordinary coset')
    x0 = (36 * y0 - 136) // 115 - 1
    require(115 * (x0 + 1) + 136 == 36 * y0, 'exact literal source reconstruction')
    word = ''.join(('1110110', '1101110')[e] for e in guarded)
    states = [x0]
    for bit in map(int, word):
        x = states[-1]
        require(x % 2 == bit, 'actual parity, including the next macro guard')
        states.append((3 * x + 1) // 2 if bit else x // 2)
    ys = []
    for j in range(len(guarded) + 1):
        numerator = 115 * (states[7 * j] + 1) + 136
        require(numerator % 36 == 0, 'ordinary normalized endpoint')
        ys.append(numerator // 36)
    require(
        all(b * ys[j + 1] == a * ys[j] + M * guarded[j] for j in range(len(guarded))),
        'one original path for every digit',
    )
    J = M * p + a * y0 * q
    require(
        J % b**9 == 0 and abs(J) >= b**9, 'counterexample is an unpaid actual source'
    )
    print('negative Pade prefix: ordinary source x', x0, 'normalized y', y0, flush=True)
    return dict(
        code=code,
        next_guard=0,
        A=A,
        B=B,
        p=p,
        q=q,
        original_x=x0,
        normalized_y=y0,
        macro_states=ys,
        source_value=J,
        forced_modulus=b**9,
    )


if __name__ == '__main__':
    rows = json.loads((OUTPUT / 'normal_chain.json').read_text())
    out = dict(
        actual=actual_determinants(rows),
        symbolic_originals=symbolic_originals(rows),
        positivity_counterexample=positivity_witness(),
    )
    (OUTPUT / 'state_determinants.json').write_text(json.dumps(out, indent=1) + '\n')
    print('ALL SOURCE-CONTENT AND LITERAL POSITIVITY CHECKS PASS', flush=True)
