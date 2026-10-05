"""Grader spot-check for L2 as of 2026-09-18. Independent of both author and
reviewer code: the affine composite is represented as an explicit 2x2
integer matrix product (numerator/denominator pair), not iterated on a
Fraction; (c) is checked by an adjacent-swap exchange argument rather than
by enumeration of extrema; (d) is checked on the enumerated periodic
points of T^n for small n."""
import sys
from fractions import Fraction
from itertools import combinations, product

def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2

# Step 1: cycle equation. Compose the affine maps x -> (3^v x + v)/2 as
# (A x + B) / 2^n with A, B integers built from the word by matrix product.
def affine_of_word(word):
    A, B, D = 1, 0, 1          # current map x -> (A x + B) / D
    for v in word:
        # new map: y -> (3^v y + v)/2 applied after (A x + B)/D
        # = (3^v A x + 3^v B + v D) / (2 D)
        A, B, D = 3 ** v * A, 3 ** v * B + v * D, 2 * D
    return A, B, D

fails = []
def check(name, ok, detail=''):
    print(('  [ok] ' if ok else '  [FAIL] ') + name + (f' -- {detail}' if detail and not ok else ''))
    if not ok:
        fails.append(name)

# Cycle equation on every periodic point of T^n with |x| <= 3000, n <= 12,
# via direct enumeration; rho from the matrix product, k from word.
bad = ''
count = 0
for n in range(1, 13):
    for x in range(-3000, 3001):
        if x == 0:
            continue
        y = x
        trav = []
        for _ in range(n):
            trav.append(y)
            y = T(y)
        if y != x:
            continue
        word = tuple(t % 2 for t in trav)
        k = sum(word)
        A, B, D = affine_of_word(word)
        assert A == 3 ** k and D == 2 ** n
        # closed loop: x = (A x + B)/D  <=>  x (D - A) = B
        rho_pos = sum(3 ** (k - i) * 2 ** q for i, q in
                      enumerate([j for j, v in enumerate(word) if v], start=1))
        if not (x * (2 ** n - 3 ** k) == B == rho_pos and k >= 1
                and ((2 ** n > 3 ** k) if x > 0 else (2 ** n < 3 ** k))):
            bad = f'n={n} x={x} word={word}'
        count += 1
check(f'cycle equation + (a) + (b) on all {count} periodic (x, n) pairs, '
      f'n <= 12, |x| <= 3000, rho via matrix product and positional sum', not bad, bad)

# Step 2: (c) via the exchange argument. Moving one odd position q_i up by
# one (keeping admissibility) strictly increases rho; hence the minimum is
# all-first, the maximum all-last, and each is the unique extremizer since
# any other set can be moved strictly toward it. Verify the monotone step
# and the closed forms exhaustively for n <= 11, and check the closed forms.
bad = ''
for n in range(1, 12):
    for k in range(0, n + 1):
        first = tuple(range(k)); last = tuple(range(n - k, n))
        def rho(q):
            return sum(3 ** (k - i) * 2 ** q[i - 1] for i in range(1, k + 1))
        if rho(first) != 3 ** k - 2 ** k or rho(last) != 2 ** (n - k) * (3 ** k - 2 ** k):
            bad = f'closed form n={n} k={k}'; break
        for q in combinations(range(n), k):
            q = list(q)
            for i in range(k):
                q2 = q[:]; q2[i] += 1
                if q2[i] <= n - 1 and (i == k - 1 or q2[i] < q[i + 1]):
                    if not rho(tuple(q2)) > rho(tuple(q)):
                        bad = f'exchange n={n} k={k} q={q} i={i}'; break
            if bad: break
        if bad: break
    if bad: break
check('(c): every admissible unit move of one position strictly raises rho '
      '(so all-first / all-last are the unique min / max) and both closed '
      'forms hold, n <= 11, k = 0..n', not bad, bad)

# Step 3: (d) x_min odd and q_1 = 0 on every positive minimal-period cycle
# found among periodic points with |x| <= 10^5; also record even negative minima.
pos_cycles, neg_even_min = [], set()
seen = set()
for x in range(1, 100001):
    if x in seen: continue
    y, steps = T(x), 1
    while y != x and steps < 5000 and abs(y) < 10 ** 12:
        y = T(y); steps += 1
    if y == x:
        cyc = [x]; y = T(x)
        while y != x: cyc.append(y); y = T(y)
        seen.update(cyc); pos_cycles.append(cyc)
for x in range(-100000, 0):
    if x in seen: continue
    y, steps = T(x), 1
    while y != x and steps < 5000 and abs(y) < 10 ** 12:
        y = T(y); steps += 1
    if y == x:
        cyc = [x]; y = T(x)
        while y != x: cyc.append(y); y = T(y)
        seen.update(cyc)
        if min(cyc) % 2 == 0: neg_even_min.add(min(cyc))
ok = len(pos_cycles) >= 1
for cyc in pos_cycles:
    m = min(cyc); rot = cyc[cyc.index(m):] + cyc[:cyc.index(m)]
    word = tuple(t % 2 for t in rot); k = sum(word); n = len(rot)
    A, B, D = affine_of_word(word)
    ok &= m % 2 == 1 and word[0] == 1 and D - A > 0 and Fraction(B, D - A) == m
    ok &= Fraction(3 ** k - 2 ** k, D - A) <= m <= Fraction(2 ** (n - k) * (3 ** k - 2 ** k), D - A)
check(f'(d) on positive cycles with an element <= 1e5 ({[min(c) for c in pos_cycles]}): '
      f'odd minimum, q_1 = 0, value formula, transported bounds', ok)
check(f'(d) scope: negative cycles with even minima exist ({sorted(neg_even_min)})',
      neg_even_min == {-10, -136})

# Step 4: remark (integrality forces parity match) and closing sentence:
# realizer of (1,1,0) is -5; and for n <= 10 every nonzero integral realizer
# is a true T^n-periodic point with matching word.
A, B, D = affine_of_word((1, 1, 0))
check('closing sentence witness: realizer of (1,1,0) is the integer -5, not in Z+',
      Fraction(B, D - A) == -5)
bad = ''
for n in range(1, 11):
    for word in product((0, 1), repeat=n):
        k = sum(word)
        if 2 ** n == 3 ** k: continue
        A, B, D = affine_of_word(word)
        r = Fraction(B, D - A)
        if r.denominator != 1 or r == 0: continue
        x = int(r); y = x; tw = []
        for _ in range(n):
            tw.append(y % 2); y = T(y)
        if y != x or tuple(tw) != word:
            bad = f'n={n} word={word} x={x}'; break
    if bad: break
check('remark: every nonzero integral realizer (n <= 10) is T^n-periodic with '
      'true parities equal to the word', not bad, bad)

# Finding 1 check: for a positive cycle, 2^n > 3^k forces k < n.
check('finding 1 premise: 2^n > 3^k with k >= 1 implies k < n (3^k >= 2^k)',
      all(not (2 ** n > 3 ** k) for n in range(1, 60) for k in range(n, n + 1)))

print('FAILS:', fails) if fails else print('GRADER SPOT-CHECKS PASS')
sys.exit(1 if fails else 0)
