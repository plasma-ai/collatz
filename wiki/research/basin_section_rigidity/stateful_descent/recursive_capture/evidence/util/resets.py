"""First test of covering packet exponents by complete cross-center heads.

For fixed q and binary depth B, enumerate every possible exponent class,
compile all reduced zero heads at each visited negative shadow, and retain
actual guard cylinders. Uncovered classes are unknown, never refutations.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
import sys
p = Path(__file__).resolve().parents[3] / 'shadow_grammar/exact_cofactors/head_compiler/evidence/util/zero_decoder.py'
spec = importlib.util.spec_from_file_location('Z', p)
Z = importlib.util.module_from_spec(spec)
spec.loader.exec_module(Z)

def need(test, reason):
    if not test:
        raise RuntimeError(reason)

def value(word, x, literal=False):
    for c in word:
        if literal:
            need(x.denominator == 1 and x >= 0, 'integer forward state')
            need(x.numerator % 2 == 1 if c == 'o' else x.numerator % 4 == (0 if c == 'u' else 2), 'binary guard')
        x = (3 * x + 1) / 2 if c == 'o' else 3 * x / 4 if c == 'u' else (x - 2) / 4
    return x

def inverse(word, x, literal=False):
    for c in word:
        if literal:
            need(x.denominator == 1 and x >= 0, 'integer inverse state')
            if c != 'P':
                need(x.numerator % 3 == (0 if c == 'U' else 2), 'ternary guard')
        x = 4 * x + 2 if c == 'P' else 4 * x / 3 if c == 'U' else (2 * x - 1) / 3
    return x
cache = {}

def compile_head(g):
    if g in cache:
        return cache[g]
    v = -(value(g, F(-3)) + 1)
    if v >= 0:
        cache[g] = None
        return None
    d = v.denominator.bit_length() - 1
    heads = Z.spectrum(-v.numerator, d)
    if not heads:
        cache[g] = None
        return None
    ah = max(heads)
    H = heads[ah]
    ag = sum((c != 'p' for c in g))
    bg = sum((1 if c == 'o' else 2 for c in g))
    gamma = F(3 ** ag * 2 ** d, 2 ** bg * 3 ** ah)
    need(inverse(H, value(g, F(-3))) == -1, 'cross-center head')
    need(inverse(H, value(g, F(0))) + 1 == 3 * gamma, 'reset slope')
    result = dict(g=g, H=H, d3=ag - ah, e2=bg - d, b=bg, gamma=str(gamma))
    cache[g] = result
    return result

def run(q, B):
    need(q in (12, 60) and B >= 5, 'scope of period and valuation formulas')
    period = 2 ** (B - 5)
    covered = 0
    misses = []
    rules = {}
    checked = 0
    for residue in range(period):
        x = (q * pow(9, residue, 2 ** B) - 3) % 2 ** B
        g = ''
        b = 0
        hit = None
        while b < B:
            c = 'o' if x % 2 else 'u' if x % 4 == 0 else 'p'
            step = 1 if c == 'o' else 2
            if b + step > B:
                break
            g += c
            b += step
            x = (3 * x + 1) // 2 if c == 'o' else 3 * x // 4 if c == 'u' else (x - 2) // 4
            hit = compile_head(g)
            if hit is not None:
                need(hit['e2'] == 2, 'packet makes dyadic reset integral')
                break
        if hit is None:
            misses.append(residue)
            continue
        covered += 1
        if g not in rules:
            minimum_r = max(1, (-1 - hit['d3'] + 1) // 2, hit['d3'] - hit['e2'] + 2)
            rule_period = 2 ** max(0, hit['b'] - 5)
            r = residue % rule_period
            if r < minimum_r:
                r += (minimum_r - r + rule_period - 1) // rule_period * rule_period
            X = q * 9 ** r - 3
            n = q * 8 ** r - 3
            z = inverse(hit['H'], value(g, F(X), True), True)
            K = 2 * r + 1 + hit['d3']
            need(K >= 0 and z.denominator == 1 and ((z.numerator + 1) % 3 ** K == 0), 'unbounded inverse-tail guard')
            m = (z.numerator + 1) // 3 ** K * 2 ** K - 1
            need(0 <= m < n, 'unchanged original payment')
            rules[g] = dict(**hit, residue=residue % rule_period, period=rule_period, minimum_r=minimum_r, tested_r=r)
            checked += 1
    return dict(q=q, B=B, exponent_period=period, covered=covered, uncovered=len(misses), first_uncovered=misses[:32], unique_rules=len(rules), literal_rule_replays=checked, rules=list(rules.values()))
B = int(sys.argv[1]) if len(sys.argv) > 1 else 16
for q in (12, 60):
    result = run(q, B)
    print(json.dumps(result), flush=True)
