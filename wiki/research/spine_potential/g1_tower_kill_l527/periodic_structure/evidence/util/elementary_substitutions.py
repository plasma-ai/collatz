"""First tests for return-block commutator conservation and clock ordering."""

from math import gcd
from random import Random


from checks import check


def data(w, q):
    s = a = 0
    for k in w:
        s = q * s + (1 << a)
        a += k
    return s, (1 << a) - q ** len(w), 1 << a, q ** len(w)


def commutator(a, b, q):
    sa, da, _, _ = data(a, q)
    sb, db, _, _ = data(b, q)
    return sa * db - sb * da


def smooth_free(n, q):
    n = abs(n)
    if not n:
        return 0
    while (g := gcd(n, 2 * q)) > 1:
        n //= g
    return n


rng = Random(10762)
checked = 0
for q in (3, 5, 9, 27, 81):
    for _ in range(80):
        a = tuple(rng.randrange(1, 7) for _ in range(rng.randrange(1, 5)))
        b = tuple(rng.randrange(1, 7) for _ in range(rng.randrange(1, 5)))
        c0 = commutator(a, b, q)
        if not c0:
            continue
        cf = smooth_free(c0, q)
        for _ in range(12):
            c = commutator(a, b, q)
            sa, da, xa, ya = data(a, q)
            sb, db, xb, yb = data(b, q)
            variants = (
                ((a + b, b), yb * c),
                ((b + a, b), xb * c),
                ((a, a + b), xa * c),
                ((a, b + a), ya * c),
                ((b, a), -c),
            )
            for (u, v), expected in variants:
                check(commutator(u, v, q) == expected, "Commutator recurrence")
            (a, b), _ = rng.choice(variants)
            for w in (a, b):
                sw, dw, _, _ = data(w, q)
                check(cf % gcd(sw, dw) == 0, "Unimodular gcd conservation")
                checked += 1

print("unimodular numerator-gcd cases:", checked, flush=True)

# Equal-clock rational seed witnesses retained on the research page.
fixtures = (
    (3, (1, 1, 2, 1, 2, 2, 1, 3), (4, 1, 1, 1, 2, 1, 1, 2)),
    (9, (3, 4, 2, 5, 3, 2, 2, 4, 5, 2, 3),
     (4, 4, 3, 5, 5, 4, 2, 2, 2, 2, 2)),
    (5, (1, 4), (4, 1)),
    (3, (1, 2), (2, 1)),
)
for q, a, b in fixtures:
    seed_a, seed_b = a, b
    sa, da, x, y = data(a, q)
    sb, db, _, _ = data(b, q)
    check(da == db and len(a) == len(b), "Unequal fixture clocks")
    c = commutator(a, b, q)
    check(abs(c) * 2 * (q - 1) < abs(x - y) * x * y,
          "Seed commutator size")
    sizes = (1, 1)
    records = []
    for _ in range(6):
        a, b = a + b, a
        sizes = (sizes[0] + sizes[1], sizes[0])
        sw, dw, _, _ = data(a, q)
        if sizes[0] >= 3:
            check(abs(dw) > abs(c), "Equal-clock denominator domination")
            check(gcd(sw, dw) < abs(dw), "Unexpected integer Fibonacci closure")
        records.append((sizes[0], gcd(sw, dw), abs(dw).bit_length()))
    print({"Q": q, "seed_lengths": (len(seed_a), len(seed_b)),
           "commutator": c, "fibonacci_gcd_records": records}, flush=True)
