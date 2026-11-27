"""Exact author checks for the rate audit and the two-step source price.

This does not test convergence by a time cutoff.  Every result with an
all-horizon quantifier is supplied by the analytic claim proofs.
"""

from fractions import Fraction as F
import json



def ceil_log2_ratio(a, b):
    if a <= b:
        return 0
    k = a.bit_length() - b.bit_length()
    return k if a <= (b << k) else k + 1


def prefix(m, n, multiplier=3, sign=1):
    x, o = m, 0
    for _ in range(n):
        if x & 1:
            x = (multiplier * x + sign) // 2
            o += 1
        else:
            x //= 2
    return x, o


def window(n, h, multiplier=3):
    q, d = multiplier**h, 1 << n
    if q <= d:
        return None
    j = ceil_log2_ratio(q, d)
    return j, j * q, d


def actual_cost(x, o, A, D, weight=6):
    return weight**o * max(0, A - D * x)


def two_step_price(y, o, A, D, n, multiplier=3, weight=6):
    """Unconditional head upper price; no parent S6 or suffix filter.

    y is the actual endpoint at time n-1.  A/D is the child radius
    at time n+1. Keep the odd +1, positive zero lift, height, and both
    candidate endpoint parities. The candidate first branch may be wrong
    for y, which enlarges the set. Actual choices are always included.
    """
    best, witness = 0, None
    for a in (0, 1):
        height = o + a
        q = multiplier**height
        lower = (multiplier**a * y + a + 1) // 2
        for parity in (0, 1):
            r = lower + ((parity - lower) % 2)
            if height and r % multiplier == 0:
                r += 2
            if r > q:
                continue
            x = (multiplier * r + 1) // 2 if parity else r // 2
            value = actual_cost(x, height + parity, A, D, weight)
            if value > best:
                best, witness = value, [a, parity, r]
    # Continuous relaxation, retaining both affine carries. For the
    # mixed words, odd/even has the smaller endpoint (3*y+1)/4.
    continuous4 = weight**o * max(
        max(0, 4 * A - D * y),
        weight * max(0, 4 * A - D * (multiplier * y + 1)),
        weight**2 * max(
            0, 4 * A - D * (multiplier**2 * y + multiplier + 2)
        ),
    )
    if 4 * best > continuous4:
        raise AssertionError("continuous price does not dominate")
    return best, witness, continuous4


def rate_window_checks():
    # Integer L=floor(log2 lambda) version of Theorem E(i). The
    # assertions are exactly the inequalities consumed by its proof.
    checked = 0
    for n in range(1, 161):
        for o in range(n + 1):
            p, d = 3**o, 1 << n
            if p <= d:
                continue
            L = ceil_log2_ratio(p, d) - 1
            for C in (1, 2, 3, 7, 10):
                if L < max(4, 8 * C):
                    continue
                kappa, q = 0, 1
                while 3 * q * 4 * C <= L:
                    kappa, q = kappa + 1, q * 3
                if kappa > o:
                    raise AssertionError("negative chosen height")
                h = o - kappa
                j, _, _ = window(n, h)
                if not (2 * j >= L and j <= L + 1):
                    raise AssertionError("window scale bound")
                if not (2 * q * C <= j and 24 * q * C > j):
                    raise AssertionError("source term lower bound")
                checked += 1
    return checked


def controls():
    rows = []
    for m, n, a, sign in ((1, 2, 5, 1), (7, 4, 5, 1), (5, 31, 3, -1)):
        x, o = prefix(m, n, a, sign)
        j = ceil_log2_ratio(a**o, 1 << n)
        theta = F((1 << n) * x, a**o)
        rows.append(dict(m=m, n=n, a=a, sign=sign, x=x, o=o, j=j,
                         theta=str(theta), bit=theta >= j,
                         half_bit=2 * theta >= j))
    if rows[0]["half_bit"] or rows[0]["bit"]:
        raise AssertionError("five-map all-odd counterexample disappeared")
    x, o = prefix(7, 33, 5)
    j, A, D = window(33, 21, 5)
    five = F(actual_cost(x, o, A, D, 10), A * 10**21)
    if five <= F(1, 2):
        raise AssertionError("five control does not defeat a constant budget")
    rows.append(dict(a=5, m=7, n=33, h=21, j=j, own=str(five)))
    x, o = prefix(5, 300, 3, -1)
    j, A, D = window(300, 191)
    minus = F(actual_cost(x, o, A, D), A * 6**191)
    X = 3 * 2**3
    sector_bound = 3 * X**3 * (3*X+2)
    if j != 3 or minus <= sector_bound:
        raise AssertionError("minus control does not defeat sector bound")
    rows.append(dict(a=3, sign=-1, m=5, n=300, h=191, j=j,
                     own=str(minus), positive_map_sector_bound=sector_bound))
    for H in (10, 22, 55, 80, 128):
        m = 2**H - 1
        x, o = prefix(m, H)
        for h in range(H+1):
            w = window(H, h)
            if w is not None:
                _, A, D = w
                if actual_cost(x, o, A, D):
                    raise AssertionError("all-odd source price not retained")
    rows.append(dict(all_odd_horizons=[10,22,55,80,128], all_own_terms=0))
    return rows


def scalar_induction_counterexample():
    # A formal single source-slot profile, not an actual source prefix.
    # Keeping its integer endpoint and both subsequent actual parities
    # does not make its earlier state a literal Collatz prefix.
    N, o, y = 20, 17, 435
    parent = []
    for h in range(N + 1):
        w = window(N, h)
        if w is None:
            continue
        j, A, D = w
        ratio = F(actual_cost(y, o, A, D), A * 6**h)
        if ratio >= F(1, 2):
            raise AssertionError("formal parent fails a premise")
        parent.append([h, j, str(ratio)])
    x1 = (3*y+1)//2
    if not (y & 1 and x1 & 1):
        raise AssertionError("two odd steps")
    x2 = (3*x1+1)//2
    h = 19
    j, A, D = window(N+2, h)
    child = F(actual_cost(x2, o+2, A, D), A*6**h)
    if child <= F(1, 2):
        raise AssertionError("scalar induction counterexample lost")
    return dict(N=N, o=o, y=y, formal_theta=str(F((1<<N)*y, 3**o)),
                parent=parent, child_N=N+2, child_h=h, child_j=j,
                child_endpoint=x2, child_ratio=str(child))


def local_price_tests():
    # First test at the brief's fixed horizons and longer fixed prefixes.
    # Bounded endpoint sectors j<=20 require only <=8000 original sources.
    # No 2^n word census and no optimizer is used.
    rows = []
    for N in (11, 13, 22, 55, 120, 240, 400):
        n = N - 1
        windows = [(h, *window(N, h)) for h in range(N + 1)
                   if window(N, h) is not None and window(N, h)[0] <= 20]
        maximum_source = max(j**3 for _, j, _, _ in windows)
        old = [None] + [prefix(m, n - 1) for m in range(1, maximum_source + 1)]
        for h, j, A, D in windows:
            literal = relaxed = continuous4 = original16 = 0
            for m in range(1, j**3 + 1):
                y, o = old[m]
                x, new_o = y, o
                for _ in range(2):
                    if x & 1:
                        x = (3 * x + 1) // 2
                        new_o += 1
                    else:
                        x //= 2
                value = actual_cost(x, new_o, A, D)
                price, _, cont4 = two_step_price(y, o, A, D, n)
                if value > price:
                    raise AssertionError("actual source not dominated")
                literal += value
                relaxed += price
                continuous4 += cont4
                if 17 <= m <= 32:
                    original16 += value
            den = A * 6**h
            # Rational source tail, with fifth power checked exactly.
            p = next(p for p in range(1, 1001) if j * p**5 >= 1000**5)
            tail = F(5 * p, 16000)
            row = dict(N=N, h=h, j=j, M=j**3,
                       literal=str(F(literal, den)),
                       local_price=str(F(relaxed, den)),
                       continuous=str(F(continuous4, 4 * den)),
                       tail=str(tail),
                       local_plus_tail=str(F(relaxed, den) + tail),
                       passes=F(relaxed, den) + tail < F(1, 2),
                       I16_head=str(F(original16, den)))
            rows.append(row)
        worst = max((r for r in rows if r["N"] == N),
                    key=lambda r: F(r["local_plus_tail"]))
        print(json.dumps({"worst": worst}), flush=True)
    return rows


def exact_local_identity():
    # The carry-free continuous max has an exact three-hinge expansion.
    for z_num in range(0, 1001):
        z = F(z_num, 500)
        direct = max(max(0, 1-z), 6*max(0, 1-3*z), 36*max(0, 1-9*z))
        hinged = (max(0, 1-z) + 17*max(0, F(5,17)-z)
                  + 306*max(0, F(5,51)-z))
        if direct != hinged:
            raise AssertionError("three-hinge identity")
