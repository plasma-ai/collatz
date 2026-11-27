"""Exact guards, endpoint clocks, compatible exits and real-tail identities."""

from collections import defaultdict
from fractions import Fraction as F
from .common import require
from .core import N0, PERIOD, RET, T, code_map, pi, Q, rank, v2, v3, word
from .certificates import constructor_target

C = F(152597, 6561)


def ap(p):
    return F(3 ** (7 * p + 8), 2 ** (11 * p + 14))


def original(code, final, precision, lift=0):
    ell, modulus = constructor_target(code, final, precision)
    return N0 + PERIOD * (ell + lift * modulus)


def replay(n, code):
    m = (3 * n + 11) // 4
    U, _, _, z = word(n, 53)
    V, _, _, x = word(m, 51)
    require(x == z + 6, 'x == z + 6')
    ranks = [rank(n)]
    y = n
    for _ in U:
        y = T(y)
        ranks.append(rank(y))
    for letter in code:
        s = RET[letter]
        require(z % s['mod'] == s['r'], "z % s['mod'] == s['r']")
        wu, _, _, z = word(z, len(s['U']))
        wv, _, _, x = word(x, len(s['V']))
        require((wu, wv) == (s['U'], s['V']), "(wu, wv) == (s['U'], s['V'])")
        require(
            x == (z if letter == 'E' else z + 6), "x == (z if letter == 'E' else z + 6)"
        )
        for _ in s['U']:
            y = T(y)
            ranks.append(rank(y))
        require(y == z, 'y == z')
        U += wu
        V += wv
    return dict(
        n=n,
        m=m,
        z=z,
        x=x,
        source_clock=len(U),
        companion_clock=len(V),
        minimum_rank=min(ranks),
        ranks=ranks,
    )


def rounded_threshold():
    block = [13] + [14] * 15
    multiplier = F(3**1689, 2**2677)
    require(multiplier > 1, 'multiplier > 1')
    require(F(223, 16) < F(697, 50), 'F(223, 16) < F(697, 50)')
    product = F(1)
    for p in block:
        product *= ap(p)
        require(product >= ap(13), 'product >= ap(13)')
    require(product == multiplier, 'product == multiplier')
    require(16 * ap(13) * F(59049, 524288) > 1, '16 * ap(13) * F(59049, 524288) > 1')
    require(
        16 * ap(13) * F(3**15, 2**25) * F(9, 32) > 1,
        '16 * ap(13) * F(3 ** 15, 2 ** 25) * F(9, 32) > 1',
    )
    require(16 * ap(13) * F(81, 512) > 1, '16 * ap(13) * F(81, 512) > 1')
    cases = []
    for copies in (1, 2, 4):
        code = ''.join(('D' + 'P' * p for p in block * copies))
        n = original(code, 3075, 15)
        row = replay(n, code + 'E')
        require(row['minimum_rank'] == n + 1, "row['minimum_rank'] == n + 1")
        cases.append(
            dict(copies=copies, n_bits=n.bit_length(), source_clock=row['source_clock'])
        )
    r, S = (16 * 1081, 223 * 1081)
    require(S < F(697, 50) * r - F(216, 5), 'S < F(697, 50) * r - F(216, 5)')
    return dict(
        period_multiplier=str(multiplier),
        mean=str(F(223, 16)),
        counterexample_groups=r,
        counterexample_P_count=S,
        claimed_lower_bound=str(F(697, 50) * r - F(216, 5)),
        positive_original_samples=cases,
    )


def even_terminal():
    code = 'D' + 'P' * 14 + 'E'
    prefix = word(N0, 53)[0]
    U = prefix + ''.join((RET[c]['U'] for c in code))
    a = b = 0
    for t, char in enumerate(U):
        if char == 'O':
            a += 1
            b = 3 * b + 2**t
    L = len(U)
    modulus = 3 ** (a + 1)
    rows = []
    for K in (256, 512):
        h = b * pow(2, -(L + K), modulus) % modulus
        if h % 2 == 0:
            h += modulus
        require(h > 0 and h % 2, 'h > 0 and h % 2')
        y = 2**K * h
        n, rem = divmod(2**L * y - b, 3**a)
        require(
            rem == 0 and n >= N0 and ((n - N0) % PERIOD == 0),
            'rem == 0 and n >= N0 and ((n - N0) % PERIOD == 0)',
        )
        row = replay(n, code)
        require(row['z'] == y == row['x'], "row['z'] == y == row['x']")
        require(row['ranks'][-1] < n + 1, "row['ranks'][-1] < n + 1")
        require(min(row['ranks'][:-1]) == n + 1, "min(row['ranks'][:-1]) == n + 1")
        clocks = []
        for source in (n, (3 * n + 11) // 4):
            state, q = (pi(source), 0)
            while state != pi(y) and q < 100:
                state, q = (Q(*state), q + 1)
            require(state == pi(y), 'state == pi(y)')
            clocks.append(q)
        require(clocks == [52, 45], 'clocks == [52, 45]')
        rows.append(
            dict(
                K=K,
                n=str(n),
                h=str(h),
                n_bits=n.bit_length(),
                source_clock=L,
                companion_clock=L - 2,
                first_descent=L,
                quotient_target=list(pi(y)),
                quotient_clocks=clocks,
                total_Q_cost=sum(clocks),
            )
        )
    return rows


def guard_and_exit_checks():
    rows = {}
    for name, spec in RET.items():
        actual = []
        for z in range(1, 2**15, 2):
            U, _, _, y = word(z, len(spec['U']))
            V, _, _, x = word(z + 6, len(spec['V']))
            if U == spec['U'] and V == spec['V']:
                if name == 'E' and x == y or (name != 'E' and x == y + 6 and y % 2):
                    actual.append(z)
        expected = [z for z in range(1, 2**15, 2) if z % spec['mod'] == spec['r']]
        require(actual == expected, 'actual == expected')
        rows[name] = len(actual)
    for z in range(1, 2**17, 2):
        nu = v2(z + 61)
        w = z + 61 >> nu
        got = (
            'P'
            if nu >= 12
            else 'D'
            if nu == 2 and w % 8192 == 4619
            else 'E'
            if nu == 6 and w % 256 == 49
            else None
        )
        expected = next(
            (r for r, spec in RET.items() if z % spec['mod'] == spec['r']), None
        )
        require(got == expected, 'got == expected')
    realizations = []
    for code in ('D', 'DP', 'DPD', 'DPPD', 'DP' * 3):
        for target in (-1, -5, -7, -17, 1, 9):
            for K in (15, 31, 63):
                n = original(code, target, K)
                row = replay(n, code)
                require(
                    row['z'] % 2**K == target % 2**K,
                    "row['z'] % 2 ** K == target % 2 ** K",
                )
                require(
                    all((row['z'] % s['mod'] != s['r'] for s in RET.values())),
                    "all((row['z'] % s['mod'] != s['r'] for s in RET.values()))",
                )
                realizations.append((code, target, K, n.bit_length()))
    return dict(
        joint_guard_counts=rows,
        exit_law_states=2**16,
        exit_realizations=len(realizations),
    )


def automaton(depth=18):
    states = {(0, F(6)): 1}
    absorbed = 0
    rows = []
    for t in range(depth):
        following = defaultdict(int)
        new = 0
        bits = (1,) if t == 0 else (0, 1)
        absorbed *= len(bits)
        for (delta, kappa), weight in states.items():
            require(kappa.denominator % 2, 'kappa.denominator % 2')
            for source_bit in bits:
                comp_bit = (source_bit + kappa.numerator) % 2
                dd = delta + comp_bit - source_bit
                kk = (3**comp_bit * kappa + comp_bit - F(3) ** dd * source_bit) / 2
                if dd == 0 and kk == 0:
                    new += weight
                else:
                    following[dd, kk] += weight
        absorbed += new
        states = following
        total = 2**t
        require(
            sum(states.values()) + absorbed == total,
            'sum(states.values()) + absorbed == total',
        )
        rows.append(
            dict(
                clock=t + 1,
                states=len(states),
                first_passage_numerator=new,
                denominator=total,
                cumulative_numerator=absorbed,
            )
        )
    delta, kappa, source_bit, comp_bit = (0, F(1), 0, 1)
    dd = delta + comp_bit - source_bit
    kk = (3**comp_bit * kappa + comp_bit - F(3) ** dd * source_bit) / 2
    require((dd, kk) == (1, 2), '(dd, kk) == (1, 2)')
    return dict(
        rows=rows,
        antiphase_escape=dict(
            A=2, B=3, nextA=T(2), nextB=T(3), next_delta=dd, next_kappa=str(kk)
        ),
    )


def mahler_tests():
    bound = C * ap(14) / (ap(14) - 1)
    require(bound - C > 1, 'bound - C > 1')
    ratio = F(2187, 2048)
    require(bound > ratio * C, 'bound > ratio * C')
    require(C + bound / ap(14) == bound, 'C + bound / ap(14) == bound')
    rows = []
    for ps in ([14] * 5, [14, 15] * 5, [14, 20, 15, 40] * 4):
        code = ''.join(('D' + 'P' * p for p in ps))
        n = original(code, 3075, 15)
        z = word(n, 53)[3]
        u = F(z + 61, 4)
        us, As = ([u], [F(1)])
        for p in ps:
            u = ap(p) * (u + C)
            require(u.denominator == 1, 'u.denominator == 1')
            us.append(u)
            As.append(As[-1] * ap(p))
        for tail in (14, 15, 40):
            es = [None] * (len(ps) + 1)
            es[-1] = C * ap(tail) / (ap(tail) - 1)
            for i in reversed(range(len(ps))):
                es[i] = C + es[i + 1] / ap(ps[i])
            gamma = us[0] + es[0]
            frac = []
            for i in range(len(us)):
                require(
                    gamma * As[i] == us[i] + es[i], 'gamma * As[i] == us[i] + es[i]'
                )
                require(C < es[i] <= bound, 'C < es[i] <= bound')
                frac.append(es[i] % 1)
            for i, p in enumerate(ps):
                require(
                    2 ** (11 * p + 14) * us[i + 1] - 3 ** (7 * p + 8) * us[i]
                    == 152597 * 3 ** (7 * p),
                    '2 ** (11 * p + 14) * us[i + 1] - 3 ** (7 * p + 8) * us[i] == 152597 * 3 ** (7 * p)',
                )
            rows.append(
                dict(
                    ps=ps,
                    tail=tail,
                    seed_bits=n.bit_length(),
                    fractional_min=str(min(frac)),
                    fractional_max=str(max(frac)),
                    spread=str(max(frac) - min(frac)),
                )
            )
    return dict(
        tail_lower=str(C),
        tail_upper=str(bound),
        interval_width=str(bound - C),
        cases=rows,
        exact_IFS_overlap=True,
        conclusion='Carry box is an identity; the exact real tail set (C,B] covers the whole circle.',
    )


def coupled_climbs_and_descent():
    require(v3(8479 + 2048) == 1, 'v3(8479 + 2048) == 1')
    require(v3(11185 + 16384) == 0, 'v3(11185 + 16384) == 0')
    examples = []
    for code in ('DP', 'DPD', 'DPDPDP'):
        for K in (15, 40, 80):
            n = original(code, 2**K - 1, K + 1)
            row = replay(n, code)
            z = row['z']
            require(v2(z + 1) == K, 'v2(z + 1) == K')
            s = v3(z + 1)
            require(
                s == (1 if code[-1] == 'P' else 0), "s == (1 if code[-1] == 'P' else 0)"
            )
            h = (z + 1) // 2**K
            state = pi(z)
            require(state == (K + s, h // 3**s), 'state == (K + s, h // 3 ** s)')
            source, comp = (z, z + 6)
            src, dst = ([], [])
            for t in range(K):
                require(pi(source) == state, 'pi(source) == state')
                src.append(source)
                dst.append(comp)
                if t >= 4:
                    if t % 2 == 0:
                        require(
                            comp == 3 ** ((t - 2) // 2) * 2 ** (K - t) * h + 1,
                            'comp == 3 ** ((t - 2) // 2) * 2 ** (K - t) * h + 1',
                        )
                    else:
                        require(
                            comp == 3 ** ((t - 1) // 2) * 2 ** (K - t) * h + 2,
                            'comp == 3 ** ((t - 1) // 2) * 2 ** (K - t) * h + 2',
                        )
                source, comp = (T(source), T(comp))
            require(not set(src).intersection(dst), 'not set(src).intersection(dst)')
            examples.append(
                dict(
                    code=code,
                    K=K,
                    n=str(n),
                    z=str(z),
                    s=s,
                    rank=str(rank(z)),
                    rank_ratio=str(F(rank(z), n + 1)),
                    already_below_original=rank(z) < n + 1,
                )
            )
    lam = ap(13)
    alpha = F(3**36, 2**53)
    z0 = F(3**36 * N0 + 699598486275416597, 2**53)
    require(z0.denominator == 1, 'z0.denominator == 1')
    require((z0 + 61) / (N0 + 1) < F(50, 3), '(z0 + 61) / (N0 + 1) < F(50, 3)')
    require(alpha < F(50, 3), 'alpha < F(50, 3)')
    require(
        lam * (61 + 4 * C) - 61 <= 1406 * (1 - lam),
        'lam * (61 + 4 * C) - 61 <= 1406 * (1 - lam)',
    )
    require(lam**46 * alpha < 1, 'lam ** 46 * alpha < 1')
    require(
        lam**46 * (z0 - 1406) + 1407 < N0 + 1, 'lam ** 46 * (z0 - 1406) + 1407 < N0 + 1'
    )
    require(lam**48 * alpha < F(8, 9), 'lam ** 48 * alpha < F(8, 9)')
    require(
        lam**48 * (z0 - 1406) + 1407 < F(8, 9) * (N0 + 1),
        'lam ** 48 * (z0 - 1406) + 1407 < F(8, 9) * (N0 + 1)',
    )
    return dict(
        climb_examples=examples,
        exact_46_group_descent=True,
        exact_48_group_8_over_9_descent=True,
    )


def shadow_crt():
    rows = []
    for p, q in ((14, 14), (14, 15), (15, 14), (14, 40), (40, 14), (20, 40)):
        code = 'D' + 'P' * p + 'D' + 'P' * q + 'D'
        n = original(code, 3075, 15)
        row = replay(n, 'D' + 'P' * p)
        u = (row['z'] + 61) // 4
        modulus = 2 ** (27 + 11 * q)
        residue = (
            (2 ** (14 + 11 * q) * 4619 * pow(3, -7 * q, modulus) - 152597)
            * pow(6561, -1, modulus)
            % modulus
        )
        ternary = 3 ** (7 * p)
        least = ternary * (residue * pow(ternary, -1, modulus) % modulus)
        require(least > 0, 'least > 0')
        require(
            u % ternary == 0 and u % modulus == residue,
            'u % ternary == 0 and u % modulus == residue',
        )
        require(u >= least, 'u >= least')
        final = ap(q) * (u + C)
        require(
            final.denominator == 1 and int(final) % 8192 == 4619,
            'final.denominator == 1 and int(final) % 8192 == 4619',
        )
        rows.append(
            dict(
                p=p,
                q=q,
                source_bits=n.bit_length(),
                least_CRT_bits=least.bit_length(),
                actual_u_bits=u.bit_length(),
                least_over_actual=str(F(least, u)),
            )
        )
    return dict(
        cases=rows,
        all_compatible=True,
        scope='No contradiction to positive finite realizations; no all-length cost bound inferred.',
    )


def controls():

    def native_burst(x, a, c):
        for _ in range(100):
            require(x % 2, 'x % 2')
            x = (a * x + c) // 2
            if x % 2 == 0:
                while x % 2 == 0:
                    x //= 2
                return x
        raise ValueError('The tested burst did not finish')

    rows = []
    for a, c, cycle in (
        (3, -1, [5]),
        (3, -1, [17, 41]),
        (5, 1, [13]),
        (5, 1, [17, 27]),
    ):
        for i, x in enumerate(cycle):
            require(
                native_burst(x, a, c) == cycle[(i + 1) % len(cycle)],
                'native_burst(x, a, c) == cycle[(i + 1) % len(cycle)]',
            )
        for N in (16, 32):
            count = defaultdict(int)
            x = cycle[0]
            for _ in range(N):
                count[x] += 1
                x = native_burst(x, a, c)
            energy = sum((v * v for v in count.values()))
            require(energy * len(cycle) >= N * N, 'energy * len(cycle) >= N * N')
            rows.append(dict(a=a, c=c, cycle=cycle, N=N, energy=energy))
    for start, expected in ((61, RET['P']['U']), (55, RET['P']['V'])):
        x, chars = (start, '')
        for _ in range(11):
            chars += 'O' if x % 2 else 'E'
            x = (3 * x - 1) // 2 if x % 2 else x // 2
        require(x == start and chars == expected, 'x == start and chars == expected')
    return dict(cycles=rows, negated_P_cycle=True)


def run_suite():
    out = dict(
        guards=guard_and_exit_checks(),
        rounded_threshold=rounded_threshold(),
        enlarged_E_scope=even_terminal(),
        automaton=automaton(),
        mahler=mahler_tests(),
        coupled_climbs=coupled_climbs_and_descent(),
        shadow_crt=shadow_crt(),
        controls=controls(),
    )
    return out
