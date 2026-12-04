"""Exact positive-center transport and retained compact-return witnesses.

All checks use integer or Fraction arithmetic and remain active under -O.
The default checks all retained inputs; it does not infer infinite survival
or exclude arbitrary cheaper heads. No discovery search is required.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path
from typing import Any

from tools import Checker, evidence_parser

C = Checker(quiet=True)
A0, DA = 121033243190, 125524238436
DATA = Path(__file__).resolve().parent / 'assets' / 'inputs.json'


def need(label: str, condition: object) -> None:
    """Record an obligation and stop on its failure."""
    if not C.check(label, bool(condition)):
        raise ValueError(label)


def valuation(x: int, p: int) -> int:
    """Return an exact finite prime valuation."""
    need('valuation input nonzero', x != 0)
    count = 0
    while x % p == 0:
        count += 1
        x //= p
    return count


def native(x: F, a: int = 3, eps: int = 1) -> F:
    """Follow numerator parity on an odd-denominator rational."""
    return (a * x + eps) / 2 if x.numerator % 2 else x / 2


def trace(A: int, offset: int, horizon: int) -> tuple[list[int], list[tuple[int, int]]]:
    """Read one prescribed power source with its complete signed carry."""
    need('positive power and finite horizon', A >= 1 and horizon >= 1)
    modulus = 2**horizon
    residue = (pow(3, A, modulus) - offset) % modulus
    odd, carry = 0, -offset
    word, states = [], [(odd, carry)]
    for t in range(horizon):
        bit = residue % 2
        word.append(bit)
        if bit:
            odd += 1
            carry = 3 * carry + 2**t
            residue = (3 * residue + 1) // 2
        else:
            residue //= 2
        modulus //= 2
        residue %= modulus
        states.append((odd, carry))
    return word, states


def rank(states: list[tuple[int, int]], t: int, q: int, A: int) -> tuple[F, F, int]:
    """Return exact coefficients L,K with canonical rank L*3^A+K."""
    odd, carry = states[t]
    a = valuation(carry + 2 ** (t + q), 3)
    need('canonical valuation below homogeneous power', a < A + odd)
    scale = F(2**a, 2 ** (t + q) * 3**a)
    return 3**odd * scale, (carry + 2 ** (t + q)) * scale, a


def bank(A: int, horizon: int) -> list[tuple[int, int, int, int, int]]:
    """Check the complete offset interval for formal power meetings."""
    _, ss = trace(A, 10, horizon)
    odd = ss[-1][0]
    need('complete possible power offsets affordable', A + odd < 3 * (A - 2) // 2 - 1)
    need('complete possible power offsets positive', A + odd - horizon > 0)
    found = []
    for d in range(odd - horizon, odd + 1):
        _, ds = trace(A + d, 1, horizon)
        for t, ((o, c), (b, k)) in enumerate(zip(ss, ds)):
            if o == d + b and c == k:
                found.append((t, d, o, b, c))
                break
    return sorted(found)


def positive_center(data: dict[str, Any]) -> None:
    """Replay positive-cycle transport and its native original residues."""
    center = F(17 * 2**30, 3**23) - 3
    z, odds = center, 0
    for _ in range(111):
        odds += z.numerator % 2
        z = native(z)
    need('positive cycle entry at111', z == 2 and odds == 72)
    need('positive cycle next step', native(z) == 1)
    N0, DN = 3 * (A0 - 2) // 2, 3 * DA // 2
    need('global ternary period', DN == 2 * 3**23 and pow(2, DN, 3**24) == 1)
    need(
        'base original multiple of3',
        (pow(2, N0 + 36, 3**24) + 17 * 2**30 - 5 * 3**23) % 3**24 == 0,
    )
    for row in data['positive_center']:
        j, expected_a = row['j'], row['a']
        A, N = A0 + DA * j, N0 + DN * j
        m = 3**35
        nmod = ((pow(2, N + 36, m) + 17 * 2**30 - 5 * 3**23) % m) // 3**23
        need(
            'actual canonical ternary guard',
            nmod % 3 == 0 and valuation((nmod + 3) % 3**12, 3) == expected_a,
        )
        modulus = 2**112
        residue = (
            (pow(2, N + 36, modulus) + 17 * 2**30) * pow(3**23, -1, modulus) - 3
        ) % modulus
        z = center
        for _ in range(112):
            bit = residue % 2
            need('original donor native prefix', bit == z.numerator % 2)
            residue = (3 * residue + 1) // 2 if bit else residue // 2
            modulus //= 2
            residue %= modulus
            z = native(z)
        B, H = N // 2 + 11, (A - 42) // 4
        need(
            'terminal exponents and two-clock range',
            N % 2 == 0 and A > B + H and B >= 2 * H + 3,
        )
    for A in (42, 46, 50, 66, 98, 130, 258):
        B, H = (3 * A + 38) // 4, (A - 42) // 4
        x, z = 3**A - 10, 3**B + 1
        xs, zs = {x}, {z}
        for _ in range(H):
            x = (3 * x + 1) // 2 if x % 2 else x // 2
            z = (3 * z + 1) // 2 if z % 2 else z // 2
            xs.add(x)
            zs.add(z)
        need(
            'literal two-clock finite analogue', xs.isdisjoint(zs) and 3**B > 13 * 6**H
        )


def compact(data: dict[str, Any]) -> None:
    """Check every retained return, rank law, and specified later payment."""
    seed = 326211293769454532
    prefix, _ = trace(A0 + DA * seed, 10, 64)
    for row in data['returns']:
        j, hs, qend = row['j'], row['hs'], row['q_end']
        A = A0 + DA * j
        tail = ''.join('000' + '1' * h + '010000' for h in hs)
        expected = prefix + [int(b) for b in tail + '0' * qend + '1']
        word, states = trace(A, 10, len(expected))
        donor_word, ds = trace(A + 13, 1, len(expected))
        need('one fixed original realizes all specified letters', word == expected)
        need('rank comparison horizon well below exponent', 100 * len(expected) < A)
        t = 64
        for i, h in enumerate(hs):
            end = t + h + 9
            dq = 3 if i < len(hs) - 1 else qend
            dw = '010000' + '1' * (h - 3) + '000111'
            need('native full donor word', donor_word[t:end] == [int(b) for b in dw])
            for cut in (t, end):
                o, c = states[cut]
                b, k = ds[cut]
                need(
                    'compact affine identity',
                    13 + b - o == 1 and k - 3 * c == 2 ** (cut + 1),
                )
            L0, K0, a0 = rank(states, t, 3, A)
            L1, K1, a1 = rank(states, end, dq, A)
            ratio = (
                F(3 ** (h - 1), 2 ** (h + 4))
                if dq == 0
                else F(3 ** (h + 1), 2 ** (h + 9))
            )
            add = F(7, 16) if dq == 0 else F(511, 512)
            need(
                'exact canonical return law',
                a0 == 0
                and a1 == (2 if dq == 0 else 0)
                and ratio * L0 == L1
                and ratio * K0 + add == K1,
            )
            t = end
        need('specified endpoint', t == row['end'])
        need('no formal power-bank merger in displayed return', not bank(A, t))
        if row.get('scan512'):
            hits = bank(A, 512)
            if row['first_power'] is None:
                need('finite complete power bank through512', not hits)
            else:
                need(
                    'first power payment403 offset37',
                    hits[0][:4] == (403, 37, 235, 198),
                )
                need('full payment numerator', hits[0][4] == row['payment_C'])
                a = F(3**14, 2**22)
                r = -(8 * a - F(1, 64)) / (a - 1)
                need('rational period center', r == F(-5456888, 84095))
                Y = (2**64 * r + 9110606816232261355) / 3**41
                need(
                    'nonzero pulled-back form',
                    Y < 0
                    and F(-33298553298228571893360761, 1022398876779392427520095) == Y,
                )
                vv = valuation(
                    (Y.denominator * pow(3, A, 2**768) - Y.numerator) % 2**768, 2
                )
                need('exact actual exit valuation333', vv == 333)
                native_word, _ = trace(A, 10, 768)
                z = r
                for cut in range(64, 334):
                    bit = z.numerator % 2
                    need(
                        'native period match and first forced exit',
                        (native_word[cut] == bit) == (cut < 333),
                    )
                    z = native(z)


def scope_checks(data: dict[str, Any]) -> None:
    """Check finite shadow lifts, exact periodic exception, and controls."""
    for row in data['lifts']:
        k, A = row['k'], A0 + DA * row['j']
        Q = 3**k - 2 ** (k + 1)
        P = 9 * Q - 2**k
        vv = valuation((Q * pow(3, A, 2**512) - P) % 2**512, 2)
        need(
            'original lift resonance and valuation',
            vv == row['valuation'] and 2 + valuation(A - 2, 2) == k,
        )
        word, _ = trace(A, 10, vv + 1)
        z = F(P, Q) - 10
        for cut in range(vv + 1):
            need(
                'actual rational shadow and first mismatch',
                (word[cut] == z.numerator % 2) == (cut < vv),
            )
            z = native(z)
        need('excluded negative exponent source', 2**k == Q * 9 - P)
    need('three separate finite grammar tests', len(data['grammars']) == 3)
    for row in data['grammars']:
        A, H = A0 + DA * row['j'], row['horizon']
        expected = '1111' + ''.join(row['blocks'][i.bit_count() % 2] for i in range(48))
        word, ss = trace(A, 10, H)
        need('fixed ordinary grammar prefix', word == [int(b) for b in expected])
        for c in (10, 7, 5):
            for d in range(ss[-1][0] - H, 0):
                _, ds = trace(A + d, c, H)
                need(
                    'complete negative-offset finite nonmerger',
                    all(o != d + b or k != v for (o, k), (b, v) in zip(ss, ds)),
                )
    x, o, c, t = 71, 0, -10, 0
    while x != 1 and t < 100:
        if x % 2:
            o, c = o + 1, 3 * c + 2**t
            x = (3 * x + 1) // 2
        else:
            x //= 2
        t += 1
    need(
        'positive exact periodic counterexample',
        (x, t, o, c) == (1, 65, 37, 420491770248316829) and F(2**65 - c, 3**37) == 81,
    )
    for a, eps, start, length in (
        (3, -1, 5, 3),
        (3, -1, 17, 11),
        (5, 1, 13, 7),
        (5, 1, 17, 7),
    ):
        x = start
        beta, S, even_sum = F(1), F(0), F(0)
        path = []
        for _ in range(length):
            path.append(x)
            if x % 2:
                S += F(eps, a) * beta
                beta *= F(2, a)
                x = (a * x + eps) // 2
            else:
                even_sum += beta
                beta *= 2
                x //= 2
        need(
            'full positive control cycle',
            x == start and 1 not in path and len(set(path)) == length,
        )
        need(
            'control weighted carry identity',
            beta + F(a - 2, eps) * S == 1 + even_sum and (start + S) / beta == start,
        )


def main() -> int:
    """Run every retained exact obligation."""
    evidence_parser(
        'Positive-center transport and compact-return witnesses.'
    ).parse_args()
    data = json.loads(DATA.read_text())
    need(
        'nonempty exact input domains',
        len(data['positive_center']) == 6
        and len(data['returns']) == 9
        and len(data['lifts']) == 5,
    )
    positive_center(data)
    compact(data)
    scope_checks(data)
    return C.finish()


if __name__ == '__main__':
    raise SystemExit(main())
