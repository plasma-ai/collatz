"""First test of enlarged donor capture beyond the cofactor window.

A positive result is an exact affine S certificate, transported through
ordinary donor prefixes. A cap miss is censored, not a counterexample to FDM.
"""

from common import require, OUTPUT, ASSETS
import json
from gmpy2 import mpz, powmod
from windows import move, shifted, validate_shift

HERE = OUTPUT
PURE = json.loads((ASSETS / 'pure_donors.json').read_text())


def first(h, cap, eight_only=False):
    H = h + 2
    mod = mpz(1) << cap + 2
    A = powmod(9, mpz(1) << h, mod << h + 3) - 1 >> h + 3
    z0 = (powmod(3, H, mod) * A - 1) % mod
    row = shifted(H)
    validate_shift(H, row)
    relatives = [(p['e'], 0, 'pure') for p in PURE if p['e'] + p['s'] <= H]
    relatives.append((row['e'], row['delta'], 'translated'))
    if eight_only:
        relatives = [
            (e, d, label)
            for e, d, label in relatives
            if d == 0 and e in [1, 2, 3, 4, 6, 7, 9, 10]
        ]
    states = []
    for e, d, label in relatives:
        u = (powmod(3, H - e, mod) * A - 1 + d) % mod
        states.append([u, 0, 0, mpz(0), e, 3**e * (1 - d) - 1, d, label])
    z, zp, za, zc = (z0, 0, 0, mpz(0))
    p3, two = (mpz(1), mpz(1))
    for t in range(cap):
        olda = za
        z, zp, za, zc = move(z, zp, za, zc, two)
        if za != olda:
            p3 *= 3
        mod >>= 1
        z %= mod
        for i, (u, up, ua, uc, e, d0, d, label) in enumerate(states):
            u, up, ua, uc = move(u, up, ua, uc, two)
            u %= mod
            states[i][:4] = (u, up, ua, uc)
            if up == zp == 0 and ua == za + e and (uc == p3 * d0 + zc):
                if h <= 18:
                    exactA = mpz(9) ** (1 << h) - 1 >> h + 3
                    xx = mpz(3) ** H * exactA - 1
                    yy = mpz(3) ** (H - e) * exactA - 1 + d
                    xp = yp = xa = ya = 0
                    xc = yc = mpz(0)
                    tw = mpz(1)
                    for _ in range(t + 1):
                        xx, xp, xa, xc = move(xx, xp, xa, xc, tw)
                        yy, yp, ya, yc = move(yy, yp, ya, yc, tw)
                        tw <<= 1
                    require(xx == yy and xp == yp == 0, 'xx == yy and xp == yp == 0')
                return dict(t=t + 1, e=e, delta=d, family=label)
        two <<= 1
    return None


if __name__ == '__main__':
    for x in range(-200, 200):
        for phase in [0, 1]:
            y = 3 * x + 3 - phase
            xx, pp, _, _ = move(x, phase, 0, 0, 1)
            yy = (y + 1) // 2 if y & 1 else 3 * y // 2
            require(yy == 3 * xx + 3 - pp, 'yy == 3 * xx + 3 - pp')
    print('exact two-phase conjugacy checked at all x=-200..199', flush=True)
    rows = []
    for h in range(6, 65, 2):
        cap = min(3 * (1 << h), 16 * h * h + 128)
        answer = first(h, cap)
        row = dict(h=h, cap=cap, answer=answer)
        rows.append(row)
        print(json.dumps(row), flush=True)
    (HERE / 'full_digits.json').write_text(json.dumps(rows, indent=2) + '\n')

    require(
        len(rows) == 30 and all(row['answer'] is not None for row in rows),
        'all even h=6..64',
    )
