"""Exact first tests of the solenoid repair; no measure rigidity is assumed."""

from .checks import require
import itertools
import json
from fractions import Fraction as F
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'output'


def code(word, p, q):
    return -F(p - q, p) * sum((e * F(q, p) ** i for i, e in enumerate(word)))


def real_representative(x):
    return x + -x.numerator // x.denominator


def first_failure(x, p, q, cap=40):
    for k in range(cap):
        r = x.numerator * pow(x.denominator, -1, q) % q
        if r not in (0, q - 1):
            return (k, r)
        e = int(r == q - 1)
        x = (p * x + (p - q) * e) / q
        require(x.denominator % q != 0, 'x.denominator % q != 0')
    return None


def main():
    rows = []
    for p, q in [(9, 8), (243, 128), (2187, 2048)]:
        for L in range(1, 7):
            Q = q**L
            residues = set()
            for word in itertools.product([0, 1], repeat=L):
                x = code(word, p, q)
                require(
                    F(p, q) * x + F((p - q) * word[0], q) == code(word[1:], p, q),
                    'F(p, q) * x + F((p - q) * word[0], q) == code(word[1:], p, q)',
                )
                residues.add(x.numerator * pow(x.denominator, -1, Q) % Q)
            require(len(residues) == 2**L, 'len(residues) == 2 ** L')
        failures = {}
        for factor in [p, q]:
            for L in range(1, 7):
                for word in itertools.product([0, 1], repeat=L):
                    x = code(word, p, q)
                    z = real_representative(factor * x)
                    bad = first_failure(z, p, q)
                    if bad is not None:
                        failures[str(factor)] = dict(
                            word=''.join(map(str, word)),
                            coded_rational=str(x),
                            translated_image=str(z),
                            failure_step=bad[0],
                            forbidden_residue=bad[1],
                        )
                        break
                if str(factor) in failures:
                    break
            require(str(factor) in failures, 'str(factor) in failures')
        a = q.bit_length() - 1
        require(q == 2**a, 'q == 2 ** a')
        v = 0
        b = a
        while b % 3 == 0:
            b //= 3
            v += 1
        for N in [3, 4, 5, 6, 7, 8]:
            modulus = 3**N
            order = 2 * 3 ** (N - 1 - v)
            require(pow(q, order, modulus) == 1, 'pow(q, order, modulus) == 1')
            require(
                pow(q, order // 2, modulus) != 1, 'pow(q, order // 2, modulus) != 1'
            )
            if order % 3 == 0:
                require(
                    pow(q, order // 3, modulus) != 1, 'pow(q, order // 3, modulus) != 1'
                )
            residues = {pow(q, j, modulus) for j in range(order)}
            h = 3 ** (v + 1)
            allowed = {k for k in range(modulus) if k % h in (1, h - 1)}
            require(residues == allowed, 'residues == allowed')
        rows.append(
            dict(
                p=p,
                q=q,
                cylinder_counts='2^L for 1<=L<=6',
                separate_invariance_counterexamples=failures,
                q_power_index=3**v,
                fixed_congruence_modulus=3 ** (v + 1),
            )
        )
    (OUT / 'solenoid_checks.json').write_text(json.dumps(rows, indent=2) + '\n')
    print(json.dumps(rows, indent=2))


if __name__ == '__main__':
    main()
