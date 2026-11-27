"""Exact author screens for annular gluing; no universal inference from a pass.

Run through the owning evidence entry point. All arithmetic deciding an
inequality is integral. Output is disposable and the witnesses are regenerated.
"""
from .checks import require
from collections import Counter
from fractions import Fraction
from functools import lru_cache

def val2(n):
    require(n > 0, 'n > 0')
    return (n & -n).bit_length() - 1

def step(n, a=3, c=1):
    z = a * n + c
    return z >> val2(z)

def ann(n):
    return n.bit_length() - 1

@lru_cache(maxsize=300000)
def chart(n, a=3, c=1):
    if n == 1 and (a, c) == (3, 1):
        return (0, 1, ())
    seen, path = ({}, [])
    x = n
    while ann(x) == ann(n):
        if x in seen:
            return (None, None, tuple(path[seen[x]:]))
        seen[x] = len(path)
        path.append(x)
        x = step(x, a, c)
    return (len(path), x, ())

@lru_cache(maxsize=300000)
def climb(n):
    x, length = (n, 0)
    while x != 1:
        tau, e, cyc = chart(x)
        require(not cyc, 'not cyc')
        if ann(e) < ann(x):
            return (length, x)
        length += tau
        x = e
    return (length, x)

def beta1(n, kappa=8):
    length, endpoint = climb(n)
    return length + kappa * ann(endpoint)

def first_tests():
    g0, g1, ports = (0, 0, 0)
    for n in range(3, 2048, 2):
        tau, e, cyc = chart(n)
        require(not cyc, 'not cyc')
        y = step(n)
        if tau > 1:
            ty, ey, cy = chart(y)
            require(not cy and (ty, ey) == (tau - 1, e), 'not cy and (ty, ey) == (tau - 1, e)')
            continue
        if y == 1:
            continue
        ports += 1
        ty, ey, cy = chart(y)
        require(not cy, 'not cy')
        g0 += (1 << ty) * ey > y
        g1 += beta1(y) < ty + beta1(ey)
    require((ports, g0, g1) == (686, 481, 126), '(ports, g0, g1) == (686, 481, 126)')
    return {'ports': ports, 'G0_failures': g0, 'G1_kappa8_failures': g1, 'W7': (1 << chart(7)[0]) * chart(7)[1], 'W11': (1 << chart(11)[0]) * chart(11)[1]}

def renewal_family():
    rows = []
    for k in range(1, 25):
        n = ((1 << 6 * k + 2) - 13) // 9
        x, y = (step(n), step(step(n)))
        require(9 * n == (1 << 6 * k + 2) - 13, '9 * n == (1 << 6 * k + 2) - 13')
        require(val2(n + 1) == 2, 'val2(n + 1) == 2')
        require(val2(3 * n + 1) == 1, 'val2(3 * n + 1) == 1')
        require(val2(3 * x + 1) == 2, 'val2(3 * x + 1) == 2')
        require(y == (1 << 6 * k - 1) - 1, 'y == (1 << 6 * k - 1) - 1')
        require(val2(y + 1) == 6 * k - 1, 'val2(y + 1) == 6 * k - 1')
        z = y
        for _ in range(6 * k - 2):
            require(val2(3 * z + 1) == 1, 'val2(3 * z + 1) == 1')
            z = step(z)
        require(val2(3 * z + 1) > 1, 'val2(3 * z + 1) > 1')
        rows.append({'k': k, 'n': n, 'x': x, 'y': y, 'annuli': [ann(n), ann(x), ann(y)], 'old_depth': 2, 'renewed_depth': val2(y + 1)})
    return rows

def nonreturn_failure(kappa, bound):
    for p in range(3, bound, 2):
        tau, e, cyc = chart(p)
        if cyc or e == 1 or ann(e) >= ann(p):
            continue
        ell, q = climb(e)
        if ann(q) >= ann(p):
            continue
        debt = tau + ell
        credit = kappa * (ann(p) - ann(q))
        if debt > credit:
            incoming = None
            for v in range(1, 30):
                z = (1 << v) * p - 1
                if z % 3 == 0:
                    n = z // 3
                    if n > 1 and ann(n) != ann(p) and (step(n) == p):
                        incoming = n
                        break
            if incoming is not None:
                return {'incoming': incoming, 'port': p, 'tau': tau, 'exit': e, 'climb_steps': ell, 'climb_end': q, 'annuli': [ann(p), ann(e), ann(q)], 'debt': debt, 'credit': credit}
    return None

def word_residue(word):
    total, carry = (0, 0)
    for a in word:
        carry = 3 * carry + (1 << total)
        total += a
    modulus = 1 << total + 1
    return (((1 << total) - carry) * pow(3 ** len(word), -1, modulus) % modulus, modulus)

def arbitrary_dwell(L):
    """Construct a port with tau=L+1, drop=1 and no landing climb.

    The finite homogeneous itinerary ends at mantissa 7/6. We realize its
    valuation cylinder at a large scale, then prescribe valuations 2,3.
    Every asserted trajectory property is checked on the resulting integer.
    """
    z = Fraction(7, 6)
    backword = []
    for _ in range(L):
        a = 2 if z < Fraction(3, 2) else 1
        z *= Fraction(1 << a, 3)
        require(1 < z < 2, '1 < z < 2')
        backword.append(a)
    word = list(reversed(backword)) + [2, 3]
    residue, modulus = word_residue(word)
    J = 8 * L + 40
    target = (1 << J) * z
    multiplier = -((residue * target.denominator - target.numerator) // (modulus * target.denominator))
    n = residue + multiplier * modulus
    if n % 3 == 0:
        n += modulus
    x, path = (n, [])
    for a in word:
        path.append(x)
        require(val2(3 * x + 1) == a, 'val2(3 * x + 1) == a')
        x = step(x)
    require(all((ann(y) == J for y in path[:L + 1])), 'all((ann(y) == J for y in path[:L + 1]))')
    require(ann(path[L + 1]) == J - 1 and ann(x) < J - 1, 'ann(path[L + 1]) == J - 1 and ann(x) < J - 1')
    incoming_power = 3 if n % 3 == 2 else 4
    incoming = ((1 << incoming_power) * n - 1) // 3
    require(step(incoming) == n and ann(incoming) > J, 'step(incoming) == n and ann(incoming) > J')
    return {'L': L, 'J': J, 'port': n, 'incoming': incoming, 'tau': L + 1, 'drop': 1, 'landing_climb': 0, 'exit': path[L + 1], 'next_exit': x, 'word': word}

def baseline2(n):
    return (1 << ann(n) + 1) - 2

def beta2(n):
    length, endpoint = climb(n)
    return length + baseline2(endpoint)

def cardinality_escrow_tests():
    starts = list(range(3, 2048, 2))
    extra = [(1 << k) - 1 for k in range(2, 31)]
    extra += [10 * (1 << d) - 1 for d in range(1, 26)]
    points = set(starts)
    for n in extra:
        x = n
        while True:
            points.add(x)
            x = step(x)
            if x < n:
                break
    failures, nonreturns, up = (0, 0, 0)
    for p in sorted(points):
        tau, e, cyc = chart(p)
        require(not cyc, 'not cyc')
        if p == 1:
            continue
        lhs, rhs = (beta2(p), tau + beta2(e))
        ell, q = climb(e)
        if ann(e) > ann(p):
            up += 1
            require(lhs == rhs, 'lhs == rhs')
        elif ann(q) < ann(p):
            nonreturns += 1
            require(lhs >= rhs, 'lhs >= rhs')
        else:
            failures += 1
            require(lhs < rhs, 'lhs < rhs')
    source_edge_failures = 0
    for n in points:
        if n == 1:
            continue
        y = step(n)
        tn, en, cn = chart(n)
        ty, ey, cy = chart(y)
        require(not cn and (not cy), 'not cn and (not cy)')
        difference = tn + beta2(en) - ty - beta2(ey)
        if tn > 1 or y == 1:
            require(difference == 1, 'difference == 1')
        else:
            _, q = climb(ey)
            require((difference < 1) == (ann(ey) < ann(y) and ann(q) >= ann(y)), '(difference < 1) == (ann(ey) < ann(y) and ann(q) >= ann(y))')
        if n < 2048:
            source_edge_failures += difference < 1
    require(source_edge_failures == 126, 'source_edge_failures == 126')
    controls = []
    for a, c, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        cyc, x = ([], start)
        while x not in cyc:
            cyc.append(x)
            x = step(x, a, c)
        require(x == start, 'x == start')
        ports = [x for i, x in enumerate(cyc) if ann(x) != ann(cyc[i - 1])]
        if not ports:
            controls.append({'a': a, 'c': c, 'cycle': cyc, 'local_failure': len(cyc)})
            continue

        def boundary(p):
            ell, q = (0, p)
            while True:
                tau, e, internal = chart(q, a, c)
                require(not internal, 'not internal')
                if ann(e) < ann(q):
                    return ell + baseline2(q)
                ell, q = (ell + tau, e)
        failed = []
        for p in ports:
            tau, e, internal = chart(p, a, c)
            require(not internal, 'not internal')
            lhs, rhs = (boundary(p), tau + boundary(e))
            if lhs < rhs:
                failed.append({'port': p, 'lhs': lhs, 'rhs': rhs, 'deficit': rhs - lhs})
        require(failed, 'failed')
        controls.append({'a': a, 'c': c, 'cycle': cyc, 'failures': failed})
    return {'tested_points': len(points), 'upward_equalities': up, 'nonreturn_successes': nonreturns, 'return_failures': failures, 'source_edge_failures_below2048': source_edge_failures, 'controls': controls}

def first_return_geometry():
    """Test the rank-rotation repair on actual partial first-return maps.

    At these finite starts paths hit 1. A cap is a reported unresolved case,
    never evidence of an undefined first return or of nontermination.
    """
    rows = []
    for J in range(3, 10):
        edges = []
        for n in range((1 << J) + 1, 1 << J + 1, 2):
            path, x = ([n], step(n))
            while x != 1 and ann(x) != J:
                require(len(path) < 10000, 'len(path) < 10000')
                path.append(x)
                x = step(x)
            if x != 1:
                edges.append((n, x, path + [x]))
        collision = None
        incoming = {}
        for edge in edges:
            if edge[1] in incoming:
                collision = [incoming[edge[1]], edge]
                break
            incoming[edge[1]] = edge
        inversion = None
        for i in range(len(edges)):
            for k in range(i + 1, len(edges)):
                for l in range(k + 1, len(edges)):
                    a, b, c = (edges[i][1], edges[k][1], edges[l][1])
                    if len({a, b, c}) < 3:
                        continue
                    if not (a < b < c or b < c < a or c < a < b):
                        inversion = [edges[i], edges[k], edges[l]]
                        break
                if inversion:
                    break
            if inversion:
                break
        rows.append({'annulus': J, 'return_edges': len(edges), 'collision': collision, 'cyclic_order_failure': inversion})
    return rows

def rational_shadow():
    """The low-rate rational period (1,1,2), beyond the three integer cycles."""
    out = []
    for depth in (8, 16, 32, 64):
        modulus = 1 << depth
        n = -19 * pow(11, -1, modulus) % modulus
        n = n or modulus
        x, num, j = (n, -19, 0)
        period_nums = (-19, -23, -29)
        letters = (1, 1, 2)
        remain = val2(11 * n + 19)
        initial_depth = remain
        observed = []
        while remain > letters[j % 3]:
            a = letters[j % 3]
            require(val2(3 * x + 1) == a, 'val2(3 * x + 1) == a')
            require(val2(11 * x - period_nums[j % 3]) == remain, 'val2(11 * x - period_nums[j % 3]) == remain')
            observed.append(a)
            x, remain, j = (step(x), remain - a, j + 1)
        out.append({'requested_depth': depth, 'start': n, 'actual_depth': initial_depth, 'shadow_word': observed, 'shadow_steps': len(observed)})
    return out

def homogeneous_corrector_failure():

    def exp_potential(n, exact):
        x, prod, top = (n, Fraction(1), Fraction(1))
        while x != 1:
            y = step(x)
            factor = Fraction(y, x) if exact else Fraction(3, 1 << val2(3 * x + 1))
            prod *= 2 * factor ** 4
            top = max(top, prod)
            x = y
        return n ** 4 * top
    v3, v5 = (exp_potential(3, False), exp_potential(5, False))
    require((v3, v5) == (Fraction(6561, 8), Fraction(625)), '(v3, v5) == (Fraction(6561, 8), Fraction(625))')
    require(v3 < 2 * v5, 'v3 < 2 * v5')
    require(exp_potential(3, True) == 2 * exp_potential(5, True), 'exp_potential(3, True) == 2 * exp_potential(5, True)')
    return {'exp2_V3': str(v3), 'exp2_V5': str(v5), 'false_required_inequality': '6561/8 >= 1250', 'exact_repair_exp2_V3': str(exp_potential(3, True))}

def anchored_carry_test():
    rows = []
    for k in range(1, 9):
        m = ((1 << 6 * k + 2) - 13) // 9
        n, A, C, ell = (m, 0, 0, 0)
        for _ in range(2):
            a = val2(3 * n + 1)
            C, A, ell, n = (3 * C + (1 << A), A + a, ell + 1, step(n))
            require((1 << A) * n == 3 ** ell * m + C, '(1 << A) * n == 3 ** ell * m + C')
        anchored = 3 ** ell * m + C + (1 << A)
        require((A, C, ell) == (3, 5, 2), '(A, C, ell) == (3, 5, 2)')
        require(anchored == 9 * m + 13 == 1 << 6 * k + 2, 'anchored == 9 * m + 13 == 1 << 6 * k + 2')
        require(val2(anchored) - A == val2(n + 1), 'val2(anchored) - A == val2(n + 1)')
        rows.append({'k': k, 'm': m, 'ell': ell, 'A': A, 'C': C, 'anchored_valuation': val2(anchored), 'new_shadow_depth': val2(n + 1)})
    return rows

def separable_certificate():
    """Recheck the exact 12-burst witness, without a solver.

    Each tuple is (start, end, positive multiplicity); all coordinates and
    actual odd-map paths are regenerated here. This is reuse, not tier review.
    """
    data = [(7, 13, 3), (11, 13, 1), (47, 121, 3), (159, 607, 2), (55, 47, 4), (25, 19, 2), (207, 263, 1), (37, 7, 2), (91, 103, 3), (99, 7, 1), (65, 49, 1), (121, 91, 3)]
    kmargin, umargin = (Counter(), Counter())
    total_steps, rows = (0, [])
    for n, end, multiplicity in data:
        k = val2(n + 1)
        u = n + 1 >> k
        x, word = (n, [])
        for _ in range(k):
            word.append(val2(3 * x + 1))
            x = step(x)
        require(x == end and word[:-1] == [1] * (k - 1) and (word[-1] >= 2), 'x == end and word[:-1] == [1] * (k - 1) and (word[-1] >= 2)')
        kp = val2(end + 1)
        up = end + 1 >> kp
        kmargin[k] += multiplicity
        kmargin[kp] -= multiplicity
        umargin[u] += multiplicity
        umargin[up] -= multiplicity
        total_steps += multiplicity * k
        rows.append({'start': n, 'end': end, 'multiplicity': multiplicity, 'source': [k, u], 'target': [kp, up], 'word': word})
    require(not any(kmargin.values()) and (not any(umargin.values())), 'not any(kmargin.values()) and (not any(umargin.values()))')
    require(sum((row[2] for row in data)) == 26 and total_steps == 65, 'sum((row[2] for row in data)) == 26 and total_steps == 65')
    return {'rows': rows, 'multiplicity': 26, 'weighted_odd_steps': total_steps, 'unit_descent_contradiction': '0 >= 65'}

class InteriorCycle(Exception):

    def __init__(self, cycle):
        self.cycle = cycle

class FiniteEnvelope:
    """Minimal majorant of kappa*j satisfying descent on 1<n<2**J.

    All exterior addresses retain their own kappa*j boundary value. No
    exterior equation is asserted. An interior cycle is an obstruction.
    """

    def __init__(self, J, kappa=8, a=3, c=1):
        self.bound = 1 << J
        self.kappa = kappa
        self.a, self.c = (a, c)
        self.memo = {1: (0, 1, 0)}

    def baseline(self, n):
        return self.kappa * ann(n)

    def value(self, n):
        seen, path = ({}, [])
        x = n
        while x not in self.memo and x < self.bound:
            if x in seen:
                raise InteriorCycle(path[seen[x]:])
            seen[x] = len(path)
            path.append(x)
            x = step(x, self.a, self.c)
        v, witness, when = self.memo.get(x, (self.baseline(x), x, 0))
        for x in reversed(path):
            v, when = (v + 1, when + 1)
            if self.baseline(x) >= v:
                v, witness, when = (self.baseline(x), x, 0)
            self.memo[x] = (v, witness, when)
        return self.memo.get(n, (self.baseline(n), n, 0))

def envelope_tests():
    starts = list(range(3, 2048, 2))
    chains = [(1 << k) - 1 for k in range(2, 13)]
    chains += [10 * (1 << d) - 1 for d in range(1, 9)]
    starts += chains
    previous = {}
    rows = []
    for J in (8, 10, 12, 14, 16, 18, 20, 22):
        env = FiniteEnvelope(J)
        old_increase = 0
        exterior_fails = []
        for n in starts:
            v = env.value(n)[0]
            require(v >= previous.get(n, 0), 'v >= previous.get(n, 0)')
            old_increase += v > previous.get(n, v)
            previous[n] = v
            y = step(n)
            if n < env.bound:
                require(v >= 1 + env.value(y)[0], 'v >= 1 + env.value(y)[0]')
            elif v < 1 + env.value(y)[0]:
                exterior_fails.append(n)
        rows.append({'cutoff_exponent': J, 'tested_starts': len(starts), 'increases_from_previous': old_increase, '27_value_witness_time': env.value(27), '703_value_witness_time': env.value(703), 'exterior_failures': len(exterior_fails), 'memo_states': len(env.memo)})
    controls = []
    for a, c, n, small, large in ((3, -1, 5, 2, 3), (3, -1, 17, 6, 7), (5, 1, 13, 6, 7), (5, 1, 17, 5, 6)):
        row = {'a': a, 'c': c, 'start': n}
        for J in (small, large):
            try:
                row[str(J)] = {'value': FiniteEnvelope(J, a=a, c=c).value(n)}
            except InteriorCycle as exc:
                row[str(J)] = {'cycle': exc.cycle, 'impossible_inequality': f'0 >= {len(exc.cycle)}'}
        require('cycle' in row[str(large)], "'cycle' in row[str(large)]")
        controls.append(row)
    return {'cutoffs': rows, 'controls': controls}

def collect():
    result = {'first_test': first_tests(), 'renewal_family': renewal_family(), 'nonreturn_kappa8': nonreturn_failure(8, 1 << 18), 'nonreturn_kappa16': nonreturn_failure(16, 1 << 18), 'arbitrary_dwell': [arbitrary_dwell(L) for L in (1, 4, 8, 16, 32, 64, 128)], 'cardinality_escrow': cardinality_escrow_tests(), 'first_return_geometry': first_return_geometry(), 'rational_shadow': rational_shadow(), 'homogeneous_corrector_failure': homogeneous_corrector_failure(), 'anchored_carry': anchored_carry_test(), 'separable_certificate': separable_certificate(), 'finite_envelope': envelope_tests()}
    return result
