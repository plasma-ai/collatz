"""Exact-arithmetic orbit machinery for the three maps 3x+1 / 3x-1 / 5x+1.

C-norm (unshortened): C(x) = a*x + k for odd x, x/2 for even x.
T-norm (shortened):   T(x) = (a*x + k)/2 for odd x, x/2 for even x.

All certificate-grade arithmetic is exact (int / fractions.Fraction);
floats appear only in display strings and labeled proxies.

Node: main.collatz.gf1 (approach family F8 genfun_divergence).
Rerun: python3 orbits.py  (self-test), or import as a module.
"""

from fractions import Fraction

# The three maps, as (a, k): 3x+1, 3x-1, 5x+1.
MAPS = {"3x+1": (3, 1), "3x-1": (3, -1), "5x+1": (5, 1)}


def c_step(x, a=3, k=1):
    """One C-norm step: odd x -> a*x + k, even x -> x // 2."""
    return a * x + k if x % 2 else x // 2


def t_step(x, a=3, k=1):
    """One T-norm step: odd x -> (a*x + k) // 2, even x -> x // 2."""
    return (a * x + k) // 2 if x % 2 else x // 2


def orbit(n, steps, a=3, k=1, step=c_step):
    """Values [n, C(n), ..., C^steps(n)] -- length steps + 1."""
    vals = [n]
    for _ in range(steps):
        vals.append(step(vals[-1], a, k))
    return vals


def parity_word(vals):
    """Parity word of a value list: 1 = odd (multiply step), 0 = even."""
    return [v % 2 for v in vals]


def odd_density(vals):
    """Fraction of odd values in the list (exact Fraction)."""
    return Fraction(sum(v % 2 for v in vals), len(vals))


def find_cycle(n, a=3, k=1, step=c_step, max_steps=10**6):
    """Exact cycle detection: returns (preperiod s, period p) or None."""
    seen = {}
    x, i = n, 0
    while i <= max_steps:
        if x in seen:
            return seen[x], i - seen[x]
        seen[x] = i
        x = step(x, a, k)
        i += 1
    return None


def cycle_values(n, a=3, k=1, step=c_step, max_steps=10**6):
    """The cycle the orbit of n lands on, as a value list starting at the
    first repeated value. None if no repeat within max_steps."""
    sp = find_cycle(n, a, k, step, max_steps)
    if sp is None:
        return None
    s, p = sp
    vals = orbit(n, s + p, a, k, step)
    return vals[s:s + p]


def affine_over_word(word, a=3, k=1):
    """Compose C-norm steps along a parity word (1 = odd step, 0 = even).

    Returns (A, B, o, e, c): the exact affine map psi(x) = A*x + B with
    A = a^o / 2^e, B = c / 2^e, o odd steps, e even steps, c an integer.
    """
    A, B = Fraction(1), Fraction(0)
    o = e = 0
    for w in word:
        if w == 1:
            A, B = a * A, a * B + k
            o += 1
        else:
            A, B = A / 2, B / 2
            e += 1
    c = B * 2**e
    assert c.denominator == 1, "drift constant must be an integer"
    return A, B, o, e, int(c)


def return_map_data(x0, a=3, k=1, max_steps=10**6):
    """For a value x0 that lies ON a C-norm cycle: the cycle's return-map
    data (word, o, e, q, x*) with psi(x) = (a^o x + c)/2^e, q = a^o/2^e,
    fixed point x* = B/(1-A). Exact. Raises if x0 is not periodic."""
    cyc = cycle_values(x0, a, k, c_step, max_steps)
    assert cyc is not None and x0 in cyc, "x0 must lie on a cycle"
    # rotate the cycle to start at x0
    i = cyc.index(x0)
    cyc = cyc[i:] + cyc[:i]
    word = parity_word(cyc)
    A, B, o, e, c = affine_over_word(word, a, k)
    assert A != 1
    xstar = B / (1 - A)
    q = Fraction(a**o, 2**e)
    assert q == A
    return {"cycle": cyc, "word": word, "o": o, "e": e, "c": c,
            "q": q, "xstar": xstar}


def v_series_at_1(cycle, a=3):
    """V(1) for a purely periodic orbit with contracting multiplier:
    V_n(z) = sum_k (prod_{j<k} C'(a_j)) z^k, C'(x) = a at odd x, 1/2 at
    even x.  At z = 1 and multiplier q < 1 this is (sum of the first-
    period partial products) / (1 - q).  Exact Fraction; requires q < 1."""
    prods, acc = [], Fraction(1)
    for v in cycle:
        prods.append(acc)
        acc *= a if v % 2 else Fraction(1, 2)
    q = acc  # multiplier over one period
    assert q < 1, "V(1) finite only for contracting cycles"
    return sum(prods) / (1 - q)


def abel_mean(cycle):
    """Abel mean lim_{x->1^-} (1-x) F_n(x) for an eventually periodic
    orbit = the cycle's arithmetic mean (exact Fraction)."""
    return Fraction(sum(cycle), len(cycle))


def radius_proxy(vals):
    """[FLOAT PROXY] 1 / lambda_est with lambda_est = (a_N/a_0)^(1/N)
    over the value list -- display-grade only, never certificate-grade."""
    n0, nN, N = vals[0], vals[-1], len(vals) - 1
    lam = (nN / n0) ** (1.0 / N)
    return 1.0 / lam, lam


if __name__ == "__main__":
    # smoke: trivial cycle and the three 3x-1 cycles exist as stated
    assert cycle_values(1) == [1, 4, 2]
    assert cycle_values(1, k=-1) == [1, 2]
    c5, c17 = cycle_values(5, k=-1), cycle_values(17, k=-1)
    assert c5 is not None and len(c5) == 5
    assert c17 is not None and len(c17) == 18
    print("orbits.py smoke OK")
