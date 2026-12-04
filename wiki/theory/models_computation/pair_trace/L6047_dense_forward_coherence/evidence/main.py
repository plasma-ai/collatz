"""Check the dense real-coherence counterexample and exact repair tests.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6047_dense_forward_coherence/evidence/main.py
Default and quick modes run the same exact finite obligations, normally
under ten seconds and below 1 GiB. No cached result is read.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser


def require(test: bool, message: str) -> None:
    """Reject a failed obligation in either Python mode."""
    if not test:
        raise ValueError(message)


def affine(w, a=3, c=1):
    o, carry = (0, 0)
    for t, b in enumerate(w):
        if b == '1':
            o += 1
            carry = a * carry + c * 2**t
    return (len(w), o, carry)


def actual(w, n, a=3, c=1):
    for b in w:
        require(n % 2 == int(b), 'n % 2 == int(b)')
        n = (a * n + c) // 2 if n % 2 else n // 2
    return n


def block_shadow(r, d):
    return F(3**d * r - (3**d - 2**d), 2 ** (d + 1))


def dense_real_counterexample(blocks=160):
    r, word, samples = (F(4), '', [])
    old_den_exp = 0
    for j in range(blocks):
        require(F(11, 4) <= r <= 4, 'F(11, 4) <= r <= 4')
        d = 2 if r >= 3 else 3
        old_r = r
        r = block_shadow(r, d)
        word += '1' * d + '0'
        require(F(11, 4) <= r <= 4, 'F(11, 4) <= r <= 4')
        den_exp = r.denominator.bit_length() - 1
        require(r.denominator == 2**den_exp, 'r.denominator == 2 ** den_exp')
        require(den_exp == old_den_exp + d + 1, 'den_exp == old_den_exp + d + 1')
        old_den_exp = den_exp
        if j < 12:
            samples.append({'block': j, 'd': d, 'before': str(old_r), 'after': str(r)})
    require(
        '00' not in word and '010' not in word, "'00' not in word and '010' not in word"
    )
    t, o, carry = affine(word)
    require(F(3**o * -4 + carry, 2**t) == -r, 'F(3 ** o * -4 + carry, 2 ** t) == -r')
    require(
        F(carry, 3**o) == 4 - F(2**t, 3**o) * r,
        'F(carry, 3 ** o) == 4 - F(2 ** t, 3 ** o) * r',
    )
    residue = -carry * pow(3**o, -1, 2**t) % 2**t
    require((residue + 4) % 2 == 1, '(residue + 4) % 2 == 1')
    require(
        actual(word, residue) == (3**o * residue + carry) // 2**t,
        'actual(word, residue) == (3 ** o * residue + carry) // 2 ** t',
    )
    require(block_shadow(F(5), 2) == 5, 'block_shadow(F(5), 2) == 5')
    require(actual('110', -5) == -5, "actual('110', -5) == -5")
    require(
        block_shadow(F(19, 11), 3) == F(19, 11),
        'block_shadow(F(19, 11), 3) == F(19, 11)',
    )
    return {
        'real_Phi': -4,
        'initial_parity_mismatch': True,
        'word_prefix': word[:80],
        'blocks_checked': blocks,
        'word_length': t,
        'odd_count': o,
        'denominator_exponent': old_den_exp,
        'last_shadow_in_11_over_4_to_4': True,
        'least_binary_realizer_bits': residue.bit_length(),
        'samples': samples,
    }


def induced_dense_map():
    checked = 0
    for q in range(1, 4097):
        x = 36 * q - 5
        if q % 8 == 0:
            qp = F(9 * q, 8)
            y = actual('110', x)
            require(
                qp.denominator == 1 and y == 36 * qp - 5,
                'qp.denominator == 1 and y == 36 * qp - 5',
            )
            checked += 1
        if q % 16 == 3:
            qp = F(27 * q - 1, 16)
            y = actual('1110', x)
            require(
                qp.denominator == 1 and y == 36 * qp - 5,
                'qp.denominator == 1 and y == 36 * qp - 5',
            )
            checked += 1
    return {
        'original_coordinate': 'x=36q-5',
        'branch_110': 'q -> 9q/8; q=0 mod 8',
        'branch_1110': 'q -> (27q-1)/16; q=3 mod 16',
        'branches_checked': checked,
        'inverse_real_interval': ['0', '1/11'],
        'inverse_overlap': ['1/27', '8/99'],
    }


def balanced_pair_test():
    a, b = (F(8, 115), F(9, 115))
    g8 = lambda z: (128 * z + 8) / 243
    g9 = lambda z: (128 * z + 9) / 243
    require(g8(a) == a and g9(b) == b, 'g8(a) == a and g9(b) == b')
    require(g9(a) <= g8(b), 'g9(a) <= g8(b)')
    for q in range(1, 1025):
        for word, c in (('1101110', 8), ('1110110', 9)):
            if (243 * q - c) % 128 == 0:
                qp = (243 * q - c) // 128
                require(
                    actual(word, 36 * q - 5) == 36 * qp - 5,
                    'actual(word, 36 * q - 5) == 36 * qp - 5',
                )
    p, q = (243, 128)
    s, t = (F(106, 115), F(1, 115))
    require(t > F(1, p) and t > F(1, q), 't > F(1, p) and t > F(1, q)')
    require(
        q * t - 1 <= (p - q) * s <= q - p * t, 'q * t - 1 <= (p - q) * s <= q - p * t'
    )
    require((p - q) * s == 106, '(p - q) * s == 106')
    return {
        'slope': '243/128',
        'inverse_digits': [8, 9],
        'real_interval': [str(a), str(b)],
        'fractional_interval': [str(s), str(s + t)],
        'width': str(t),
        'spread_lower_bound': '1/243',
        'FLP_1_1_width_hypothesis': False,
        'FLP_1_2_partial_decoupling_hypotheses': True,
        'inverse_images_overlap': [str(g9(a)), str(g8(b))],
    }


def periodic_anchor_divisibility():
    fixtures = []
    for p in ('110', '1110', '1101110', '11101101110'):
        t, o, c = affine(p)
        D = 3**o - 2**t
        require(D > 0 and D % 2, 'D > 0 and D % 2')
        for r in (1, 2, 3, 6):
            w = p * r
            tt, oo, cc = affine(w)
            n = -cc * pow(3**oo, -1, 2**tt) % 2**tt
            require(actual(w, n) >= 1, 'actual(w, n) >= 1')
            require((D * n + c) % 2**tt == 0, '(D * n + c) % 2 ** tt == 0')
            require((D * n + c) // 2**tt >= 1, '(D * n + c) // 2 ** tt >= 1')
            if r == 3:
                fixtures.append(
                    {
                        'period': p,
                        'repeat': r,
                        'source': n,
                        'distance_numerator': D * n + c,
                        'divisor': 2**tt,
                    }
                )
    return fixtures


def main() -> int:
    """Run every finite obligation with explicit failure status."""
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    checker.check(
        '160 dense blocks and real/2-adic mismatch', bool(dense_real_counterexample())
    )
    checker.check('induced dense integer branches', bool(induced_dense_map()))
    checker.check(
        'balanced-pair interval and theorem hypotheses', bool(balanced_pair_test())
    )
    checker.check(
        'full repeated-prefix divisibility', bool(periodic_anchor_divisibility())
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
