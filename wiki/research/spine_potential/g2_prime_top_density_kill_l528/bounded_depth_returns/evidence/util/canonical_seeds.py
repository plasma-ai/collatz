"""Canonical seed quotients and exactly specified formal source checks."""
from itertools import product
from .return_minors import Tape, excursion_word
from .arithmetic import seed, step, carry
from .checks import require

def residue_checks():
    count = 0
    for length in range(1, 11):
        for w in product((0, 1), repeat=length):
            for a, b in ((3, 1), (3, -1), (5, 1)):
                mod = a ** sum(w)
                C = carry(w, a)
                R = seed(w, a, b)
                x = R
                for bit in w:
                    require(x % 2 == bit, 'x % 2 == bit')
                    x = step(x, a, b)
                rho = b * C * pow(1 << length, -1, mod) % mod if mod > 1 else 0
                require(x == rho, 'x == rho')
                require(0 <= x < mod, '0 <= x < mod')
                for k in (-1, 1, 7):
                    y = R + k * (1 << length)
                    n = y
                    for bit in w:
                        require(y % 2 == bit, 'y % 2 == bit')
                        y = step(y, a, b)
                    require(y // mod == n // (1 << length) == k, 'y // mod == n // (1 << length) == k')
                    require(y == rho + k * mod, 'y == rho + k * mod')
                for bit in (0, 1):
                    lifted = seed(w + (bit,), a, b)
                    require((lifted - R) // (1 << length) == bit ^ rho % 2, '(lifted - R) // (1 << length) == bit ^ rho % 2')
                count += 1
    return count

def lattice_countermodels():
    rows = []
    for T in (8, 16, 32, 64):
        R = (1 << T) - 1
        require(R * R > 1 << T, 'R * R > 1 << T')
        require((R + 1) % (1 << T) == 0, '(R + 1) % (1 << T) == 0')
        rows.append(dict(T=T, R=R, pair=[1, 1], norm_squared=2))
        R = pow(3, -1, 1 << T)
        require((3 * R - 1) % (1 << T) == 0, '(3 * R - 1) % (1 << T) == 0')
        rows.append(dict(T=T, R=R, pair=[3, -1], norm_squared=10))
    return rows

def excursion_checks():
    w, anchors = excursion_word(4096)
    t = Tape(w + [0] * 20)
    for pos, k in anchors[:-1]:
        require(t.depth[pos] == 2, 't.depth[pos] == 2')
        require(all((3 * t.depth[pos + u] - 2 * u <= 6 for u in range(len(w) - pos))), 'all((3 * t.depth[pos + u] - 2 * u <= 6 for u in range(len(w) - pos)))')
        L = 4 * k + 1
        stage = w[pos:pos + L]
        require(sum(stage) == 3 * k, 'sum(stage) == 3 * k')
        require((1 << L) * 27 ** k == 2 * 16 ** k * 3 ** sum(stage), '(1 << L) * 27 ** k == 2 * 16 ** k * 3 ** sum(stage)')
    return dict(anchors=len(anchors) - 1, max_depth=max(t.depth), last_checked=anchors[-2])

def critical_word_check():
    O, p3, w = (0, 1, [])
    for t in range(1, 4097):
        prev = O
        while p3 < 1 << t:
            O += 1
            p3 *= 3
        w.append(O - prev)
        require(w[-1] in (0, 1), 'w[-1] in (0, 1)')
        require(1 << t <= p3 < 3 * (1 << t), '1 << t <= p3 < 3 * (1 << t)')
    require(all((w[i:i + 2] != [0, 0] for i in range(len(w) - 1))), 'all((w[i:i + 2] != [0, 0] for i in range(len(w) - 1)))')
    require(all((w[i:i + 3] != [1, 1, 1] for i in range(len(w) - 2))), 'all((w[i:i + 3] != [1, 1, 1] for i in range(len(w) - 2)))')
    return dict(length=len(w), odd_count=sum(w), even_count=len(w) - sum(w), multiplier_interval=[1, 3], seed_sum_lower_bound='2048/6', even_deposit_lower_bound='1365/3', cutoff_margin_3=[27, 32], failed_margin_5=[125, 32])
