"""First test of allowing completion contraction without ordinary descent.

Find a finite actual B-entry and an actual inverse source with lambda<1
but m>=n. No whole D23 tail or divergent fixture is asserted.
"""
from fractions import Fraction as F
from functools import lru_cache

def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2

def depth(x):
    return (x + 1 & -(x + 1)).bit_length() - 1

def local_d23(x):
    ds = []
    for _ in range(3):
        d = depth(x)
        if d not in (2, 3):
            return None
        ds.append(d)
        for _ in range(d + 1):
            x = T(x)
    return ds

@lru_cache(maxsize=2048)
def complete_orbit(n):
    """Return only after a literal repeated state, never at a depth cutoff."""
    rows = {}
    x, p = (n, F(1))
    for t in range(10000):
        if x in rows:
            return rows
        rows[x] = (t, p)
        p *= F(3 if x % 2 else 1, 2)
        x = T(x)
    return None

def forward_candidates():
    checked = targets = 0
    hits = []
    stop = 'range'
    for n in range(3, 100001, 2):
        if n % 3 == 2:
            continue
        x, px = (n, F(1))
        for t in range(300):
            if px < 1:
                break
            ds = local_d23(x)
            if ds:
                targets += 1
                z = F(17 * x - (75 if ds[0] == 2 else 55), 32)
                if not z.denominator == 1:
                    raise RuntimeError('z.denominator == 1')
                z = int(z)
                upper = F(x) / px
                for m in range(n, -(-upper.numerator // upper.denominator)):
                    checked += 1
                    orbit = complete_orbit(m)
                    if orbit is None:
                        stop = 'orbit cap: no exhaustion conclusion'
                        break
                    if z in orbit:
                        ell, py = orbit[z]
                        price = F(17, 32) * px / py
                        if price < 1:
                            hit = dict(original=n, source=m, input_clock=t, input_state=x, local_depths=ds, target=z, output_clock=ell, lambda_value=str(price))
                            hits.append(hit)
                            stop = 'first completion-only source'
                            break
                if stop != 'range':
                    break
            px *= F(3 if x % 2 else 1, 2)
            x = T(x)
        if stop != 'range':
            break
    return dict(hits=hits, candidates=checked, targets=targets, last_input=n, stop=stop, explanation='Every tested candidate orbit closed literally; later cycle hits have larger price.')
