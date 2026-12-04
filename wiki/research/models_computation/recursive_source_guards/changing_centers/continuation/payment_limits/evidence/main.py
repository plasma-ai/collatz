"""Replay scoped formal-payment limits and binary-block finite witnesses.

Exact integers and fractions only. Run this file from the repository root with
uv run --no-sync python. Inputs are resolved relative to this file. These
finite checks do not prove a universal bank bound, unblocking, or GE_bin.
"""

import json
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
HERE = Path(__file__).resolve().parent
PARENT_ASSETS = HERE.parents[1] / 'evidence' / 'assets'
A0, DA = 121033243190, 125524238436
P, Q, D = 243, 128, 115


def need(name, condition):
    if not CHECKER.check(name, condition):
        raise ValueError(name)


def data(name):
    return json.loads((HERE / 'assets' / (name + '.json')).read_text())


def v2(n):
    if not n:
        raise ValueError('valuation of zero is not finite')
    return (n & -n).bit_length() - 1


def rank(n):
    if n <= 0:
        raise ValueError('rank requires a positive integer')
    while n % 2 == 0:
        n //= 2
    w, e = n + 1, 0
    while w % 3 == 0:
        w, e = w // 3, e + 1
    return w << e


def terminal(n):
    t, o = 0, 0
    while n != 1:
        if n & 1:
            n, o = (3*n + 1)//2, o + 1
        else:
            n //= 2
        t += 1
        if t > 10000:
            raise ValueError('finite terminal certificate exceeded its bound')
    return t, o


def native(a, c0, length):
    """Exact parity prefix of 3**a+c0 without constructing the full integer."""
    modulus = 1 << (length + 8)
    x, o, c = (pow(3, a, modulus) + c0) % modulus, 0, c0
    rows, word = [(o, c, x)], ''
    for t in range(length):
        p = x & 1
        word += 'O' if p else 'E'
        if p:
            x, o, c = (3*x + 1)//2, o + 1, 3*c + (1 << t)
        else:
            x //= 2
        rows.append((o, c, x))
    return rows, word


def terminal_counterexample():
    need('source terminal clock and odd count', terminal(71) == (65, 37))
    expected = [1, 1, 2, 2, 16, 16, 6, 6, 8, 8, 23, 23, 23, 23,
                18, 18, 33, 33, 25, 25, 45, 45, 72, 72, 67, 67, 57, 57,
                67, 67, 67, 67, 79, 79, 79, 79, 79, 79, 79, 79]
    actual = []
    for b in range(1, 41):
        t, o = terminal(3**b - 1)
        actual.append(2*b + 2*o - t)
    need('complete finite donor invariant table', actual == expected and 17 not in actual)
    need('analytic cutoff starts at 41',
         4**40 <= (1 << 17)*(3**40 - 1) and 4**41 > (1 << 17)*(3**41 - 1))
    need('cutoff exact integers', 4**41 == 4835703278458516698824704
         and (1 << 17)*(3**41 - 1) == 4780588581148529315282944)
    source, donor, c, dc, o, od = 71, 2, -10, -1, 0, 0
    first_positive = first_paid = first_literal = None
    for t in range(66):
        need('source affine identity', (1 << t)*source == 3**(4+o) + c)
        need('donor affine identity', (1 << t)*donor == 3**(1+od) + dc)
        if first_positive is None and c > 0:
            first_positive = t
            need('first positive carry data', (source, o, c) == (8, 37, 420491770248316829))
        if first_paid is None and rank(source) < 32:
            first_paid = t
            need('first rank payment data', source == 92 and rank(source) == 16)
        if first_literal is None and source == donor:
            first_literal = t
            need('literal meeting has unequal formal exponents',
                 (source, 4+o, 1+od, c, dc) ==
                 (2, 41, 33, 420491770248316829, 36887929086852547709))
        if source & 1:
            source, c, o = (3*source+1)//2, 3*c+(1 << t), o+1
        else:
            source //= 2
        if donor & 1:
            donor, dc, od = (3*donor+1)//2, 3*dc+(1 << t), od+1
        else:
            donor //= 2
    need('three witness clocks', (first_paid, first_positive, first_literal) == (52, 62, 64))
    need('canonical head and value-rank distinction', rank(31) == rank(71) == 32
         and (3*31+1)//2 == 47 and (3*47+1)//2 == 71 and rank(1457) == 128)
    print('terminal invariant excludes every positive power donor for 71')


def parameter_map():
    need('parameter step valuation', DA == 4*3**22 and A0 % 4 == 2)
    modulus = 1 << 14
    values = {pow(3, A0+DA*j, modulus) for j in range(1024)}
    need('complete 1024-class parameter quotient', values == set(range(9, modulus, 16)))
    values = [pow(3, A0+DA*j, 1 << 32) for j in range(64)]
    for i in range(64):
        for j in range(i+1, 64):
            need('parameter isometry sample', v2(values[j]-values[i]) == 4+v2(j-i))
    print('parameter quotient and 2016 isometry pairs checked')


def carry_donors():
    rows = data('carry_donors')
    need('three fixed original tests', [r['m'] for r in rows] == [44, 76, 108])
    need('integral lower-bound base', 3**12 > 2**19)
    for r in rows:
        m, a, n, j = r['m'], r['A'], r['N'], r['j']
        length, offset = r['payment']
        need('original exponent and unchanged rank parameters', j >= 0
             and a == A0+DA*j and n == 3*(a-2)//2 and v2(a-6) == m-2)
        sr, word = native(a, -10, length)
        need('retained actual source word', word == r['actual_source_word'])
        small, small_word = 719, ''
        small_values = [small]
        for _ in range(length):
            p = small & 1
            small_word += 'O' if p else 'E'
            small = (3*small+1)//2 if p else small//2
            small_values.append(small)
        need('exact shared-prefix length', word[:m] == small_word[:m]
             and word[m] != small_word[m])
        need('first positive carry', next(t for t, (_, c, _) in enumerate(sr) if c > 0) == 25)
        need('positive carry and congruence-adjusted donor', sr[25][:2] == (13, 12143653)
             and (a+13-19) % (1 << 23) == 0
             and (3**19 + 12143653) == 35*(1 << 25) and rank(35) == 16)
        need('donor settles before source departs', terminal(35) == (10, 3)
             and small_values[25] == 35 and small_values[35] == 1
             and sr[35][0] == 16)
        need('source difference at donor settlement',
             sr[35][1] == (1 << 35)-3**22 and v2(a-6)+2-35 == m-35)
        need('symbolic rank lower bound on stated interval',
             19*(a//12) > n+m+2 and all(small_values[t] in (1, 2) for t in range(35, m-1))
             and all(m-t >= 2 for t in range(35, m-1)))
        bits = [int(c == 'O') for c in word]
        departures = [dict(clock=t+1, cost=bits[t]+bits[t+1]-1, new_center=2-bits[t+1])
                      for t in range(35, length-1) if bits[t] == bits[t+1]]
        need('actual first and next cycle-center exits', departures[0] == r['next_cycle_center']
             and departures[0] == dict(clock=m, cost=1, new_center=1)
             and departures[1]['clock'] == r['next_center_exit_clock'])
        dr, _ = native(a+offset, -1, length)
        need('native equal-coefficient equal-constant payment',
             sr[-1][:2] == (offset+dr[-1][0], dr[-1][1]))
        need('positive payment donor below original rank', 1 <= a+offset < n-1)
        charge = 0
        for t in range(1, len(bits)):
            charge += bits[t-1]+bits[t]-1
            need('signed cycle charge identity', charge == 2*sr[t][0]-t+bits[t]-bits[0])
    print('three fixed originals: cheap donors, actual exits and later payments checked')


@lru_cache(maxsize=750000)
def reached(t, c):
    """Exact membership for odd constants in G_t, using their last O step."""
    if c == -1:
        return True
    if t <= 2 or c <= 0 or c % 2 == 0 or c % 3 == 0:
        return False
    t = min(t, (c+3).bit_length())
    if c > 3**(t-1)-(1 << t):
        return False
    for s in range(t-1, 0, -1):
        predecessor = c-(1 << s)
        if predecessor % 3 == 0 and predecessor >= -3 and reached(s, predecessor//3):
            return True
    return False


def hole(c):
    return not reached((c+3).bit_length(), c)


def grammar_exits():
    grammar = {-1}
    comparisons = 0
    for t in range(15):
        for c in range(-1, min(25000, max(grammar))+1, 2):
            need('last-O recursion against complete grammar', reached(t, c) == (c in grammar))
            comparisons += 1
        if t >= 1:
            need('maximum grammar value', max(grammar) == 3**(t-1)-(1 << t))
        grammar |= {3*c+(1 << t) for c in grammar}
    need('small-grammar validation range', comparisons == 63759)
    c, o = -10, 0
    for t, letter in enumerate('OOOOEEEEOOEEEEO'):
        if letter == 'O':
            c, o = 3*c+(1 << t), o+1
    need('hole prefix and all-clock cutoff', (c, o) == (109, 7) and hole(109) and hole(33095))
    for c, t, captures in [(109, 15, [16, 18]), (33095, 16, [17, 26])]:
        for v in range(t, t+19):
            nc = 3*c+(1 << v)
            need('exit membership and absolute holes', reached(v+1, nc) == (v in captures)
                 and hole(nc) == (v not in captures))
    expected = [2, 3, 5, 8, 14, 26, 50, 97, 189, 368, 713, 1380, 2675, 5193]
    states = {109}
    for depth, count in enumerate(expected, 1):
        t = 14+depth
        states = {nc for c in states for nc in (c, 3*c+(1 << t)) if not reached(t+1, nc)}
        need('deduplicated noncapture level', len(states) == count)
    need('absolute holes at depth fourteen', sum(hole(c) for c in states) == 4700)
    print('last-O recursion, exit panels and fourteen finite grammar levels checked')


def block_run(h, bound=64):
    states, bits = [h], []
    for _ in range(bound):
        residue = h % Q
        if residue not in (0, Q-1):
            break
        bit = int(residue == Q-1)
        numerator = P*h+D*bit
        need('block step is integral and preserves original residue',
             numerator % Q == 0 and h % D == 106)
        h = numerator//Q
        states.append(h)
        bits.append(bit)
    return states, bits


def binary_lifts():
    rows = data('least_lifts')
    need('all depths one through sixteen', [r['depth'] for r in rows] == list(range(1, 17)))
    previous = 0
    for row in rows:
        n, modulus = row['depth'], Q**row['depth']
        residues = [0]
        for i in range(n):
            coefficient = (-D*Q**i*pow(P, -(i+1), modulus)) % modulus
            residues += [(s+coefficient) % modulus for s in residues]
        inverse = pow(modulus, -1, D)
        lifts = [s+modulus*((106-s)*inverse % D) for s in residues]
        minimum = min(lifts)
        need('exhaustive least positive lift', len(lifts) == 2**n and minimum == row['h']
             and 0 < minimum < D*modulus and minimum >= 2**n and minimum >= previous)
        _, bits = block_run(minimum, n)
        need('least lift realizes recorded word', ''.join(map(str, bits)) == row['word'])
        previous = minimum
    need('real series endpoints', Fraction(D, P)/(1-Fraction(Q, P)) == 1
         and Fraction(D, P)*Fraction(Q, P)/(1-Fraction(Q, P)) == Fraction(Q, P))
    witnesses = json.loads((PARENT_ASSETS / 'binary_blocks.json').read_text())['fixed_witnesses']
    inputs = [r['h'] for r in rows] + [int(r['h0']) for r in witnesses]
    repeats = splits = 0
    for h0 in inputs:
        states, bits = block_run(h0)
        for t, h in enumerate(states):
            need('finite exact block growth bounds',
                 h*Q**t >= h0*P**t and h*Q**t < (h0+1)*P**t)
        for length in range(1, len(bits)+1):
            seen = {}
            for j in range(len(bits)-length+1):
                factor = tuple(bits[j:j+length])
                if factor not in seen:
                    seen[factor] = j
                    continue
                i = seen[factor]
                delta = states[j]-states[i]
                need('same future factor divisibility and clock bound',
                     delta > 0 and delta % Q**length == 0
                     and Q**(length+j) < (h0+1)*P**j)
                repeats += 1
                for k in range(length+1):
                    middle = states[j+k]-states[i+k]
                    need('interior split is the transported same bound',
                         middle*Q**k == P**k*delta and middle % (P**k*Q**(length-k)) == 0
                         and (P**k*Q**(length-k)*Q**(j+k))//P**k == Q**(length+j)
                         and ((h0+1)*P**(j+k))//P**k == (h0+1)*P**j)
                    splits += 1
    need('repetition checks are nonempty', repeats > 0 and splits > repeats)
    print(f'all binary words through depth 16 checked; {repeats} repeated factors, {splits} splits')


def blocked_power_panel():
    certs = json.loads((PARENT_ASSETS / 'height_certificates.json').read_text())
    need('retained blocked-power panel', len(certs) == 75)
    margins = []
    for row in certs:
        a, b = row['A'], row['b']
        need('coarse value estimate exceeds every tested binary scale', a >= b+6)
        margins.append(a-b-6)
        states, _ = native(a, -10, b)
        need('actual blocked prefix and first crossing',
             all(c+(1 << t) < 0 for t, (_, c, _) in enumerate(states[:-1]))
             and states[-1][1]+(1 << b) > 0)
    need('panel margin and longest crossing', min(margins) == 1080149
         and max(r['b'] for r in certs) == 423)
    print('75 blocked powers exceed the basic repeated-word size threshold')


def controls():
    cycles = [(3, 1, [1, 2]), (3, -1, [5, 7, 10]),
              (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
              (5, 1, [1, 3, 8, 4, 2]), (5, 1, [13, 33, 83, 208, 104, 52, 26]),
              (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    for a, epsilon, cycle in cycles:
        for i, x in enumerate(cycle):
            y = cycle[(i+1) % len(cycle)]
            p, q = x & 1, y & 1
            need('native positive control cycle', y == ((a*x+epsilon)//2 if p else x//2))
            correction = q-1+p*((a+epsilon-2)//2)
            need('general two-center recurrence',
                 2*(y-(2-q)) == a**p*(x-(2-p))+2*correction)
    need('early small height does not bound source value', 3*(3**3-1) == 71+7 and 71 > 3*7)
    print('native positive cycle controls and early-bank counterexample checked')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    terminal_counterexample()
    parameter_map()
    carry_donors()
    grammar_exits()
    binary_lifts()
    blocked_power_panel()
    controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
