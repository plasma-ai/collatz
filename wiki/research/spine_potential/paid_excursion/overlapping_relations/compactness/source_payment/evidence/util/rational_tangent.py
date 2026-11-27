"""Native rational tangent control, with an ordinary positive lift kept separate."""

from fractions import Fraction as F
import sys

sys.set_int_max_str_digits(0)
from source_geometry import bank, need
from source_mass import make


def literal(m, N, word):
    x = m
    p = 1
    c = 0
    states = [x]
    lams = [F(1)]
    cs = [0]
    for n in range(N):
        e = x.numerator % 2
        need(
            x.denominator % 2 == 1 and e == word[n],
            'actual rational/ordinary native parity',
        )
        x = (3 * x + 1) / 2 if e else x / 2
        p *= 3 if e else 1
        c = c * 3 if e else c + (1 << n)
        need(
            p * (m + 1) + c == (1 << (n + 1)) * (x + 1),
            'full same-source residue identity',
        )
        lam = F(p, 1 << (n + 1))
        need(lam >= 1, 'complete live bank')
        states.append(x)
        lams.append(lam)
        cs.append(c)
    P = [F(c, lam * (1 << n)) for n, (c, lam) in enumerate(zip(cs, lams))]
    t0 = P[-1] + 1
    offs = [lam * (t0 - v) for lam, v in zip(lams, P)]
    B = max(offs) + 1
    U = min(v + B / lam for v, lam in zip(P, lams))
    LL = P[-1]
    need(LL < t0 < U, 'both complete initial endpoints paid')
    cylinder = []
    upper = B
    for n, (x, lam, c, lower) in enumerate(zip(states, lams, cs, P)):
        upper = min(upper, lower + B / lam)
        cylinder.append(
            dict(
                n=n,
                p=str(lam * (1 << n)),
                c=str(c),
                x=str(x),
                L=str(lower),
                U=str(upper),
                offset=str(offs[n]),
            )
        )
    return dict(
        m=str(m),
        N=N,
        states=[str(x) for x in states],
        parity_word=''.join(map(str, word)),
        all_distinct=len(set(states)) == len(states),
        L=str(LL),
        U=str(U),
        B=str(B),
        t0=str(t0),
        Gamma=str(m + 1 + t0),
        terminal_offset=str(offs[-1]),
        terminal=str(states[-1]),
        cylinder=cylinder,
    )


def run():
    N = 252
    m0 = F(2531, 1053)
    eps = F(1 << N, (1 << (2 * N)) + 1)
    word = [1] * 4 + ([1] * 5 + [0] * 3) * 31
    need(len(word) == N, 'whole coasting record')
    fixed = literal(m0, N, word)
    near = literal(m0 + eps, N, word)
    need(near['all_distinct'], 'rational perturbation has no repeated finite states')
    k = (-2531 * pow(1 << N, -1, 1053)) % 1053
    mint = (2531 + (1 << N) * k) // 1053
    need(
        mint > 0 and F(mint) - m0 == F((1 << N) * k, 1053),
        'actual ordinary lift separation',
    )
    integer = literal(F(mint), N, word)
    need(integer['all_distinct'], 'ordinary lift finite states distinct')
    excluded = [bank(mint, 3, K) for K in range(3)]
    need(
        all(not z['feasible'] and z['rank'] == z['K'] + 1 for z in excluded),
        'all widths below three source-infeasible with full column rank',
    )
    smallest = bank(mint, 3, 3, save=True)
    need(F(smallest['constant_reserve']) > 0, 'all feasible widths start at K3')
    x = mint
    p = 1
    sigma = None
    for n in range(1, N + 5):
        odd = x % 2
        x = (3 * x + 1) // 2 if odd else x // 2
        p *= 3 if odd else 1
        if p < (1 << n):
            sigma = n
            break
    need(sigma == 253, 'first actual dip fixes all legal live widths K<=60')
    small = bank(mint, 3, 6, save=True)
    need(
        F(small['root']) == m0 and F(small['floor']) == 0,
        'complete source profile has native rational positive root',
    )
    aa = F(small['constant_reserve'])
    rationalE = 1 / (aa * eps * eps)
    need(
        0 < aa < 2 and rationalE > 1 / (2 * eps * eps),
        'full rational energy unbounded by epsilon',
    )
    wide = bank(mint, 3, 60, save=True)
    need(
        F(wide['root']) == m0 and F(wide['floor']) == 0,
        'same source root survives full live widening',
    )
    need(
        F(wide['constant_reserve']) < 2,
        'even complete widening cannot pay the tiny rational displacement',
    )
    mass = make(mint, 3, 6)
    need(
        F(mass['source_reserve']) == F(small['reserve']),
        'ordinary full-minor source reserve matches',
    )
    result = dict(
        N=N,
        ordinary_sigma=sigma,
        excluded_widths=excluded,
        smallest_feasible_profile=smallest,
        fixed_rational_cycle=fixed,
        distinct_rational_perturbation=near,
        ordinary_integer_lift=integer,
        epsilon=str(eps),
        lift_k=k,
        ordinary_separation=str(F(mint) - m0),
        narrow_profile=small,
        wide_profile=wide,
        rational_energy=str(rationalE),
        ordinary_full_source_mass=mass,
    )
    return result
