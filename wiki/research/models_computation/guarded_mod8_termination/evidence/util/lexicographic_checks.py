"""Exact residue graph, live-rule incidence, retained affine models and diagnostic examples."""

from fractions import Fraction
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
from srs import alphabet, label_system, reverse_system, system


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def T(n):
    return (3*n+1)//2 if n % 2 else n//2


def E4(n):
    for _ in range(5):
        if n % 8 == 7:
            return True
        n = T(n)
    return False


def reach(edges, start, reverse=False):
    found, todo = {start}, [start]
    while todo:
        q = todo.pop()
        for a, b in edges:
            if reverse:
                a, b = b, a
            if a == q and b not in found:
                found.add(b)
                todo.append(b)
    return found


vertices = {n % 16 for n in range(768) if n % 3 and not E4(n)}
edges = {(n % 16, T(n) % 16) for n in range(768)
         if n % 3 and not E4(n) and not E4(T(n))}
check(vertices == set(range(16)) - {7, 14, 15}, 'region vertices')
check(reach(edges, 0) == vertices == reach(edges, 0, True), 'strong connectivity')
# The test is exhaustive because 768 is a period of all predicates and
# both endpoint labels, as follows directly from the five-step definition.
for n in range(768):
    check(E4(n) == E4(n+768), 'source periodicity')
    check(E4(T(n)) == E4(T(n+768)), 'target periodicity')
    check(T(n) % 16 == T(n+768) % 16, 'endpoint label periodicity')
print('residue graph:', len(vertices), 'vertices,', len(edges), 'edges; strongly connected')
print('edges:', sorted(edges))

live_copies = []
for lhs, _ in label_system(system('TOdd8', drop=('tttR',)), 16)['D']:
    label = lhs[0][1]
    name = ''.join(s for s, _ in lhs)
    if name == 'fR':
        residue, width = 2*label, 5
    else:
        residue, width = 8*label+{'fftR': 1, 'fttR': 3, 'tftR': 5}[name], 7
    n, parity = residue, []
    for _ in range(width):
        parity.append(str(n % 2))
        n = T(n)
    if '111' in ''.join(parity):
        continue
    witnesses = [x for x in range(residue, 768, 2**width)
                 if x % 3 and not E4(x) and not E4(T(x))]
    check(bool(witnesses), f'live copy has no outside-E4 edge: {name}, {label}')
    live_copies.append((name, label))
check(len(live_copies) == 50, 'live copy count')
print('all 50 live copies occur on unit edges outside E4 at both ends')


def compose(F, G):
    a, b, c, d, e = F
    f, g, h, i, j = G
    return (a*f, a*g+b, c*f+d*h, d*i, c*g+d*j+e)


def word_value(w, interp):
    value = (1, 0, 0, 1, 0)
    for s in w:
        value = compose(value, interp[f'{s[0]}_{s[1]}'])
    return value


def orientation(lhs, rhs):
    A, B, C, D, E = (a-b for a, b in zip(lhs, rhs))
    if A < 0 or B < 0:
        return False, False
    if B > 0:
        return True, True
    if A > 0:
        return D >= 0 and E >= 0, D >= 0 and E > 0
    return C >= 0 and D >= 0 and E >= 0, C >= 0 and D >= 0 and E > 0


records = json.loads((HERE.parent / 'assets/lexicographic_models.json').read_text())
check(len(records) == 4, 'four retained affine model inputs')
covered = set()
for record in records:
    check(record['modulus'] == 16, 'model label modulus')
    check(record['direction'] in ('fwd', 'rev'), 'model direction')
    check(type(record['drop_B']) is bool, 'model remainder flag')
    ls = label_system(system('TOdd8', drop=('tttR',)), record['modulus'])
    if record['direction'] == 'rev':
        ls = reverse_system(ls)
    if record['drop_B']:
        ls['B'] = []
    interp = record['interpretation']
    expected_symbols = {f'{s[0]}_{s[1]}' for s in alphabet(ls)}
    check(set(interp) == expected_symbols, 'exact symbol domain')
    for value in interp.values():
        check(len(value) == 5 and all(type(x) is int and 0 <= x <= record['coefficient_bound']
                                     for x in value), 'coefficient domain')
        check(value[0] >= 1 and value[3] >= 1, 'positive diagonal')
    strict, all_live_indices = [], []
    index = 0
    for group in ('A', 'B', 'D'):
        for lhs, rhs in ls[group]:
            weak, strong = orientation(word_value(lhs, interp), word_value(rhs, interp))
            check(weak, f'model rule {index} is not weak')
            if strong:
                strict.append(index)
            if group == 'D':
                original_lhs = lhs if record['direction'] == 'fwd' else tuple(reversed(lhs))
                name = ''.join(s for s, _ in original_lhs)
                label = original_lhs[0][1]
                if (name, label) in live_copies:
                    all_live_indices.append(index)
            index += 1
    expected_strict = record['strict_rule_indices']
    check(len(expected_strict) == len(set(expected_strict)) and
          set(expected_strict) <= set(strict), 'claimed strict orientations')
    if record['drop_B']:
        check(set(all_live_indices) <= set(strict), 'B-free model removes all live D')
    else:
        check(bool(strict) and not (set(all_live_indices) & set(strict)),
              'full-system strict D copies are forced-hit only')
    key = (record['direction'], record['drop_B'])
    covered.add(key)
    print('exact integer model replay:', key, 'strict', strict)
check(covered == {('fwd', False), ('fwd', True), ('rev', False), ('rev', True)},
      'model direction and remainder coverage')

# The actual rules have words of length at most four. Coefficient bound 2
# therefore fits twelve unsigned bits: entrywise monotonicity bounds every
# product by the all-maximum affine map, without relying on SAT arithmetic.
upper = (1, 0, 0, 1, 0)
for length in range(1, 5):
    upper = compose(upper, (2, 2, 2, 2, 2))
    check(max(upper) < 2**12, 'bit-vector overflow at bound 2')
print('bound-2 four-letter coefficient maximum:', max(upper))

# A constant lexicographic start does not bound the number of strict steps.
for n in range(1, 101):
    chain = [(1, 0)] + [(0, j) for j in range(n, -1, -1)]
    check(all(a > b for a, b in zip(chain, chain[1:])), 'lex reset diagnostic')
print('constant lexicographic start (1,0) permits arbitrary finite strict chains')

# Sharp inverse-branch contractions for the two-block integer instance.
for a in (5, 6):
    m = 3*a+2
    multiplier = Fraction(3**(2*a+1), 2**m)
    check(multiplier > 1, 'real expansion')
    for odd in range(1, 100, 2):
        n = 6*8**a*odd-5
        original = n
        for bit in [1, 1, 0]*a + [1, 0]:
            check(n % 2 == bit, 'block parity')
            n = T(n)
        check(2*(n+5) == multiplier*2*(original+5)+3, 'block map')
print('two-block map and positive integral parities: exact checks pass')


def debruijn(order):
    state = [0] * (2*order)
    result = []

    def visit(t, period):
        if t > order:
            if order % period == 0:
                result.extend(state[1:period+1])
        else:
            state[t] = state[t-period]
            visit(t+1, period)
            for value in range(state[t-period]+1, 2):
                state[t] = value
                visit(t+1, t)

    visit(1, 1)
    return ''.join(map(str, result))


def zero_run_value(word):
    # A natural three-state weighted automaton: current run doubles on 0,
    # is transferred to the sum and reset to 1 on 1; sum+run is terminal.
    run, total = 1, 0
    for bit in word:
        if bit == '0':
            run *= 2
        else:
            total += run
            run = 1
    return total+run


normal = debruijn(6)*1024
position, run_length = 30000, 32
heavy = normal[:position] + '0'*run_length + normal[position+run_length:]
check(len(normal) == len(heavy) == 65536, 'word lengths')
from collections import Counter
normal_counts = Counter(normal[i:i+6] for i in range(len(normal)-5))
heavy_counts = Counter(heavy[i:i+6] for i in range(len(heavy)-5))
window_error = max(abs(normal_counts[w]-heavy_counts[w]) for w in normal_counts)
check(window_error <= run_length+5, 'window alteration bound')
check(zero_run_value(heavy) >= 2**run_length, 'heavy zero-run contribution')
print('fixed-window diagnostic: length', len(normal), 'six-bit count change <=', window_error,
      'values', zero_run_value(normal), zero_run_value(heavy))

from itertools import product
for length in range(11):
    total = sum(zero_run_value(''.join(w)) for w in product('01', repeat=length))
    check(Fraction(total, 2**length) == Fraction(length**2+7*length+8, 8),
          'zero-run expectation identity')
print('exact zero-run expectation (L^2+7L+8)/8: all lengths 0..10')

matrix = [[Fraction(1), Fraction(1), Fraction(0)],
          [Fraction(0), Fraction(1, 2), Fraction(1)],
          [Fraction(0), Fraction(0), Fraction(1)]]
power = [[Fraction(i == j) for j in range(3)] for i in range(3)]
x, y = 0, 0
for length in range(1, 21):
    power = [[sum(power[i][k]*matrix[k][j] for k in range(3))
              for j in range(3)] for i in range(3)]
    check(power[0][2] == 2*length-4+Fraction(2)**(2-length),
          'rational contracting-detour formula')
    x, y = x+1, y+x*x
    check(y == length*(length-1)*(2*length-1)//6, 'polynomial iteration')
print('rational contracting-detour and cubic polynomial diagnostics: lengths 1..20')

low, high = 0.0, 1.0
for _ in range(60):
    midpoint = (low+high)/2
    if 2**(-17*midpoint)+2**(-20*midpoint) > 1:
        low = midpoint
    else:
        high = midpoint
print('two-block dimension (numerical only):', (low+high)/2)
