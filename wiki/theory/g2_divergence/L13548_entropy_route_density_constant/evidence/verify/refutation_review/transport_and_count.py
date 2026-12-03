"""Small-scale checks of the inverse-word identities of Section 7 and of the first-hit count of Section 14.5.

Reviewer's own program; it imports nothing from the frozen evidence.

Part A: for random gap words and odd targets t < 3000, the identities (22) and
(23), and the validity criterion "the recursion x_i = (2^g_i x_(i-1) - 1)/3
gives positive odd integers iff t = off(w) mod 3^d", decided against the
direct recursion.

Part B: two independent routes to the first-hit words at the target 1.
Forward: iterate the Syracuse map from every odd x < X and record the first
hitting time k, the total valuation s and the gap word.  Inverse: depth-first
search of all legal inverse paths from 1 with total valuation at most S_MAX.
For every pair (k, s) with s <= S_MAX and 2^s <= X 3^k, every legal word of
that pair has its source below X, so the number of forward sources with first
hit (k, s) must equal the number of inverse words of that pair whose first
gap is at least 4.  Also checked: every source satisfies x 3^k < 2^s, every
first-hit word has first gap >= 4, distinct words have distinct sources, a
first pair of odd total forces a first gap >= 4, and the word count equals
2^s 3^-k R_k^(k,s)(1) as in (87).
"""

import random
from collections import Counter
from fractions import Fraction as F

FAILURES = []


def check(label, condition):
    print(('ok    ' if condition else 'FAIL  ') + label)
    if not condition:
        FAILURES.append(label)


def degree(w):
    return sum(w)


def weight(w):
    return F(3**len(w), 2**degree(w))


def offset(w):
    total, running = F(0), 0
    for i, g in enumerate(w):
        running += g
        total += F(3**i, 2**running)
    return total


def recursion(w, t):
    """Return the source if the inverse recursion from t stays in positive odd integers, else None."""
    x = t
    for g in w:
        value = 2**g * x - 1
        if value % 3:
            return None
        x = value // 3
        if x <= 0 or x % 2 == 0:
            return None
    return x


# ---------------------------------------------------------------- Part A
rng = random.Random(13548)
words = [tuple(rng.randint(1, 9) for _ in range(rng.randint(1, 6))) for _ in range(400)]
valid_pairs = mismatches = identity_failures = 0
for w in words:
    d, off, wt = len(w), offset(w), weight(w)
    B = off * 2**degree(w)
    assert B.denominator == 1
    for t in range(1, 3000, 2):
        congruent = (2**degree(w) * t - int(B)) % 3**d == 0
        source = recursion(w, t)
        if congruent != (source is not None):
            mismatches += 1
        if source is not None:
            valid_pairs += 1
            if t != wt * source + off:
                identity_failures += 1
check(f'validity <=> t = off(w) mod 3^d on {len(words)} words x 1500 odd targets ({valid_pairs} valid pairs)', mismatches == 0)
check('(22) t = wt(w) src(w,t) + off(w) at every valid pair', identity_failures == 0)
concatenation_failures = 0
for _ in range(2000):
    v, w = rng.choice(words), rng.choice(words)
    if offset(v + w) != offset(v) + weight(v) * offset(w) or weight(v + w) != weight(v) * weight(w):
        concatenation_failures += 1
check('(23) off(vw) = off(v) + wt(v) off(w) and wt(vw) = wt(v) wt(w) on 2000 random pairs', concatenation_failures == 0)

# ---------------------------------------------------------------- Part B
X = 400_000
S_MAX = 40
forward = {}          # source -> (k, s, word read from the target)
for x in range(3, X, 2):
    value, word = x, []
    while value != 1:
        n = 3 * value + 1
        g = (n & -n).bit_length() - 1
        word.append(g)
        value = n >> g
    word.reverse()     # the word read from the target 1 back to the source
    forward[x] = (len(word), sum(word), tuple(word))

check('every forward word has first gap >= 4 (first hit) and is valid at 1 with its own source',
      all(w[0] >= 4 and recursion(w, 1) == x for x, (_, _, w) in forward.items()))
check('every forward source satisfies x 3^k < 2^s (so x < e^(as - bk))',
      all(x * 3**k < 2**s for x, (k, s, _) in forward.items()))
check('distinct forward sources carry distinct words', len({w for _, _, w in forward.values()}) == len(forward))

inverse = Counter()
inverse_sources = {}
toy_pairs = toy_failures = 0
stack = [(1, 0, ())]
while stack:
    x, total, word = stack.pop()
    if word:
        k = len(word)
        if word[0] >= 4:
            inverse[(k, total)] += 1
            inverse_sources.setdefault((k, total), []).append(x)
        if k >= 2 and (word[0] + word[1]) % 2 == 1:
            toy_pairs += 1
            if word[0] < 4:
                toy_failures += 1
    if x % 3 == 0:
        continue
    for g in range(1, S_MAX - total + 1):
        value = 2**g * x - 1
        if value % 3 == 0:
            stack.append((value // 3, total + g, word + (g,)))
check(f'a first pair of odd total forces a first gap >= 4 ({toy_pairs} legal words with such a first pair)', toy_failures == 0)

forward_counts = Counter((k, s) for k, s, _ in forward.values())
compared = [(k, s) for (k, s) in set(inverse) | set(forward_counts) if s <= S_MAX and 2**s <= X * 3**k]
disagreements = [(key, inverse[key], forward_counts[key]) for key in compared if inverse[key] != forward_counts[key]]
words_compared = sum(inverse[key] for key in compared)
check(f'(k,s) counts agree on {len(compared)} pairs with s <= {S_MAX}, 2^s <= X 3^k ({words_compared} first-hit words)',
      not disagreements)
if disagreements:
    print('      disagreements:', disagreements[:10])
check('inverse first-hit words of one pair have distinct sources',
      all(len(set(v)) == len(v) for v in inverse_sources.values()))

# (87) at small scale: the number of words equals 2^s 3^-k R_k^(k,s)(1) restricted to first gap >= 4,
# with R computed as 3^k P(Y_k = 1 mod 3^k, L_k = s, g_1 >= 4) by a residue dynamic programme.
def selected_density(k, s):
    modulus = 3**k
    states = {(0, 0): F(1)}          # (total, offset numerator 2^total Y mod 3^k) -> probability
    for i in range(k):
        new = {}
        for (total, numerator), probability in states.items():
            for g in range(4 if i == 0 else 1, s - total - (k - i - 1) + 1):
                key = (total + g, (numerator * 2**g + 3**i) % modulus)
                new[key] = new.get(key, F(0)) + probability / 2**g
        states = new
    return 3**k * states.get((s, 2**s % modulus), F(0))


sample = sorted(key for key in compared if key[0] <= 7)[:25]
check(f'(87) words = 2^s 3^-k R_k^(k,s)(1) on {len(sample)} small pairs',
      all(inverse[(k, s)] == F(2**s, 3**k) * selected_density(k, s) for k, s in sample))

print(f'      odd sources 3 <= x < {X}: {len(forward)}; largest first-hit length {max(k for k, _, _ in forward.values())}')
print()
print('FAILURES:', FAILURES if FAILURES else 'none')
raise SystemExit(1 if FAILURES else 0)
