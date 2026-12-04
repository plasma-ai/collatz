"""Replay original-priced reverse words and complete small hybrid covers."""
import json
from fractions import Fraction
from pathlib import Path

from .blocks import affine, native, replay
from .common import A0, DA, need, update, word
from .reverse_search import actual_anchor, anchor_tree, negative_tree

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
N0, DN = 181549864782, 188286357654


def reverse_certificates():
    rows = json.loads((ASSETS / 'reverse.json').read_text())
    need('47 distinct fixed original witnesses', len(rows) == 47
         and len({r['j'] for r in rows}) == 47)
    need('source anchor affine word', affine('110'*10+'0111')
         == (3**23, 2**34, 366562937207))
    guards = []
    for row in rows:
        j, k, s, c = (row[x] for x in ('j', 'k', 's', 'c'))
        need('original parameter domain', 0 <= j < 400)
        native_word = ''.join('1'+'0'*(a-1) for a in reversed(row['word']))
        need('inverse word affine identity', affine(native_word) == (3**k, 2**s, c))
        modulus = 2**(s+3)*3**k
        x = pow(2, N0+DN*j, modulus)
        numerator = 2**(s+2)*x-5*2**s-c
        need('actual original ternary legality', numerator % 3**k == 0)
        donor_residue = (numerator//3**k) % 2**(s+3)
        final = replay(donor_residue, native_word)
        need('native meeting residue', final % 8 == (4*x-5) % 8)
        price_slope = Fraction(2**36, 3**23)-Fraction(2**(s+2), 3**k)
        price_constant = Fraction(17*2**30, 3**23)-5+Fraction(5*2**s+c, 3**k)
        need('strict same-original price', price_slope >= 0
             and price_slope*2**1024+price_constant > 0)
        need('positive donor for every original size',
             Fraction(2**(s+2)*2**1024-5*2**s-c, 3**k) > 0)
        exponent = max(k-24, 0)
        period = 3**exponent
        need('whole ternary guard preserves integrality', pow(2, DN*period, 3**k) == 1)
        guards.append((exponent, j % period))
    minimal = []
    for exponent, residue in sorted(set(guards)):
        if not any(e <= exponent and residue % 3**e == r for e, r in minimal):
            minimal.append((exponent, residue))
    mass = sum((Fraction(1, 3**e) for e, _ in minimal), Fraction(0))
    need('exact prefix-free guard density', mass == Fraction(6388519573, 94143178827))
    print('47 native reverse certificates, original prices and exact guard density checked')


def binary_guard(j, length):
    x = (pow(3, A0+DA*j, 2**(length+2))-10) % 2**(length+2)
    pairs = [(d, 10*3**d-1 if d >= 0 else 10-3**(-d))
             for d in range(-length, length+1)]
    for _ in range(length):
        pairs = [update(e, c, x & 1)[:2] for e, c in pairs]
        x = native(x)
        if (0, 0) in pairs:
            return True
    return False


def main():
    reverse_certificates()
    negative = negative_tree()
    need('finite negative-germ test coverage', len(negative) == 24
         and max(r['count'] for r in negative) == 27)
    common = anchor_tree()
    need('complete common-ternary finite search', common['total'] == 216793
         and common['cheaper_than_original'] == []
         and (common['cheapest']['k'], common['cheapest']['s'], common['cheapest']['c'])
         == (23, 34, 366562937207))
    failure = actual_anchor(0, precision=256, ceiling=8192, node_cap=1000000)
    need('complete bounded-coefficient failure on prescribed j=0',
         failure['paid'] is None and failure['complete'] and failure['count'] == 45943
         and failure['leaves'] == dict(precision=0, divisible3=15346, ceiling=2007))
    # Also reproduce the exact finite panel, so failure counts do not rely on logs.
    panel = [actual_anchor(j, precision=192, ceiling=512) for j in range(400)]
    need('complete finite reverse panel', sum(r['paid'] is not None for r in panel) == 47
         and max(r['count'] for r in panel) == 7581
         and all(r['leaves']['precision'] == 0 for r in panel)
         and all(r.get('complete', True) for r in panel))
    paid = [binary_guard(j, 14) for j in range(1024)]
    need('complete binary and mixed finite periods', sum(paid) == 5
         and sum(paid[j % 1024] or j % 27 == 25 for j in range(27*1024)) == 1154
         and not paid[0])
    originals = json.loads((ASSETS / 'first_centers.json').read_text())
    need('complete retained first-center panel', [r['k'] for r in originals] == [4, 5, 7, 11, 19])
    for row in originals:
        a, k, valuation = A0+DA*row['j'], row['k'], row['valuation']
        q = 3**k-2**(k+1)
        p = 9*q-2**k
        need('exact positive-source resonance', a > 2
             and k == 2+((a-2) & -(a-2)).bit_length()-1)
        need('exact first-center valuation', (q*pow(3, a, 2**(valuation+1))-p)
             % 2**(valuation+1) == 2**valuation)
        t, d = row['merger']
        source = word(pow(3, a, 2**(t+2)), -10, t)
        donor = word(pow(3, a+d, 2**(t+2)), -1, t)
        need('first-center actual merger and price', source[:2] == (d+donor[0], donor[1])
             and 1 <= a+d < 3*(a-2)//2-1)
    e, c = 1, 29
    for p in (1, 1):
        e, c, _ = update(e, c, p)
    need('native Lyapunov counterexample initial state', (e, c) == (0, 21))
    need('native Lyapunov counterexample next state', update(e, c, 1)[:2] == (-1, 31))
    print('bounded inverse failures, mixed guards, first-center payments and actual potential increase checked')
