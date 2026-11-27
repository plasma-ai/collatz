"""Exact pairing probes; no infinite coefficient supplier is asserted."""

from paths import OUTPUT

from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from filtration import kernel, hnf_rows, norm1, fixture, EVID
from flint import fmpz_mat
from util.nonlinear import digits
from util.pairs import code_lcg
from util.boundary import require

OUT = OUTPUT / 'pairing.json'


def valuation(n, p=2):
    if not n:
        return None
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def poly_at(beta, x):
    s = F(0)
    for c in reversed(beta):
        s = x * s + c
    return s


def hankel(code, m, d):
    return fmpz_mat([[code[n - i] for i in range(d + 1)] for n in range(d + 1, m)])


def convolution(beta, code, n):
    return sum(c * code[n - i] for i, c in enumerate(beta) if 0 <= n - i < len(code))


def defect_h(beta, code, m, h, a, b):
    return sum(
        a ** (h - 1 - j) * b**j * convolution(beta, code, m + j) for j in range(h)
    )


def rank_one():
    out = []
    length = 520
    tm = tuple(i.bit_count() % 2 for i in range(length))
    lcg = code_lcg(1, length)
    for name, code, a, b, M, y0 in [
        ('Thue_Morse', tm, 243, 128, 115, None),
        ('lcg_1', lcg, 243, 128, 115, None),
        ('T1_1', tuple(digits(1, 3, 2, length, 1)[0]), 3, 2, 1, 1),
        (
            'GE_bin_root18',
            tuple(digits(2608289966896035103518189240573311, 243, 128, 30, 115)[0]),
            243,
            128,
            115,
            2608289966896035103518189240573311,
        ),
    ]:
        original_N = None
        if name in ('Thue_Morse', 'lcg_1'):
            held, original_N = fixture(name, [[2, 3], [3, 2]])
            require(tuple(code[:128]) == held, 'unchanged original word')
        x, r, c = F(b, a), F(a, b), F(M, a - b)
        ds = list(range(1, 65)) + [80, 96, 112, 128]
        for d in ds:
            m = 2 * d + 1
            if m >= len(code):
                continue
            G = kernel(hankel(code, m, d), d + 1)
            rec = dict(
                name=name,
                d=d,
                m=m,
                rank=len(G),
                original_N=original_N,
                original_word_length=128 if original_N is not None else None,
            )
            if len(G) != 1:
                out.append(rec)
                continue
            beta = G[0]
            require(math.gcd(*beta) == 1, 'primitive saturated rank-one row')
            E = convolution(beta, code, m)
            Bx = poly_at(beta, x)
            k = m - d - 1
            H = norm1(beta)
            rec.update(
                beta=beta,
                norm=H,
                norm_bits=H.bit_length(),
                defect=E,
                defect_v2=valuation(E),
                defect_mod_b=E % b,
            )
            cert_h = next(
                (
                    h
                    for h in range(1, min(8, len(code) - m) + 1)
                    if defect_h(beta, code, m, h, a, b) % b**h
                ),
                None,
            )
            rec['certificate_h'] = cert_h
            rec['original_prefix_covers_certificate'] = (
                original_N is not None and cert_h is not None and m + cert_h <= 128
            )
            # c bounds every tail correction. This cap is valid for every
            # continuation of this finite word, without evaluating real xi.
            if Bx and b**k > c * H:
                cap = (b**k - c * H) / (r ** (d + 1) * abs(Bx)) - c
                upper = (cap.numerator - 1) // cap.denominator
                rec.update(source_cap=upper, source_cap_bits=max(0, upper).bit_length())
                if y0 is not None:
                    rec['actual_source_paid'] = y0 <= upper
                    if cert_h:
                        require(y0 > upper, 'no false actual-source exclusion')
                if original_N is not None:
                    require(
                        original_N > max(0, upper).bit_length(), 'original power unpaid'
                    )
            else:
                rec['source_cap'] = None
            out.append(rec)
        selected = [r for r in out if r['name'] == name]
        normal = [r for r in selected if r['rank'] == 1]
        certified = [r for r in normal if r['certificate_h']]
        print(
            'rank-one',
            name,
            'orders',
            len(selected),
            'rank1',
            len(normal),
            'first-defect',
            sum(bool(r['defect_mod_b']) for r in normal),
            'h<=8',
            len(certified),
            flush=True,
        )
        print(
            'samples',
            [
                (
                    r['d'],
                    r.get('norm_bits'),
                    r.get('defect_v2'),
                    r.get('certificate_h'),
                    r.get('source_cap_bits'),
                )
                for r in selected
                if r['d'] in (8, 16, 32, 48, 64, 96, 128)
            ],
            flush=True,
        )
    return out


def correlated_tail_checks():
    out = []
    for name, a, b, M, y0, cap in [
        ('T1_1', 3, 2, 1, 1, 220),
        ('T1_81', 3, 2, 1, 81, 220),
        ('GE_bin_root18', 243, 128, 115, 2608289966896035103518189240573311, 30),
        ('sparse_9_4', 9, 4, 1, 9264, 30),
    ]:
        code, states, _ = digits(y0, a, b, cap, M)
        x, r, c = F(b, a), F(a, b), F(M, a - b)
        real_lo = F(y0) + F(M, a) * poly_at(code, x)
        real_hi = real_lo + c * x ** len(code)
        for m, d in [(16, 9), (24, 12), (32, 19), (64, 38), (96, 57), (128, 76)]:
            if m + 1 >= len(code):
                continue
            G = kernel(hankel(code, m, d), d + 1)
            R = kernel(
                fmpz_mat(
                    [[states[n - i] for i in range(d + 1)] for n in range(d + 1, m + 1)]
                ),
                d + 1,
            )
            paid = []
            centered_paid = []
            rows = []
            for beta in G:
                S = sum(beta[i] * states[d + 1 - i] for i in range(d + 1))
                require(S % b ** (m - d - 1) == 0, 'forced modulus')
                Bx = poly_at(beta, x)
                ca_hi = real_hi * r ** (d + 1) * abs(Bx) + c * norm1(beta)
                ca_center = (
                    max(
                        abs(xi * r ** (d + 1) * Bx - c * sum(beta) / 2)
                        for xi in (real_lo, real_hi)
                    )
                    + c * norm1(beta) / 2
                )
                require(ca_center <= ca_hi, 'centered tail estimate sharpens CA')
                is_paid = ca_hi < b ** (m - d - 1)
                if is_paid:
                    require(S == 0, 'certified upper CA implies zero')
                    paid.append(beta)
                center_paid = ca_center < b ** (m - d - 1)
                if center_paid:
                    require(S == 0, 'centered upper CA implies zero')
                    centered_paid.append(beta)
                # Recombine tails at one common cut L. The coefficient of
                # the unknown F_L cancels exactly, even for arbitrary F_L.
                L = m
                D = sum(beta[i] * poly_at(code[d + 1 - i : L], x) for i in range(d + 1))
                for arbitrary_tail in (F(0), F(1, 7), F(a, a - b)):
                    xi = F(y0) + F(M, a) * (
                        poly_at(code[:L], x) + x**L * arbitrary_tail
                    )
                    tail_combination = D + x ** (L - d - 1) * Bx * arbitrary_tail
                    require(
                        xi * r ** (d + 1) * Bx - F(M, a) * tail_combination == S,
                        'common future cancels exactly',
                    )
                for h in range(1, min(8, len(code) - m) + 1):
                    C = defect_h(beta, code, m, h, a, b)
                    Sm = sum(beta[i] * states[m - i] for i in range(d + 1))
                    Sh = sum(beta[i] * states[m + h - i] for i in range(d + 1))
                    require(b**h * Sh == a**h * Sm + M * C, 'extended defect identity')
                    if C % b**h:
                        require(S != 0, 'extended defect certifies nonzero value')
                rows.append(
                    dict(beta=beta, S=S, paid=is_paid, centered_paid=center_paid)
                )
            eq = hnf_rows(paid, d + 1) == hnf_rows(R, d + 1)
            out.append(
                dict(
                    name=name,
                    m=m,
                    d=d,
                    rank=len(G),
                    rank_R=len(R),
                    paid=len(paid),
                    centered_paid=len(centered_paid),
                    paid_lattice_equals_R=eq,
                    rows=rows,
                )
            )
            print(
                'CA-upper',
                name,
                m,
                d,
                'rank',
                len(G),
                'rank R',
                len(R),
                'paid',
                len(paid),
                'centered',
                len(centered_paid),
                'exact R lattice',
                eq,
                flush=True,
            )
    return out


if __name__ == '__main__':
    result = {'rank_one': rank_one(), 'correlated_tails': correlated_tail_checks()}
    OUT.write_text(json.dumps(result, indent=1) + '\n')
    print('ALL PAIRING CHECKS PASS', flush=True)
