"""Exact first test of the two-sided binary-macro residue restriction.

This is a finite annular census, not an asymptotic independence claim.
All minima are recomputed; no cached success or minimum is consumed.
"""

from __future__ import annotations

from bisect import bisect_left
from fractions import Fraction as F

P, Q, D = 243, 128, 115


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def power_floor(base, bound):
    e, value = 0, 1
    while value * base <= bound:
        e, value = e + 1, value * base
    return e, value


def residues(n, future):
    # Q*y_next=P*y-D*s, s in {0,1}. Past uses the inverse branch.
    base, unit, deposit = (Q, P, D) if future else (P, Q, -D)
    mod = base**n
    ans = [0]
    for i in range(n):
        coefficient = deposit * base**i * pow(unit, -i - 1, mod) % mod
        ans += [(x + coefficient) % mod for x in ans]
    require(len(set(ans)) == 2**n, 'distinct word cylinders')
    return sorted(ans)


def check_path(y, length, future):
    x = y
    letters = []
    for _ in range(length):
        base, unit, deposit = (Q, P, -D) if future else (P, Q, D)
        bit = x % base
        if bit not in (0, 1):
            return False, letters, x
        require((unit * x + deposit * bit) % base == 0, 'integral transition')
        x = (unit * x + deposit * bit) // base
        letters.append(bit)
    return True, letters, x


def census(K, own_scale=True):
    lo, hi = 2**K, 2 ** (K + 1)
    h, a = power_floor(P, lo)
    k, b = power_floor(Q, lo)
    if not own_scale:
        # Product conductors at, rather than the square of, the size of y.
        h //= 2
        k //= 2
        a, b = P**h, Q**k
    past, future = residues(h, False), residues(k, True)
    inverse = pow(a, -1, b)
    modulus = a * b
    hits, legal_hits = [], []
    total, legal_total = 0, 0
    for left in past:
        for right in future:
            r = left + a * ((right - left) * inverse % b)
            first = r + max(0, (lo - r + modulus - 1) // modulus) * modulus
            if first >= hi:
                continue
            count = 1 + (hi - first - 1) // modulus
            total += count
            # y=(115*z+172)/36 at a macro endpoint iff y=107 mod115.
            legal_first = (
                first + ((107 - first) * pow(modulus, -1, 115) % 115) * modulus
            )
            legal_count = max(0, 1 + (hi - legal_first - 1) // (115 * modulus))
            legal_total += legal_count
            if len(hits) < 20:
                hits.append(first)
            if legal_count and len(legal_hits) < 20:
                legal_hits.append(legal_first)
            require(check_path(first, h, False)[0], 'past membership')
            require(check_path(first, k, True)[0], 'future membership')
            if legal_count:
                require((36 * legal_first - 172) % 115 == 0, 'original z lattice')
    return dict(
        K=K,
        h=h,
        k=k,
        modulus=modulus,
        pairs=len(past) * len(future),
        count=total,
        original_lattice_count=legal_total,
        examples=sorted(hits),
        original_lattice_examples=sorted(legal_hits),
    )


def small_crosscheck():
    for h in range(1, 3):
        for k in range(1, 3):
            left, right = set(residues(h, False)), set(residues(k, True))
            for y in range(20000):
                require(
                    (y % P**h in left) == check_path(y, h, False)[0], 'past brute check'
                )
                require(
                    (y % Q**k in right) == check_path(y, k, True)[0],
                    'future brute check',
                )


def minimum(h, k, original=True):
    a, b = P**h, Q**k
    c, target = (115, 107) if original else (1, 0)
    a_big = a * c
    inv = pow(a_big, -1, b)
    future = sorted((r * inv % b) for r in residues(k, True))
    best = None
    for left in residues(h, False):
        if c > 1:
            left += a * ((target - left) * pow(a, -1, c) % c)
        cut = left * inv % b
        index = bisect_left(future, cut)
        for delta in range(min(3, len(future))):
            candidate = left + a_big * (
                (future[(index + delta) % len(future)] - cut) % b
            )
            if candidate <= 1:
                continue
            if best is None or candidate < best:
                best = candidate
    require(best is not None, 'nontrivial residue exists')
    require(
        check_path(best, h, False)[0] and check_path(best, k, True)[0],
        'selected residue replay',
    )
    if original:
        require(best % 115 == 107, 'original lattice')
    if h <= 4 and k <= 4:
        brute = []
        for left in residues(h, False):
            if c > 1:
                left += a * ((target - left) * pow(a, -1, c) % c)
            for right in residues(k, True):
                val = left + a_big * ((right - left) * inv % b)
                if val > 1:
                    brute.append(val)
        require(best == min(brute), 'successor search equals exhaustive CRT')
    return best


def below(h, k, bound):
    a, b = P**h, Q**k
    abig = 115 * a
    inv, lattice_inv = pow(abig, -1, b), pow(a, -1, 115)
    future = sorted(r * inv % b for r in residues(k, True))
    found = []
    for left in residues(h, False):
        left += a * ((107 - left) * lattice_inv % 115)
        if left >= bound:
            continue
        cut = left * inv % b
        index = bisect_left(future, cut)
        for j in range(len(future)):
            d = (future[(index + j) % len(future)] - cut) % b
            candidate = left + abig * d
            if candidate >= bound:
                break
            for lift in range(candidate, bound, abig * b):
                if lift > 1:
                    found.append(lift)
    return sorted(found)


def minima(n):
    a, b = P**n, Q**n
    abig = 115 * a
    inv, ainv = pow(abig, -1, b), pow(a, -1, 115)
    future = sorted(r * inv % b for r in residues(n, True))
    out = [None] * 115
    for old_left in residues(n, False):
        for target in range(115):
            left = old_left + a * ((target - old_left) * ainv % 115)
            cut = left * inv % b
            index = bisect_left(future, cut)
            for delta in range(min(3, len(future))):
                val = left + abig * ((future[(index + delta) % len(future)] - cut) % b)
                if val <= 1:
                    continue
                if out[target] is None or val < out[target]:
                    out[target] = val
    return out


def first_seed(length):
    mod = Q**length
    inv = pow(mod, -1, 115)
    return min(r + mod * ((107 - r) * inv % 115) for r in residues(length, True))


def rounding_control():
    bits = [0, 1, 1]
    mod = Q ** len(bits)
    r = D * sum(s * Q**i * pow(P, -i - 1, mod) for i, s in enumerate(bits)) % mod
    y = r + mod * ((107 - r) * pow(mod, -1, 115) % 115)
    ok, tape, end = check_path(y, len(bits), True)
    require(ok and tape == bits and y % 115 == 107, 'actual integral macro prefix')
    z = (36 * y - 172) // 115
    x = z - 1
    words = ['1101110', '1110110']
    for s in bits:
        for bit in words[s]:
            require(x % 2 == int(bit), 'literal Collatz parity')
            x = (3 * x + 1) // 2 if x % 2 else x // 2
    require(x + 1 == (36 * end - 172) // 115, 'literal macro endpoint')
    lam = F(P, Q)
    # Choose zero terminal stable error, solely for this finite positive prefix.
    e1 = 1 - lam**-2
    error = e1 / P
    require(error > F(1, P + Q), 'grammar does not give the strict small-error bound')
    rec = dict(
        bits=bits,
        y0=y,
        z0=z,
        end=end,
        stable_error=str(error),
        sufficient_threshold=str(F(1, P + Q)),
        uniform_grammar_bound=str(F(1, P)),
    )
    return rec


def run():
    small_crosscheck()
    annuli = [census(K) for K in range(4, 81)]
    require(
        all(r['original_lattice_count'] == 0 for r in annuli if r['K'] >= 7),
        'original-lattice own-scale annuli through K=80',
    )
    require(
        [(r['K'], r['count']) for r in annuli if r['K'] >= 7 and r['count']]
        == [(7, 2), (13, 1)],
        'unfiltered annular control',
    )
    shallow = [census(K, False) for K in (32, 48, 64, 72)]
    require(
        [r['original_lattice_count'] for r in shallow] == [1, 6, 45, 175],
        'half-scale conductor changes the finite predicate',
    )
    diagonal = []
    previous = None
    for n in range(1, 23):
        mu = minimum(n, n)
        require(
            previous is None or mu >= P * previous, 'finite original scale inequality'
        )
        require(mu > P ** (n + 1), 'finite diagonal lower comparison')
        small = below(n, n, P * mu)
        require(small and small[0] == mu, 'small-lift search recovers exact minimum')
        require(
            not any(
                check_path(y, n + 1, False)[0] and check_path(y, n + 1, True)[0]
                for y in small
            ),
            'no tested small class extends one more letter',
        )
        if n >= 5:
            require(
                P * mu < 115 * P**n * Q**n, 'tested interval lies below old conductor'
            )
        ok, past, source = check_path(mu, n, False)
        require(ok and source % 115 == 107 and source > 1, 'full positive source price')
        require(
            (source - 1) * P**n < mu * Q**n <= source * P**n, 'exact pullback bound'
        )
        if n <= 8:
            require(source == first_seed(2 * n), 'independent ordinary-prefix minimum')
            require(
                check_path(source, n, True)[2] == mu, 'forward minimum reconstruction'
            )
        diagonal.append(dict(n=n, mu=mu, source=source, small_count=len(small)))
        previous = mu
    asymmetric = []
    previous = None
    for n in range(21):
        mu = minimum(n, n + 1)
        require(previous is None or mu >= P * previous, 'finite asymmetric scale test')
        asymmetric.append(dict(n=n, mu=mu, source=check_path(mu, n, False)[2]))
        previous = mu
    previous = minima(1)
    failures = []
    for n in range(2, 11):
        current = minima(n)
        for target, (old, new) in enumerate(zip(previous, current)):
            if new < P * old:
                require(
                    check_path(new, n, False)[0] and check_path(new, n, True)[0],
                    'literal residue-blind counterexample',
                )
                require(new % 115 == target, 'counterexample invariant class')
                failures.append(dict(n=n, target=target, previous=old, mu=new))
        previous = current
    require(len(failures) == 36, 'residue-blind finite failures')
    require(
        any(r == dict(n=2, target=12, previous=404352, mu=58989952) for r in failures),
        'retained class-twelve counterexample',
    )
    require(
        not any(r['target'] in (107, 9) for r in failures),
        'the original and reflected classes are not refuted by this test',
    )
    return dict(
        annuli=annuli,
        half_scale=shallow,
        diagonal=diagonal,
        asymmetric=asymmetric,
        residue_failures=failures,
        rounding=rounding_control(),
    )
