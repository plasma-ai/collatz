"""Exact targeted checks for the symbolic/source-height arguments; no infinite exclusion.

Run with the memory wrapper.  Enumerate the *complete* finite 9/8 residue
tree, test the finite zero-distance obstruction, and bound the real residual
of arbitrary concatenations of 01 and 10.  These tests use fresh sources only
to refute source-uniform finite implications, never as a fixed infinite orbit.
"""
from fractions import Fraction as Q
from itertools import product


def require(ok, message):
    if not ok:
        raise ValueError(message)


def ceil_run(p, q, h, length):
    out = []
    for _ in range(length):
        require(h % q in (0, q - 1), "literal guard")
        e = int(h % q == q - 1)
        out.append((h, e))
        num = p * h + (p - q) * e
        require(num % q == 0, "integer endpoint")
        h = num // q
    return out, h


def zero_window():
    out = []
    for p, q in ((9, 8), (243, 128), (3, 2)):
        for length in (1, 2, 10, 20):
            eta = q ** length
            values = [Q(eta) * Q(p, q) ** j for j in range(length + 1)]
            require(all(x.denominator == 1 for x in values), "finite minimum is zero")
            hs, _ = ceil_run(p, q, q ** (length + 1), length + 1)
            require(all(h == q * values[j] and e == 0 for j, (h, e) in enumerate(hs)),
                    "same finite source realizes the zero window")
            out.append(dict(p=p, q=q, length=length, eta=eta, maximum_distance=0))
    return out


def minimum_tree(p=9, q=8, depth=20):
    residues = [0]
    modulus = 1
    records = []
    for length in range(1, depth + 1):
        modulus *= q
        inv = pow(p, -1, modulus)
        residues = [((q * r - e) * inv) % modulus
                    for r in residues for e in (0, 1)]
        require(len(residues) == 2 ** length, "two children per code")
        # The two children are in different classes modulo q; injectivity
        # within each child family follows from the prior distinct residues.
        if length <= 12:
            require(len(set(residues)) == len(residues), "finite code injectivity")
        minimum = min((r for r in residues if r), default=modulus)
        run, endpoint = ceil_run(p, q, minimum, length)
        require(all(h > 0 for h, _ in run), "one positive minimum witness")
        records.append(dict(length=length, count=len(residues), minimum=minimum,
                            ratio_to_four_power=str(Q(minimum, 4 ** length)),
                            word=''.join(str(e) for _, e in run), endpoint=endpoint))
    return records


def balanced_tail_tests():
    records = []
    for p, q in ((9, 8), (243, 128), (3, 2)):
        rho = Q(q, p)
        bound = Q(p * p + p * q - q * q, p * p * (p + q))
        require(bound < Q(1, p), "balanced subshift strictly inside critical window")
        worst = Q(0)
        count = 0
        # Attach an arbitrary infinite pair-balanced tail.  Its real expansion
        # has exact minimum/maximum sum rho/(1-rho^2), 1/(1-rho^2).
        for word in product((0, 1), repeat=8):
            bits = [b for a in word for b in (a, 1 - a)]
            for j in range(len(bits)):
                remaining = bits[j + 1:]
                known = sum((Q(b) * rho ** k for k, b in enumerate(remaining)), Q(0))
                for tail in (rho / (1-rho*rho), 1/(1-rho*rho)):
                    future = known + rho ** len(remaining) * tail
                    r = (-Q(bits[j]) + (1-rho) * future) / p
                    require(abs(r) <= bound, "all balanced infinite extensions in window")
                    worst = max(worst, abs(r))
                    count += 1
        require(worst == bound, "closed symbolic supremum attained")
        records.append(dict(p=p, q=q, bound=str(bound), decimal=float(bound),
                            window=str(Q(1,p)), exact_tests=count))
    return records


def balanced_repetitions():
    checked = 0
    for start in range(6):
        for distance in range(1, 13):
            for length in range(1, 17):
                pivots = {}
                inconsistent = False
                for t in range(length):
                    left, right = start+t, start+distance+t
                    row = (1 << (left//2)) ^ (1 << (right//2))
                    rhs = (left-right) % 2
                    while row:
                        pivot = row.bit_length()-1
                        if pivot not in pivots:
                            pivots[pivot] = (row, rhs)
                            break
                        old, old_rhs = pivots[pivot]
                        row ^= old
                        rhs ^= old_rhs
                    if row == 0 and rhs:
                        inconsistent = True
                        break
                probability = Q(0) if inconsistent else Q(1, 2**len(pivots))
                require(probability <= Q(1, 2**(length//2)), 'balanced overlap bound')
                checked += 1
    M, K = 256, 36
    union_bound = Q(3*M*M+M, 2*2**(K//2))
    require(union_bound == Q(769,2048) < 1, 'positive-probability avoidance')
    for p,q in ((9,8),(2187,2048),(243,128)):
        require(p**128 > q**129, 'height-rate inequality in all three maps')
    return dict(overlap_cases=checked,union_bound=str(union_bound),
                good_probability_at_least=str(1-union_bound),height_allowance='q^38')


def cantor_minima(tree):
    # C={sum e_j(8/9)^j}: a negative representative N with L digits
    # corresponds to g_1=(e_0-N)/8 with L-1 permitted guarded steps.
    # The smaller magnitude uses e_0=1, so nu_L=8*mu_(L-1)-1.
    direct = [0]
    records = []
    for length in range(1, len(tree)+2):
        mu = 1 if length == 1 else tree[length-2]['minimum']
        nu = 8*mu-1
        if length <= 12:
            modulus=8**length
            inv=pow(9,-1,modulus)
            direct=[(e+8*inv*r)%modulus for r in direct for e in (0,1)]
            require(nu==modulus-max(direct), 'negative Cantor representative formula')
        records.append(dict(length=length,minimum_negative_magnitude=nu,
                            ratio_to_four_power=str(Q(nu,4**length))))
    return records


def collect():
    tree=minimum_tree()
    expected = [7, 7, 56, 56, 1927, 3640, 9664, 63608, 198535,
                2295687, 5545023, 5545023, 5545023, 5545023,
                891711488, 891711488, 891711488, 891711488,
                208527960696, 620739783231]
    require([r['minimum'] for r in tree] == expected, 'complete stated minima table')
    report = {"zero_window": zero_window(), "minimum_9_8_tree": tree,
              "negative_C_minima":cantor_minima(tree),
              "balanced_real_subshift": balanced_tail_tests(),
              "balanced_repetitions":balanced_repetitions()}
    return report
