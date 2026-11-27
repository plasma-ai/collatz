"""Ordinary integer paths retaining the full rational winding obstruction.

Two repeated source words, arbitrarily large minimum, exact itinerary,
and endpoint matching modulo 3^8*59^2 do not supply ordinary closure.
"""

from audit import need, OUT
from fractions import Fraction as Q
from math import gcd
import json
from pathlib import Path
from phase_rules import carry, decode, evenlift, word


def main():
    r = 119
    bs = tuple((3 - ((i + 1) * 58 // r - i * 58 // r) for i in range(r)))
    w = word(bs)
    K, A = (len(w), sum(w))
    C, D = (carry(w), 2**A - 3**K)
    p = Q(C, D)
    need(
        D > 0 and p.denominator > 1 and p.denominator % 59 and p.denominator % 3,
        'D > 0 and p.denominator > 1 and p.denominator % 59 and p.denominator % 3',
    )
    M = 3**8 * 59**2
    doubled = w + w
    B = 2 ** (2 * A + 1)
    residual = (2 ** (2 * A) - carry(doubled)) * pow(3 ** (2 * K), -1, B) % B
    rational_residue = p.numerator * pow(p.denominator, -1, M) % M
    n = residual + B * ((rational_residue - residual) * pow(B, -1, M) % M)
    n += B * M
    states = [n]
    for a in doubled:
        z = 3 * states[-1] + 1
        need(
            z > 0 and z % 2**a == 0 and (z // 2**a % 2 == 1),
            'z > 0 and z % 2 ** a == 0 and (z // 2 ** a % 2 == 1)',
        )
        states.append(z // 2**a)
    need(
        all((x > 10**100 and x % 2 and x % 3 for x in states)),
        'all((x > 10 ** 100 and x % 2 and x % 3 for x in states))',
    )
    need(states[0] > states[K] > states[2 * K], 'states[0] > states[K] > states[2 * K]')
    need(
        all(((states[i + K] - states[i]) % M == 0 for i in range(K + 1))),
        'all(((states[i + K] - states[i]) % M == 0 for i in range(K + 1)))',
    )
    need(
        2**A * (states[K] - states[0]) == C - D * states[0],
        '2 ** A * (states[K] - states[0]) == C - D * states[0]',
    )
    need(C - D * states[0] != 0, 'C - D * states[0] != 0')
    count = dict(
        windows=r,
        ordinary_endpoint_pairs=0,
        three_free_pairs=0,
        decoded_windows=0,
        descends_every_initial_tile=0,
    )
    records = []
    for i in range(r):
        at = 6 * i
        j = evenlift(-35 * states[at])
        need(evenlift(-35 * states[at + K]) == j, 'evenlift(-35 * states[at + K]) == j')
        y = (35 * states[at] + j) // 59
        yp = (35 * states[at + K] + j) // 59
        need((35 * states[at] + j) % 59 == 0, '(35 * states[at] + j) % 59 == 0')
        need((35 * states[at + K] + j) % 59 == 0, '(35 * states[at + K] + j) % 59 == 0')
        need(
            y > 0 and yp > 0 and y % 2 and yp % 2,
            'y > 0 and yp > 0 and y % 2 and yp % 2',
        )
        count['ordinary_endpoint_pairs'] += 1
        count['three_free_pairs'] += bool(y % 3 and yp % 3)
        target_carry = 2**A * yp - 3**K * y
        t = decode(target_carry, K, A)
        need(t is None, 't is None')
        count['decoded_windows'] += t is not None
        desc = y < min(states[at : at + 6])
        need(desc, 'desc')
        count['descends_every_initial_tile'] += desc
        rotated = w[at:] + w[:at]
        need(
            target_carry == (35 * carry(rotated) + D * j) // 59,
            'target_carry == (35 * carry(rotated) + D * j) // 59',
        )
        records.append(
            dict(
                phase=i,
                j=j,
                carry=target_carry,
                decoded=False,
                three_free=bool(y % 3 and yp % 3),
            )
        )
    out = dict(
        bs=bs,
        K=K,
        A=A,
        D=D,
        C=C,
        modulus=M,
        dyadic_modulus=B,
        source_start=n,
        midpoint=states[K],
        endpoint=states[2 * K],
        minimum=min(states),
        minimum_digits=len(str(min(states))),
        full_closure_residual=C - D * n,
        counts=count,
        windows=records,
    )
    (OUT / 'integer_lift.json').write_text(json.dumps(out, indent=2) + '\n')
    print(
        json.dumps(
            dict(
                K=K,
                A=A,
                total_rows=2 * K,
                modulus=M,
                minimum_digits=out['minimum_digits'],
                counts=count,
            ),
            indent=2,
        )
    )


if __name__ == '__main__':
    main()
