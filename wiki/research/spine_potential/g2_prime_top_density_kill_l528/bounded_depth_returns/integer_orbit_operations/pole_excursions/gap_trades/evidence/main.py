"""Exact author evidence for L8407--L8409 and the density counterfamily.

Run from the repository root with uv run --no-sync python <this file>,
or with python -O in the same command. Only assets/fixtures.json is read.
Uses tools.Checker and exact integer/Fraction arithmetic; writes no files.
Full default and --quick have identical coverage. Checks literal gap trades,
complete convergent fixture orbits, independent direct and valuation-based
donor enumeration, the two expanding eventual-tail words, all cycle factors
within exact valuation budgets, a finite avoidance-automaton potential,
positive density completions, and rational-phase/sign/multiplier controls.
Expected runtime: under two minutes; below 1 GiB. Universal statements rely
on the written proofs, not these finite samples. No DIV supplier is tested.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from math import lcm
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)


def need(ok: bool, label: str) -> None:
    """Record an obligation without relying on Python assertions."""
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def step(x: int, q: int = 3, c: int = 1) -> int:
    """Apply one literal shortcut step with the specified odd branch."""
    return (q * x + c) // 2 if x & 1 else x // 2


def vp(x: int, q: int) -> int:
    """Compute the valuation of a nonzero integer."""
    need(x != 0, 'valuation input nonzero')
    a = 0
    while x % q == 0:
        x //= q
        a += 1
    return a


def carry(word: str, q: int = 3) -> int:
    """Compute the affine carry directly from a finite binary word."""
    result = 0
    for j, b in enumerate(word):
        if b == '1':
            result = q * result + (1 << j)
    return result


def gain(word: str, q: int = 3) -> F:
    """Return the exact multiplicative gain of a word."""
    return F(q ** word.count('1'), 1 << len(word))


def replay(n: int, word: str, q: int = 3, c: int = 1) -> int:
    """Check every positive parity while replaying a retained word."""
    x = n
    for b in word:
        need(x > 0 and x % 2 == int(b), 'literal positive forward parity')
        x = step(x, q, c)
    return x


def inverse(x: int, word: str, q: int = 3, c: int = 1) -> int | None:
    """Reverse literal guarded branches, or reject an unpaid division."""
    for b in reversed(word):
        if b == '1':
            if (2 * x - c) % q:
                return None
            x = (2 * x - c) // q
        else:
            x *= 2
        need(x > 0 and x % 2 == int(b), 'literal positive inverse parity')
    return x


def orbit(n: int) -> list[int]:
    """Complete a retained trajectory to one and reject guard exhaustion."""
    z = [n]
    seen = {n}
    while z[-1] != 1:
        need(len(z) < 5000, 'complete orbit guard not exhausted')
        x = step(z[-1])
        need(x > 0 and x not in seen, 'unrepeated positive pre-cycle orbit')
        z.append(x)
        seen.add(x)
    return z


def counts(z: list[int]) -> tuple[list[int], list[F]]:
    """Compute complete original odd counts and multipliers."""
    A, P = [0], [F(1)]
    for x in z[:-1]:
        A.append(A[-1] + (x & 1))
        P.append(P[-1] * F(3 if x & 1 else 1, 2))
    return A, P


def bits(z: list[int], s: int, u: int) -> str:
    """Read a parity word from actual orbit inputs."""
    return ''.join(str(x & 1) for x in z[s:u])


def cylinder(word: str, q: int = 3, c: int = 1) -> tuple[int, int]:
    """Construct and replay a positive cylinder ending at an odd integer."""
    den = q ** word.count('1')
    end = (c * carry(word, q) * pow(1 << len(word), -1, den)) % den
    if end == 0:
        end += den
    if end % 2 == 0:
        end += den
    n = ((end << len(word)) - c * carry(word, q)) // den
    need(replay(n, word, q, c) == end, 'constructed ordinary cylinder')
    return n, end


def gap_checks(data: dict) -> None:
    """Check period deletions and the paid multiple-gap witness."""
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        for k in range(3):
            p = (q - 1) * q**k
            prefix = '00' + '10' * k
            W, V = prefix + '1' + '0' * p, prefix + '1'
            n, end = cylinder(W, q, c)
            m = inverse(end, V, q, c)
            need(m is not None and replay(m, V, q, c) == end, 'period gap deletion')
            need(pow(2, p, q ** (k + 1)) == 1, 'paid odd-prime congruence')
            need(gain(V, q) / gain(W, q) == 1 << p, 'gap price ratio')
            if q == 3 and c == 1:
                P, E, x = F(1), F(0), n
                for b in prefix:
                    if b == '0':
                        E += 1 / P
                    P *= F(3 if b == '1' else 1, 2)
                    x = step(x)
                expected = F(n + 1, 1 << p) - (1 - F(1, 1 << p)) * (E - F(2, 3) / P)
                need(m + 1 == expected, 'off-zero-deposit gap value identity')
                need(F(2) ** p * gain(W) == gain(V), 'trailing gap allowed')

    row = data['multiple_gap']
    z = orbit(row['n'])
    _, P = counts(z)
    s = row['s']
    W, V = row['W'], row['V']
    need(z[s] == row['x'] and bits(z, s, s + len(W)) == W, 'actual multiple-gap cut')
    a, D = W.count('1'), len(W) - len(V)
    R = F((1 << D) * carry(V) - carry(W), 3**a)
    need(
        row['R'] == R and (z[s] - R) / (1 << D) == row['m'],
        'multiple-gap carry equation',
    )
    need(
        replay(row['m'], V) == replay(z[s], W) == row['endpoint'], 'multiple-gap merge'
    )
    need(P[s] == F(row['price']) and P[s] < 1 << D, 'complete original gap price')
    gaps = [len(t) for t in W.split('1')[1:]]
    need(
        all(g < 2 * 3**k for k, g in enumerate(gaps)),
        'no individual gap period available',
    )


def all_donors(z: list[int], P: list[F], last_target: int) -> set:
    """Compare direct inverse enumeration with the valuation selector."""
    direct, selected = set(), set()
    A, _ = counts(z)
    odd = []
    for u in range(1, len(z)):
        if z[u - 1] & 1:
            odd.append(u - 1)
        for t in range(min(last_target + 1, u - 1)):
            r = vp(z[u] - z[t], 3)
            for a in range(1, min(r, len(odd)) + 1):
                s = odd[-a]
                if s > t and P[u] / P[s] > P[t]:
                    m = inverse(z[t], bits(z, s, u))
                    need(m is not None, 'selected inverse guard')
                    selected.add((t, s, u, m))
        for s in odd:
            if s == 0:
                continue
            g = F(3 ** (A[u] - A[s]), 1 << (u - s))
            V = bits(z, s, u)
            for t in range(min(s, last_target + 1)):
                if g <= P[t]:
                    continue
                m = inverse(z[t], V)
                if m is not None:
                    need(replay(m, V) == z[t], 'direct donor literal endpoint')
                    direct.add((t, s, u, m))
    need(direct == selected, 'direct donors equal independent valuation selector')
    return direct


def signed_checks(data: dict) -> dict[int, list[int]]:
    """Check signed trades, complete tails and donor separation."""
    trajectories = {}
    for row in data['signed']:
        n, m, W, V = row['n'], row['m'], row['W'], row['V']
        need(
            len(W) == 34 and len(V) == 32 and W.count('1') == V.count('1') == 22,
            'signed word lengths and weight',
        )
        need(
            4 * carry(V) - carry(W) == 3 * 3**22 and m == (n - 3) // 4,
            'signed quarter-price identity',
        )
        need(
            (n - 3) % 4 == 0 and replay(n, W) == replay(m, V) == row['endpoint'],
            'literal signed merge',
        )
        need(0 < n < 1 << 34, 'least positive word-cylinder representative')
        z = orbit(n)
        trajectories[n] = z
        A, P = counts(z)
        need(all(p >= 1 for p in P[:35]), 'all original prefix floors through 34')
        need(len(z) - 1 == row['first_one'], 'complete original convergence clock')
        D = 3
        for x in reversed(z[:-1]):
            D = max(3 * vp(x + 1, 2), D - 2)
        need(row['depth'] == D, 'full original depth with exact infinite cycle tail')
        zm = orbit(m)
        Am, _ = counts(zm)
        for u in range(34, len(z)):
            need(
                zm[u - 2] == z[u] and Am[u - 2] == A[u], 'aligned clock and odd offsets'
            )
        for s in range(35, len(z) + 1):
            x = z[s] if s < len(z) else 2
            actual = ''
            for _ in V:
                actual += str(x & 1)
                x = step(x)
            need(actual != V, 'specified inverse word absent in entire later future')
        for q, c in [(3, -1), (5, 1)]:
            left = F(q**22 * m + c * carry(V, q), 1 << 32)
            right = F(q**22 * n + c * carry(W, q), 1 << 34)
            need(
                left - right == F(row['residuals'][f'{q},{c}']) != 0,
                'unchanged contraction fails on the control',
            )
    hard = trajectories[15818159871]
    _, P = counts(hard)
    need(
        next(t for t, p in enumerate(P) if p < 1) == 35, 'first hard-source floor loss'
    )
    need(not all_donors(hard, P, 34), 'complete pre-cycle absence of any delayed donor')
    for t in range(35):
        for V in ('1', '101'):
            need(
                gain(V) <= P[t] or inverse(hard[t], V) is None,
                'all expanding eventual-cycle donors excluded',
            )
    m = 3954539967
    contacts = [(s, hard[s], vp(hard[s] - m, 2)) for s in range(35, len(hard))]
    contacts.append((len(hard), 2, vp(2 - m, 2)))
    need(
        max(v for _, _, v in contacts) == 10 and (170, 2495, 10) in contacts,
        'all-future binary contact maximum',
    )
    return trajectories


def periodic_checks(data: dict, trajectories: dict) -> None:
    """Exhaust every cycle factor using its exact valuation budget."""
    cycle, word = [-5, -7, -10], '110'
    for row in data['cycle_domains']:
        n = row['n']
        z = trajectories.get(n) or orbit(n)
        _, P = counts(z)
        stop = next(t for t, p in enumerate(P) if p < 1)
        need(stop == row['first_floor'], 'complete cycle-factor target domain')
        best, strict = F(0), []
        for t in range(stop):
            local = (F(1), '', z[t])
            for end, p in enumerate(cycle):
                quota = vp(z[t] - p, 3)
                a, L, rev = 0, 0, ''
                while True:
                    b = word[(end - L - 1) % 3]
                    a += int(b)
                    L += 1
                    rev += b
                    if a > quota:
                        break
                    V = rev[::-1]
                    m = inverse(z[t], V)
                    need(m is not None, 'all-length phase quota pays inverse')
                    need(
                        m == cycle[(end - L) % 3] + F((z[t] - p) << L, 3**a),
                        'exact negative integer phase identity',
                    )
                    need(replay(m, V) == z[t], 'literal cycle-factor replay')
                    if gain(V) > local[0]:
                        local = gain(V), V, m
            ratio = local[0] / P[t]
            best = max(best, ratio)
            if ratio > 1:
                strict.append([t, local[1], local[2]])
        need(
            best == F(row['maximum_ratio']) and strict == row['strict'],
            'all-length cycle-factor maximum and strict target set',
        )


def phase_checks() -> None:
    """Check rational phase quotas, height bounds and control exceptions."""
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        words = ['1', '110', '1110', '11110111000'] + (['10'] if q == 5 else [])
        for word in words:
            p = F(-c * carry(word, q), q ** word.count('1') - (1 << len(word)))
            phases, x = [], p
            for b in word:
                need(
                    x.denominator % 2 != 0 and x.denominator % q != 0,
                    'rational phase denominator is a binary and odd-prime unit',
                )
                need(x.numerator % 2 == int(b), 'rational phase literal parity')
                phases.append(x)
                x = (q * x + c) / 2 if b == '1' else x / 2
            need(x == p, 'rational cycle closes exactly')
            for end, p in enumerate(phases):
                for target in [*range(1, 201), 15818159871, 28893736766]:
                    U = abs(p.denominator * target - p.numerator)
                    if U == 0:
                        need(
                            q == 3 and c == -1, 'zero budget only in sign control here'
                        )
                        continue
                    quota = vp(U, q)
                    a, rev = 0, ''
                    for L in range(1, 61):
                        b = word[(end - L) % len(word)]
                        a += int(b)
                        rev += b
                        V = rev[::-1]
                        formal = F((target << L) - c * carry(V, q), q**a)
                        need(
                            (formal.denominator == 1) == (a <= quota),
                            'rational phase integrality iff exact quota',
                        )
                        need(
                            formal
                            == phases[(end - L) % len(word)]
                            + F(1 << L, q**a) * (target - p),
                            'rational phase inverse equation',
                        )
                        if a <= quota:
                            m = inverse(target, V, q, c)
                            need(
                                m == formal and replay(m, V, q, c) == target,
                                'positive phase-factor inverse replay',
                            )
                            need(
                                q**a <= U and gain(V, q) <= F(q, 2) ** a,
                                'exact numerator and gain horizon inequalities',
                            )
                            need(
                                (p.denominator + abs(p.numerator)) * (target + 1) >= U,
                                'reference height controls numerator',
                            )
    for r in range(1, 21):
        need(
            inverse(5, '110' * r, 3, -1) == 5 and gain('110' * r) > 1,
            'positive sign-control cycle has unbounded inverse prices',
        )
    need(
        F(3, 4) < 1 < F(5, 4), 'recurrence density proof distinguishes multiplier five'
    )


def language_checks(data: dict) -> None:
    """Check positive bank words, the potential and density completions."""
    for row in data['bank_words']:
        z = orbit(row['n'])
        _, P = counts(z)
        need(
            replay(row['m'], row['word']) == z[row['target']],
            'paid bank literal endpoint',
        )
        need(
            gain(row['word']) > P[row['target']] >= 1,
            'paid bank complete original price',
        )
    # Exact reachable avoidance graph for bank {110}, checked independently.
    states = ['', '1', '11']
    edges = set()
    for state in states:
        for b in '01':
            trial = state + b
            if trial.endswith('110'):
                continue
            while trial not in states:
                trial = trial[1:]
            edges.add((state, trial, int(b)))
    need(
        edges
        == {('', '', 0), ('', '1', 1), ('1', '', 0), ('1', '11', 1), ('11', '11', 1)},
        'complete avoidance automaton',
    )
    h = {'': 0, '1': 370}
    need(3**630 < 2**1000, 'exact contracting potential slope')
    for i, j, b in edges:
        if i in h and j in h:
            need(h[j] >= h[i] + 1000 * b - 630, 'each zero-component potential edge')

    w = '1110'
    for v, expected in [('1', 3), ('110', 5), ('11110111000', 8)]:
        largest = 0
        for i in range(len(w)):
            for j in range(len(v)):
                k = 0
                while (
                    k <= lcm(len(w), len(v))
                    and w[(i + k) % len(w)] == v[(j + k) % len(v)]
                ):
                    k += 1
                need(k <= lcm(len(w), len(v)), 'distinct periodic palette phases')
                largest = max(largest, k)
        need(largest == expected, 'exact density-counterfamily palette contact')
    for r, M in enumerate(data['density_terminal_exponents'], 1):
        W = '1110' * r
        C = 19 * (27**r - 16**r) // 11
        need(carry(W) == C, 'closed density-family carry')
        need(
            pow(2, M, 3 ** (3 * r))
            == C * pow(1 << (4 * r), -1, 3 ** (3 * r)) % 3 ** (3 * r),
            'terminal power pays original ternary unit',
        )
        n = ((1 << (4 * r + M)) - C) // 3 ** (3 * r)
        need(replay(n, W) == 1 << M, 'positive ordinary completion of density word')
        p = F(1)
        for b in W:
            p *= F(3 if b == '1' else 1, 2)
            need(p >= 1, 'every density-family prefix floor')
        need(
            max(map(len, W.split('0'))) == 3 and W.endswith('0'),
            'all future odd runs bounded after power-of-two landing',
        )


def main() -> int:
    """Check every retained finite domain and propagate any failure."""
    evidence_parser(__doc__).parse_args()
    data = json.loads((HERE / 'assets' / 'fixtures.json').read_text())
    need(
        {r['n'] for r in data['signed']} == {2380354495, 15818159871, 14049157759}
        and len(data['signed']) == 3,
        'complete signed witness domain',
    )
    need(
        [r['n'] for r in data['cycle_domains']] == [27, 31, 15818159871],
        'complete all-length phase domain',
    )
    need(
        data['density_terminal_exponents'] == [8, 278, 11942, 11942, 2137706],
        'complete retained density completion domain',
    )
    need(
        len(data['bank_words']) == 5
        and {(r['n'], r['target'], r['m']) for r in data['bank_words']}
        == {
            (31, 0, 27),
            (15818159871, 34, 13346572391),
            (15818159871, 34, 11863619903),
            (2380354495, 30, 1717727823),
            (14049157759, 33, 11405531347),
        },
        'complete bank-witness domain',
    )
    need(
        (data['multiple_gap']['n'], data['multiple_gap']['s']) == (703, 70),
        'declared multiple-gap ordinary source and cut',
    )
    gap_checks(data)
    trajectories = signed_checks(data)
    periodic_checks(data, trajectories)
    language_checks(data)
    phase_checks()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
