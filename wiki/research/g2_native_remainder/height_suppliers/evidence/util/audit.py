"""Finite tests of close-shadow, count-change, and both one-run inequalities."""

from fractions import Fraction as Q
from .obligations import require
from .native import source, step, rational_step, deposit, v3
from .selector import selector


def power3(k):
    return Q(3**k) if k >= 0 else Q(1, 3 ** (-k))


def nonzero_guards():
    residues = []
    for p in (-19, -18, -17, -16):
        z = Q(p, 13)
        word = ''
        for _ in range(7):
            word += str(int(z.numerator % 2 == 0))
            z = rational_step(z)
        require(word not in ('1101110', '1110110'), 'exact mathematical obligation')
        residues.append(dict(numerator=p, denominator=13, word=word))
    checked = 0
    for L in range(1, 9):
        for code in range(1 << L):
            bs = [code >> i & 1 for i in range(L)]
            z = -Q(deposit(bs), 243**L - 128**L)
            require(-Q(172, 115) <= z <= -Q(136, 115), 'exact mathematical obligation')
            require(z.denominator not in (1, 13), 'exact mathematical obligation')
            core = z.denominator // (13 if z.denominator % 13 == 0 else 1)
            require(core > 1 and core % 3, 'exact mathematical obligation')
            checked += 1
    return dict(denominator_thirteen_residues=residues, periodic_words_checked=checked)


def audit(bits):
    final = source(bits)
    R = (13 * final - (172 - 36 * bits[0])) // 128
    word = []
    ones = [0]
    x = R
    for _ in range(7 * (len(bits) - 1)):
        b = int(x % 2 == 0)
        word.append(b)
        ones.append(ones[-1] + b)
        x = step(x)
    rows = {N: selector(bits[:N]) for N in range(2, len(bits) + 1)}
    changes = 0
    pairs = 0
    runs = 0
    high_runs = 0
    low_runs = 0
    longest = 0
    constant = Q(468, 115 * 243)
    for N in range(2, len(bits)):
        a, b = (rows[N], rows[N + 1])
        sa, sb = (a['best_height'], b['best_height'])
        A = Q(sa['output_shadow'])
        B = Q(sb['output_shadow'])
        require(v3(A.denominator) <= 5 * (N - 1), 'exact mathematical obligation')
        mu = Q(3 ** a['O'], 2 ** a['T'])
        delta = mu * (A - B)
        require(
            abs(delta) <= constant / power3(a['K']), 'exact mathematical obligation'
        )
        if delta:
            require(
                power3(a['K']) <= Q(4212, 115) * sa['D'] * sb['D'],
                'exact mathematical obligation',
            )
            changes += 1
        pairs += 1
    for N in range(2, len(bits)):
        T = 7 * (N - 1)
        K = 5 * (N - 1) - ones[T]
        for M in range(N + 1, len(bits) + 1):
            U = 7 * (M - 1)
            d = U - T
            if ones[U] - ones[T] != d:
                break
            sn = rows[N]['best_height']
            sm = rows[M]['best_height']
            wn = Q(sn['literal_shadow_at_precision'])
            wm = Q(sm['literal_shadow_at_precision'])
            require(wn and wm, 'exact mathematical obligation')
            h = sm['initial_three_exponent']
            remaining = max(h - ones[T], 0)
            require(
                v3(wm.numerator) >= max(d - remaining, 0),
                'exact mathematical obligation',
            )
            minimum_C = max(sn['H'], sm['H'])
            require(minimum_C <= final, 'exact mathematical obligation')
            for C in sorted({minimum_C, final}):
                J = 0
                while 3**J < 2 * C:
                    J += 1
                f = 0
                while 3 ** (f + 1) <= C:
                    f += 1
                if K < J:
                    require(2 * (M - N) <= J + f, 'exact mathematical obligation')
                    low_runs += 1
                else:
                    prior = Q(2, 3) ** d * wm
                    require(
                        abs(wn - prior) <= constant / power3(K) < Q(1, 2 * C),
                        'exact mathematical obligation',
                    )
                    require(abs(prior) >= Q(1, 2 * C), 'exact mathematical obligation')
                    require(3**d <= 2 * C * C * 2**d, 'exact mathematical obligation')
                    high_runs += 1
            runs += 1
            longest = max(longest, d)
    return dict(
        N=len(bits),
        neighbor_pairs=pairs,
        shadow_changes=changes,
        aligned_one_runs=runs,
        large_K_cases=high_runs,
        small_K_cases=low_runs,
        longest_aligned_run=longest,
    )


def state_identities(rows):
    checked = 0
    for row in rows:
        bits = list(map(int, row['bits']))
        N = len(bits)
        r = row['r']
        z = [r]
        for s in bits:
            z.append(Q(243 * z[-1] + 172 - 36 * s, 128))
        require(
            all((a.denominator == 1 if isinstance(a, Q) else True for a in z)),
            'exact mathematical obligation',
        )
        Z = row['R']
        for _ in range(row['T']):
            Z = step(Z)
        O = row['O']
        K = row['K']
        L = row['best_height']['L']
        j = N - L
        Delta = 243**j * (243**L - 128**L)
        numer = 13 * 3**O * (z[N] - z[j])
        w = Q(Z) - numer / Delta
        require(
            w == Q(row['best_height']['literal_shadow_at_precision']),
            'exact mathematical obligation',
        )
        rem = Q(13 * z[N - 1] - (172 - 36 * bits[-1]), 128)
        B = power3(K) * Z - rem
        tail = -Q(172 - 36 * bits[-1], 115)
        a = (128 ** (N - 1) * tail - deposit(bits[:-1])) / 243 ** (N - 1)
        A = (13 * a - (172 - 36 * bits[0])) / 128
        value = Q(Z) - Q(3**O, 2 ** row['T']) * (row['R'] - A)
        require(
            value == (115 * B - (172 - 36 * bits[-1])) / (115 * power3(K)),
            'exact mathematical obligation',
        )
        checked += 1
    return checked
