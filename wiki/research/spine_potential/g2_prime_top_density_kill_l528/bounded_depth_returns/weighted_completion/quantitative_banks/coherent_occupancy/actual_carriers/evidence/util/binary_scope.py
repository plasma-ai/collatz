"""Exact first tests for repetition, signed FLP states and conductor scope.

Finite exact checks; no infinite integer exclusion is inferred.
Run through the owning evidence/main.py entry point.
"""
from .checks import need
from fractions import Fraction
from itertools import product
from math import gcd, log2
from pathlib import Path
P, Q, D = (243, 128, 115)

def numerator(word, p=P, q=Q):
    a, qi = (0, 1)
    for digit in word:
        a = p * a + (p - q) * digit * qi
        qi *= q
    return a

def residue(word, p=P, q=Q):
    modulus = q ** len(word)
    return numerator(word, p, q) * pow(p ** len(word), -1, modulus) % modulus

def follow(y, word, p=P, q=Q):
    for s in word:
        need(y % q == s, 'wrong binary digit')
        y = p * ((y - s) // q) + s
    return y

def original(word):
    modulus = Q ** len(word)
    r = residue(word)
    y = r + modulus * ((107 - r) * pow(modulus, -1, D) % D)
    need(y >= 107 and y % D == 107, 'wrong original conductor')
    follow(y, word)
    x = (36 * y - 287) // 115
    need(115 * x == 36 * y - 287 and x >= 1, 'not an original integer')
    state = x
    for s in word:
        macro = '1101110' if s == 0 else '1110110'
        for bit in macro:
            need(state % 2 == int(bit), 'wrong literal shortcut parity')
            state = (3 * state + 1) // 2 if state % 2 else state // 2
    need(115 * state == 36 * follow(y, word) - 287, 'macro conjugacy mismatch')
    return (y, x)

def repetition_tests():
    cases, worst, primitive_gcds = (0, None, set())
    sample = None
    for m in range(5):
        for r in range(1, 11):
            for u in product((0, 1), repeat=m):
                au = numerator(u)
                for v in product((0, 1), repeat=r):
                    word = u + v + v
                    if len(set(word)) == 1:
                        continue
                    n = len(word)
                    a = (P ** r - Q ** r) * au + Q ** m * numerator(v)
                    b = P ** m * (P ** r - Q ** r)
                    need(0 <= a <= b, 'periodic value outside [0,1]')
                    content = gcd(a, b)
                    a, b = (a // content, b // content)
                    need(b % 2 == 1, 'lost odd denominator')
                    y = residue(word)
                    follow(y, word)
                    evaluation = b * y - a
                    need(y >= 2 and evaluation > 0, 'zero/negative repetition value')
                    need(evaluation % Q ** n == 0, 'periodic precision failed')
                    need(Q ** n <= evaluation <= y * P ** (m + r), 'exact consumer failed')
                    az, bz = (115 * b, 172 * b - 36 * a)
                    g = gcd(az, bz)
                    need(g % 2 == 1 and az > 0 and (bz > 0), 'original pullback content')
                    primitive_gcds.add(g)
                    slack = log2(y) - (7 * n - log2(P) * (m + r))
                    row = {'m': m, 'r': r, 'word': ''.join(map(str, word)), 'y': str(y), 'slack_bits': slack, 'a': str(a), 'b': str(b), 'original_content': g}
                    if worst is None or slack < worst['slack_bits']:
                        worst = row
                    if m == 0 and r == 10 and (sample is None or slack < sample['slack_bits']):
                        sample = row
                    cases += 1
    partial_cases = 0
    for m in range(3):
        for r in range(1, 6):
            for u in product((0, 1), repeat=m):
                for v in product((0, 1), repeat=r):
                    aa = (P ** r - Q ** r) * numerator(u) + Q ** m * numerator(v)
                    bb = P ** m * (P ** r - Q ** r)
                    g = gcd(aa, bb)
                    aa, bb = (aa // g, bb // g)
                    for extra in range(1, r + 1):
                        word = u + v + v[:extra]
                        y = residue(word)
                        if y < 2:
                            y += Q ** len(word)
                        follow(y, word)
                        value = bb * y - aa
                        need(value > 0 and value % Q ** len(word) == 0, 'partial repeat precision')
                        partial_cases += 1
    return {'square_cases': cases, 'partial_cases': partial_cases, 'minimum': worst, 'm0_r10': sample, 'original_odd_contents_seen': sorted(primitive_gcds)}

def signed_cylinders():
    counts = [0] * 21
    powp = [P ** n for n in range(21)]
    powq = [Q ** n for n in range(21)]

    def visit(n, a, first, last, last_nonzero):
        counts[n] += 1
        if n:
            den = powp[n - 1] * Q
            lower = first * powp[n] - a - powq[n]
            upper = first * powp[n] - a
            need(-den <= lower <= upper <= den, 'signed radius failed')
            need(upper <= 0 if first == 0 else lower >= 0, 'wrong signed chart')
        if n == 20:
            return
        children = []
        for s in (0, 1):
            aa = P * a + D * s * powq[n]
            children.append(aa)
            nnz = last_nonzero
            if n and last != s:
                digit = last - s
                need(nnz is None or digit == -nnz, 'nonzero defects failed to alternate')
                nnz = digit
            visit(n + 1, aa, s if n == 0 else first, s, nnz)
        need(children[0] == P * a, 'left endpoint')
        need(children[1] + powq[n + 1] == P * (a + powq[n]), 'right endpoint')
        need(children[1] <= children[0] + powq[n + 1], 'children do not cover')
    visit(0, 0, None, None, None)
    need(counts == [2 ** n for n in range(21)], 'missing formal words')
    return {'counts_by_length': counts, 'formal_words_tested': sum(counts), 'overlap': str(Fraction(2 * Q - P, P)), 'half_preimages': [str(Fraction(P, 2 * Q)), str(Fraction(2 * Q - P, 2 * Q))]}

def original_fixtures():
    words = [tuple(map(int, w)) for w in ['0' * 20, '1' * 20, '1' + '0' * 19, '0' + '1' * 19, '01' * 10, '01101001100101101001', '00110100011101110010']]
    rows = []
    for word in words:
        y, x = original(word)
        rows.append({'word': ''.join(map(str, word)), 'y': str(y), 'x': str(x)})
    need(follow(128, (0,)) == 243, 'one-step scope witness')
    nonintegral_x = Fraction(36 * 128 - 287, 115)
    need(nonintegral_x.denominator != 1, 'conductor witness accidentally integral')
    return {'literal_positive_lifts': rows, 'wrong_conductor_x': str(nonintegral_x), 'one_sided_radius_near_endpoint': str((1 - Fraction(Q, P) ** 19) / P)}

def controls():
    y = 2
    digits = []
    for _ in range(300):
        s = y % 2
        digits.append(s)
        yn = 3 * ((y - s) // 2) + s
        need(yn > y, 'denominator-two growth')
        y = yn
    need(set(digits) == {0, 1}, 'control lacks both digits')
    denominator_two_terminal_bits = y.bit_length()
    for p in (243, 3125):
        for s in (0, 1):
            need(follow(s, (s,) * 30, p, 128) == s, 'fixed state control')
    signed_cycles = []
    for start in (5, 17):
        y = start
        cycle = [y]
        for _ in range(100):
            y = (3 * y - 1) // 2 if y % 2 else y // 2
            if y == start:
                break
            cycle.append(y)
        need(y == start, 'signed cycle did not close')
        signed_cycles.append(cycle)
    return {'denominator_two_prefix': digits[:40], 'denominator_two_terminal_bits': denominator_two_terminal_bits, 'signed_cycles': signed_cycles, 'ternary_repeat_threshold': log2(243) / 7, 'quinary_repeat_threshold': log2(3125) / 7, 'quinary_real_cylinder_gap': str(Fraction(3125 - 2 * 128, 3125))}

def run():
    report = {'repetition': repetition_tests(), 'signed_cylinders': signed_cylinders(), 'original_fixtures': original_fixtures(), 'controls': controls(), 'scope': 'Finite exact checks and formal real cylinders; no infinite-source theorem.'}
    return report
