"""Exact screens of negative-center gluing and its 3-adic precision cost.

No floating comparisons, solver, or large census. The finite maximization
formula is derived in the accompanying argument, then checked against direct
center searches. A full 3-adic height rebate has a fixed-integer pole.
"""
from .checks import require
from fractions import Fraction

def v2(n):
    require(n > 0, 'n > 0')
    return (n & -n).bit_length() - 1

def valuation(n, p):
    require(n > 0, 'n > 0')
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a

def step(n, multiplier=3, sign=1):
    z = multiplier * n + sign
    require(z > 0, 'z > 0')
    return z >> v2(z)

def score(n, c):
    return Fraction(1 << v2(n + c), c + 1)

def fiber_max(n, r, multiplier=3):
    """Return (2**Q_r(n), optimizing negative-center magnitude c).

    Centers c are positive odd integers with multiplier**r dividing n+c.
    For every t choose the smallest c with multiplier**r * 2**t | n+c.
    Past the first t with multiplier**r * 2**t >= n+1 the ratio decreases.
    """
    M = multiplier ** r
    t, best, chosen = (1, Fraction(0), None)
    while True:
        divisor = M << t
        c = divisor * ((n + 1 + divisor - 1) // divisor) - n
        require(c >= 1 and c % 2 == 1 and ((n + c) % M == 0), 'c >= 1 and c % 2 == 1 and ((n + c) % M == 0)')
        candidate = score(n, c)
        if candidate > best:
            best, chosen = (candidate, c)
        if divisor >= n + 1:
            break
        t += 1
    return (best, chosen)

def direct_formula_check():
    total = 0
    for n in range(1, 128, 2):
        for r in range(4):
            M = 3 ** r
            direct = max((score(n, c) for c in range(1, 4096, 2) if (n + c) % M == 0))
            exact, c = fiber_max(n, r)
            require(exact == direct, 'exact == direct')
            total += 1
    return total

def single_step_tests():
    failures, examples = (0, [])
    for n in range(3, 2048, 2):
        y = step(n)
        a = v2(3 * n + 1)
        qn, cn = fiber_max(n, 0)
        qy, cy = fiber_max(y, 0)
        if qn < 2 * qy:
            failures += 1
            if len(examples) < 8:
                examples.append({'n': n, 'y': y, 'score_n': str(qn), 'score_y': str(qy), 'future_center': cy, 'future_center_compatible': (y + cy) % 3 == 0})
        for r in range(4):
            lhs, _ = fiber_max(n, r)
            rhs, c = fiber_max(y, r + 1)
            numerator = (1 << a) * c + 1
            require(numerator % 3 == 0, 'numerator % 3 == 0')
            pulled = numerator // 3
            require(pulled >= 1 and pulled % 2 == 1 and ((n + pulled) % 3 ** r == 0), 'pulled >= 1 and pulled % 2 == 1 and ((n + pulled) % 3 ** r == 0)')
            actual_ratio = score(n, pulled) / score(y, c)
            expected_ratio = Fraction(3 * (c + 1), c + Fraction(4, 1 << a))
            require(actual_ratio == expected_ratio and actual_ratio >= 2, 'actual_ratio == expected_ratio and actual_ratio >= 2')
            require(lhs >= 2 * rhs, 'lhs >= 2 * rhs')
    require(fiber_max(3, 0)[0] == fiber_max(5, 0)[0] == 2, 'fiber_max(3, 0)[0] == fiber_max(5, 0)[0] == 2')
    return {'starts': 1023, 'scalar_unit_descent_failures': failures, 'first_failures': examples, 'all_precision_lifts_pass': True}

def Mersenne_selector_failure():
    rows = []
    for k in range(3, 42, 2):
        m = (1 << k) - 1
        q0, c0 = fiber_max(m, 0)
        q1, c1 = fiber_max(m, 1)
        require(m % 3 != 0 and q0 == 1 << k - 1 and (c0 == 1), 'm % 3 != 0 and q0 == 1 << k - 1 and (c0 == 1)')
        require(q1 < 1, 'q1 < 1')
        rows.append({'k': k, 'm': m, 'unrestricted_score': str(q0), 'compatible_score': str(q1), 'compatible_center': c1})
    return rows

def exact_return(n, J, cap=10000):
    path, word, x = ([n], [], n)
    C, A = (0, 0)
    while len(word) < cap:
        a = v2(3 * x + 1)
        word.append(a)
        C, A, x = (3 * C + (1 << A), A + a, step(x))
        path.append(x)
        if x == 1 or x.bit_length() - 1 == J:
            return (path, word, C, A)
    raise AssertionError('unresolved cap, never classified as non-return')

def return_tests():
    rows = []
    total = 0
    scalar_failures = 0
    for J in range(3, 10):
        for p in range((1 << J) + 1, 1 << J + 1, 2):
            path, word, C, A = exact_return(p, J)
            q, ell = (path[-1], len(word))
            if q == 1:
                continue
            require((1 << A) * q == 3 ** ell * p + C, '(1 << A) * q == 3 ** ell * p + C')
            total += 1
            before, _ = fiber_max(p, 0)
            after, _ = fiber_max(q, 0)
            scalar_failures += before < (1 << ell) * after
            r = 0
            restricted, c = fiber_max(q, ell)
            cp = ((1 << A) * c + C) // 3 ** ell
            require((1 << A) * c + C == cp * 3 ** ell, '(1 << A) * c + C == cp * 3 ** ell')
            require(cp >= 1 and cp % 2 == 1, 'cp >= 1 and cp % 2 == 1')
            require(score(p, cp) >= (1 << ell) * restricted, 'score(p, cp) >= (1 << ell) * restricted')
            require(before >= (1 << ell) * restricted, 'before >= (1 << ell) * restricted')
            if p in (27, 41, 47, 55, 91):
                rows.append({'p': p, 'q': q, 'word': word, 'ell': ell, 'A': A, 'C': C, 'lifted_center': cp, 'exit_center': c, 'unrestricted_exit_score': str(after), 'compatible_exit_score': str(restricted)})
    return {'tested_return_edges': total, 'scalar_failures': scalar_failures, 'compatible_lifts_all_pass': True, 'examples': rows}

def full_rebate_pole():
    """w(c)=log2(c+1)-log2(3)*v3(c+1) has Q(11)=infinity.

    Produce exponents r with v2(3**r+5) increasing. At a current exact depth
    t, add 2**(t-2) to r. LTE here is checked directly on every new integer.
    This flips the first nonzero bit and raises the agreement depth.
    """
    r, rows = (1, [])
    for _ in range(7):
        c = 2 * 3 ** r - 1
        t = v2(3 ** r + 5)
        require((c + 1) // 3 ** r == 2, '(c + 1) // 3 ** r == 2')
        rebated_score = Fraction(1 << v2(11 + c), 2)
        require(rebated_score == 1 << t, 'rebated_score == 1 << t')
        rows.append({'r': r, 'depth': t, 'center_bits': c.bit_length(), 'rebated_score': str(rebated_score)})
        if t > 18:
            break
        new_r = r + (1 << t - 2)
        require(v2(3 ** new_r + 5) > t, 'v2(3 ** new_r + 5) > t')
        r = new_r
    require(rows[0]['depth'] == 3 and rows[1]['depth'] == 5, "rows[0]['depth'] == 3 and rows[1]['depth'] == 5")
    return rows

def every_unbounded_rebate_pole():
    """Any unbounded bonus h(v3(c+1)) off log2(c+1) has a pole at n=3.

    k=1+2*3**(r-1), c=2**k-3 give v3(c+1)=r and
    v2(3+c)-log2(c+1)>0. Thus the rebated score exceeds h(r).
    """
    rows = []
    for r in range(1, 10):
        k = 1 + 2 * 3 ** (r - 1)
        c = (1 << k) - 3
        require(c > 0 and c % 2 == 1, 'c > 0 and c % 2 == 1')
        require(valuation(c + 1, 3) == r and v2(3 + c) == k, 'valuation(c + 1, 3) == r and v2(3 + c) == k')
        require(score(3, c) > 1, 'score(3, c) > 1')
        rows.append({'r': r, 'k': k, 'center_bits': c.bit_length(), 'height_ratio_exceeds_one': True})
    return rows

def joint_score(n, c, prime=3):
    N = n + c
    return Fraction((1 << v2(N)) * prime ** valuation(N, prime), c + 1)

def joint_max(n, prime=3):
    """Exact maximum of the joint 2- and 3-adic score over all odd c>=1.

    There is a candidate >=2 for n>1. Values with n+c>2n-2 cannot improve
    it. Enumerate the (2, prime)-smooth part of n+c and its least unit.
    """
    if n == 1:
        return (Fraction(1), 1)
    best, chosen = (Fraction(0), None)
    pow2 = 2
    bound = 2 * n - 2
    while pow2 <= bound:
        P = pow2
        while P <= bound:
            u = (n + 1 + P - 1) // P
            while u % 2 == 0 or u % prime == 0:
                u += 1
            c = P * u - n
            require(c >= 1 and c % 2 == 1, 'c >= 1 and c % 2 == 1')
            s = Fraction(P, c + 1)
            require(s == joint_score(n, c, prime), 's == joint_score(n, c, prime)')
            if s > best:
                best, chosen = (s, c)
            P *= prime
        pow2 *= 2
    require(best >= 2 and best <= Fraction(n + 1, 2), 'best >= 2 and best <= Fraction(n + 1, 2)')
    return (best, chosen)

def joint_repair_tests():
    for n in range(1, 128, 2):
        brute = max((joint_score(n, c) for c in range(1, 4096, 2)))
        require(joint_max(n)[0] == brute, 'joint_max(n)[0] == brute')
    require(joint_max(3)[0] == 2 and joint_max(5)[0] == 3, 'joint_max(3)[0] == 2 and joint_max(5)[0] == 3')
    fails = 0
    for n in range(3, 2048, 2):
        y = step(n)
        fails += joint_max(n)[0] < 2 * joint_max(y)[0]
    chains = []
    for n in [(1 << k) - 1 for k in range(2, 31)] + [10 * (1 << d) - 1 for d in range(1, 26)]:
        x, length, bad, shadow_bad = (n, 0, 0, 0)
        while True:
            y = step(x)
            bad += joint_max(x)[0] < 2 * joint_max(y)[0]
            shadow_bad += fiber_max(x, 0)[0] < 2 * fiber_max(y, 0)[0]
            length += 1
            if y < n:
                break
            x = y
        chains.append({'start': n, 'steps_to_below': length, 'failed_steps': bad, 'unrestricted_shadow_failed_steps': shadow_bad})
    control_rows = []
    for a, b, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x, cyc = (start, [])
        while x not in cyc:
            cyc.append(x)
            x = step(x, a, b)
        bad = []
        for x in cyc:
            y = step(x, a, b)
            lhs, rhs = (joint_max(x, a)[0], 2 * joint_max(y, a)[0])
            if lhs < rhs:
                bad.append({'x': x, 'y': y, 'lhs': str(lhs), 'rhs': str(rhs)})
        require(bad, 'bad')
        control_rows.append({'map': [a, b], 'cycle': cyc, 'failures': bad})
    return {'starts_below2048': 1023, 'failures': fails, 'chains': chains, 'controls': control_rows}

def carried_rebate_score(n, c):
    """2**R(n,c), including the full center-height 3-adic rebate."""
    return score(n, c) * 3 ** valuation(c + 1, 3)

def regularized_center_test():
    """Carry one negative center through the initial 2-run and its break.

    G(n) is the supremum of the minimum of t+R along that whole block,
    among centers following its exact word. This suppresses the scalar
    poles, but its boundary rule fails on the actual return 41->31->47.
    Here we verify exact witnesses and the elementary global upper bound
    for G(41); we do not use a finite search as the value of a supremum.
    """

    def word_to_break(n):
        word, path = ([], [n])
        while True:
            a = v2(3 * n + 1)
            word.append(a)
            n = step(n)
            path.append(n)
            if a != 2:
                return (path, word)

    def carried(n, c):
        path, word = word_to_break(n)
        vals = [carried_rebate_score(n, c)]
        for t, a in enumerate(word, 1):
            require(v2(3 * c - 1) == a, 'v2(3 * c - 1) == a')
            c = 3 * c - 1 >> a
            vals.append((1 << t) * carried_rebate_score(path[t], c))
        return min(vals)
    require(word_to_break(41) == ([41, 31, 47], [2, 1]), 'word_to_break(41) == ([41, 31, 47], [2, 1])')
    require(Fraction(8, 54 - 46) == 1, 'Fraction(8, 54 - 46) == 1')
    require(Fraction(16, 108 - 46) == Fraction(8, 31), 'Fraction(16, 108 - 46) == Fraction(8, 31)')
    require(Fraction(32, 72 - 46) == Fraction(16, 13), 'Fraction(32, 72 - 46) == Fraction(16, 13)')
    require(carried(41, 23) == Fraction(16, 13), 'carried(41, 23) == Fraction(16, 13)')
    require(carried(47, 1) == 8, 'carried(47, 1) == 8')
    require(Fraction(16, 13) < 4 * 8, 'Fraction(16, 13) < 4 * 8')
    pole_rows = []
    for r in range(2, 8):
        k = 1 + 2 * 3 ** (r - 1)
        c = (1 << k) - 3
        raw = carried_rebate_score(3, c)
        killed = carried(3, c)
        require(raw > 3 ** r and killed < 1, 'raw > 3 ** r and killed < 1')
        pole_rows.append({'r': r, 'raw_score_exceeds': 3 ** r, 'regularized_score_below_one': True})
    return {'return': [41, 31, 47], 'score_41_exact': '16/13', 'score_47_lower_bound': '8', 'required_rhs_lower_bound': '32', 'pole_family': pole_rows}

def unbounded_logarithmic_excess():
    """A fixed-unit family needs arbitrarily more than log2(start) steps.

    Lift N so t=v2(5*3**N+1) tends to infinity. Start at 5*2**N-1.
    Its forced word is 1**(N-1), 2, 1**(t-2), and its final point is >1.
    This refutes every logarithmic upper envelope with fixed additive slack;
    it is not a claim that total stopping time/log(start) is unbounded.
    """
    N, rows = (1, [])
    for _ in range(7):
        z = 5 * 3 ** N + 1
        t = v2(z)
        require(t >= 4, 't >= 4')
        start = 5 * (1 << N) - 1
        before_break = 10 * 3 ** (N - 1) - 1
        require(v2(3 * before_break + 1) == 2, 'v2(3 * before_break + 1) == 2')
        after_break = (z - 2) // 2
        require(step(before_break) == after_break, 'step(before_break) == after_break')
        require(v2(after_break + 1) == t - 1, 'v2(after_break + 1) == t - 1')
        end = 2 * 3 ** (t - 2) * (z >> t) - 1
        require(end > 1, 'end > 1')
        if N < 256:
            x = start
            for _ in range(N - 1):
                require(v2(3 * x + 1) == 1, 'v2(3 * x + 1) == 1')
                x = step(x)
            require(x == before_break, 'x == before_break')
            x = step(x)
            for _ in range(t - 2):
                require(v2(3 * x + 1) == 1, 'v2(3 * x + 1) == 1')
                x = step(x)
            require(x == end, 'x == end')
        rows.append({'N': N, 'renewal_depth_plus_one': t, 'start_bits': start.bit_length(), 'forced_steps': N + t - 2, 'excess_over_N': t - 2, 'final_point_exceeds_one': True})
        N2 = N + (1 << t - 2)
        require(v2(5 * 3 ** N2 + 1) > t, 'v2(5 * 3 ** N2 + 1) > t')
        N = N2
    return rows

def prefix_resultant_test():
    """First test of coupling center heights through two prefix forms.

    D_t=2**A_t-b*C_t-m**t. Then 2**A_t*(c_t+1)=m**t*(c_0+1)+D_t.
    The Bezout elimination is algebraic and holds for all the controls too;
    no strict descent follows merely from the resultant being nonzero.
    """
    words = []
    for mult, sign, start in ((3, 1, 41), (3, 1, 27), (3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x, path, prefixes = (start, [start], [(0, 0, 0, 0)])
        A, C = (0, 0)
        limit = 2 if sign == 1 and mult == 3 else 100
        for t in range(1, limit + 1):
            a = v2(mult * x + sign)
            C, A = (mult * C + (1 << A), A + a)
            x = step(x, mult, sign)
            path.append(x)
            D = (1 << A) - sign * C - mult ** t
            require((1 << A) * (x - 1) == mult ** t * (start - 1) - D, '(1 << A) * (x - 1) == mult ** t * (start - 1) - D')
            prefixes.append((t, A, C, D))
            if x == start:
                break
        ell, B, carry, D = prefixes[-1]
        K = B + max(path).bit_length() + 2
        center0 = (1 << K) - start
        require(center0 > 0, 'center0 > 0')
        forms = []
        for t, A, C, D in prefixes:
            numerator = mult ** t * center0 - sign * C
            require(numerator % (1 << A) == 0, 'numerator % (1 << A) == 0')
            center = numerator >> A
            require(center > 0 and center % 2 == 1, 'center > 0 and center % 2 == 1')
            L = (1 << A) * (center + 1)
            require(L == mult ** t * (center0 + 1) + D, 'L == mult ** t * (center0 + 1) + D')
            forms.append(L)
        for i in range(len(prefixes)):
            for j in range(i + 1, len(prefixes)):
                s, _, _, Ds = prefixes[i]
                t, _, _, Dt = prefixes[j]
                require(mult ** s * forms[j] - mult ** t * forms[i] == mult ** s * Dt - mult ** t * Ds, 'mult ** s * forms[j] - mult ** t * forms[i] == mult ** s * Dt - mult ** t * Ds')
        words.append({'map': [mult, sign], 'path': path, 'ell': ell, 'A': B, 'C': carry, 'D': D, 'is_control_cycle': x == start})
    require(words[0]['D'] == -8 and words[1]['D'] == -6, "words[0]['D'] == -8 and words[1]['D'] == -6")
    return words

def backward_compatibility_test():
    """A port has arbitrarily deep positive integer predecessor chains.

    Exact closure of a nonempty center set under all such pullbacks would
    force every terminal center c to satisfy 3**ell | q+c for all ell.
    This is impossible for positive q,c. No center-exchange allowance is
    included in this obstruction.
    """
    q, rows = (5, [])
    y = q
    for depth in range(1, 17):
        candidates = []
        for a in range(7, 13):
            numerator = (1 << a) * y - 1
            if numerator % 3 == 0 and numerator % 9 != 0:
                candidates.append((numerator // 3, a))
        require(candidates, 'candidates')
        p, a = min(candidates)
        require(p > 2 * y and p % 2 == 1 and (p % 3 != 0), 'p > 2 * y and p % 2 == 1 and (p % 3 != 0)')
        require(step(p) == y and v2(3 * p + 1) == a, 'step(p) == y and v2(3 * p + 1) == a')
        rows.append({'depth': depth, 'ancestor_bits': p.bit_length(), 'valuation': a, 'smallest_compatible_center_at_5': 2 * 3 ** depth - q})
        y = p
    return rows

def interaction_certificates():
    """Recheck finite witnesses; this is not an independent audit."""

    def coords(n):
        k = v2(n + 1)
        u = n + 1 >> k
        s = valuation(u, 3)
        return (k, u, k + s, u // 3 ** s)
    paths = ([41, 31, 121, 91, 103, 175, 445, 167], [37, 7, 13], [223, 425, 319, 911])
    rows = []
    for path in paths:
        steps = 0
        for n, end in zip(path, path[1:]):
            k, u, j, v = coords(n)
            x = n
            for _ in range(k):
                x = step(x)
            z = 3 ** j * v - 1
            require(x == end == z >> v2(z), 'x == end == z >> v2(z)')
            steps += k
        rows.append({'path': path, 'source': coords(path[0]), 'target': coords(path[-1]), 'bursts': len(path) - 1, 'odd_steps': steps})
    require(coords(41)[:2] == (1, 21) and coords(167)[:2] == (3, 21), 'coords(41)[:2] == (1, 21) and coords(167)[:2] == (3, 21)')
    require(coords(37)[2:] == (1, 19) and coords(13)[2:] == (1, 7), 'coords(37)[2:] == (1, 19) and coords(13)[2:] == (1, 7)')
    require(coords(223)[2:] == (5, 7) and coords(911)[2:] == (5, 19), 'coords(223)[2:] == (5, 7) and coords(911)[2:] == (5, 19)')
    return rows

def controls():
    out = []
    for a, b, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        cycle, x = ([], start)
        while x not in cycle:
            cycle.append(x)
            x = step(x, a, b)
        require(x == start, 'x == start')
        bad = []
        for n in cycle:
            y = step(n, a, b)
            lhs = fiber_max(n, 0)[0]
            rhs = 2 * fiber_max(y, 0)[0]
            if lhs < rhs:
                bad.append({'n': n, 'y': y, 'lhs': str(lhs), 'rhs': str(rhs)})
        require(bad, 'bad')
        out.append({'map': [a, b], 'cycle': cycle, 'failed_inequalities': bad})
    return out

def collect():
    result = {'formula_cases': direct_formula_check(), 'single_steps': single_step_tests(), 'selector_family': Mersenne_selector_failure(), 'returns': return_tests(), 'full_rebate_pole_at_11': full_rebate_pole(), 'every_unbounded_rebate_pole_at_3': every_unbounded_rebate_pole(), 'joint_repair': joint_repair_tests(), 'carried_center_regularization': regularized_center_test(), 'unbounded_logarithmic_excess': unbounded_logarithmic_excess(), 'prefix_resultants': prefix_resultant_test(), 'backward_compatibility': backward_compatibility_test(), 'interaction_certificates': interaction_certificates(), 'controls': controls()}
    return result
