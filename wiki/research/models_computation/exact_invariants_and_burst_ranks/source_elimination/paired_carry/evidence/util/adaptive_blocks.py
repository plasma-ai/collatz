"""Exact first tests of the unbounded-run and adjacent-carry repairs.

These are finite implementation tests of the paired-carry mathematical owner.
All checks stay active under Python -O. No universal admission assertion.
"""
from fractions import Fraction as F
from .signatures import apply, native_prefix, residue
from .common import need
from .residual_policy import state


def lift(target, bits):
    """Use the proved 2-adic isometry, never search a large t panel."""
    t = 0
    for j in range(bits):
        if residue(t, j + 1) != target % (1 << (j + 1)):
            t += 1 << j
        need(residue(t, j + 1) == target % (1 << (j + 1)), 'Hensel lift')
    need(t > 0 and t % 2 == 1, 'positive odd actual t')
    return t


def forced_run():
    rows = []
    for H in (5, 8, 12, 16):
        w = 1 if H % 2 == 0 else 3
        K = H + 2
        target = (1 << H) * w - 3
        t = lift(target, K)
        vmod = residue(t, K)
        affine, word = native_prefix(1 + vmod, K=K)
        prefix = 'E' + 'O' * (H - 1) + 'E'
        need(word.startswith(prefix + 'O'), 'maximal odd run and exactly one E')
        need(3 ** (H - 1) > 2 ** (H + 1), 'expansion for every positive w')
        for ww in (w, w + 4, w + 8):
            v = (1 << H) * ww - 3
            endpoint = (3 ** (H - 1) * ww - 1) // 2
            need(apply(1 + v, prefix) == endpoint, 'closed native run')
            need(endpoint > 1 + v, 'escape does not pay source rank')
        rows.append({'H': H, 'precision': K, 't': t, 'v_mod': vmod,
                     'prefix': prefix, 'source_affine': affine[H + 1][:3]})
    return rows


def adjacent_carry():
    checked = 0
    cases = []
    for h in range(1, 13):
        for w in range(1, 64, 2):
            x = 2 ** h * w - 1
            if x <= 1:
                continue
            a = apply(x, 'O' * h + 'E')
            b = apply(x - 1, 'E' + 'O' * (h - 1) + 'E')
            need((a, b) == ((3 ** h * w - 1) // 2,
                            (3 ** (h - 1) * w - 1) // 2), 'adjacent formula')
            need(a == 3 * b + 1, 'three-to-one affine carry')
            if b % 2:
                need(apply(a, 'E') == apply(b, 'O'), 'guarded adjacent merger')
            elif b > 0:
                need((apply(a, 'O'), apply(b, 'E')) == (9 * (b // 2) + 2, b // 2),
                     'unpaid even-branch carry')
            checked += 1
    K = 1024
    v = residue(7429, K)
    left, lw = native_prefix(1 + v, K=K)
    right, rw = native_prefix(1 + 6561 * v, 6561, 1, K=K)
    need(state(left, right, 310, 307) == (-1, 1, 8), 'actual residual entrance')
    need(rw[307:310] == 'EEE', 'finite head normalization')
    need(state(left, right, 310, 310) == (-1, 1, 1), 'actual adjacent pair')
    a, b, d = left[310][:3]
    A, B, D = right[310][:3]
    need(F(a, d) == F(A, D) and F(b, d) - F(B, D) == 1, 'same positive adjacent endpoints')
    need(lw[310:312] == 'OE' and rw[310:314] == 'EEEE', 'actual even carry branch')
    cases.append({'actual_clocks': [310, 310], 'relation': 'X=Y+1',
                  'source_next': lw[310:326], 'head_next': rw[310:326]})
    return {'finite_formula_cases': checked, 'actual': cases}


def changing_center_control():
    rows = []
    need(apply(13, 'OOOEEEE', m=5) == 13, 'source control cycle')
    need(apply(2, 'EOOEE', m=5) == 2, 'paid-head control cycle')
    need(apply(3, 'OEE', m=5) == 2, 'paid original3 below original13')
    need(apply(3, 'OEEE', m=5) == 1, 'paid head really reaches1')
    previous = F(13)
    for k in range(13):
        a, c = F(125,128)**k, F(1,12)*F(25,32)**k
        # Actual parameter u=12; endpoints remain13 and2 at every cut.
        b, d = 13 - 12*a, 2 - 12*c
        gamma = (c*b-a*d)/(c-a)
        displacement = 13-gamma
        need((gamma-b)/a == (gamma-d)/c, 'free centered preimage')
        need(displacement == 11/(1-F(1,12)*F(4,5)**k), 'moving rational rank')
        need(0 < displacement < previous, 'strict rational fall without source fall')
        need(displacement > 11 and 2-gamma > 0, 'both displacements positive')
        previous = displacement
        rows.append({'k': k, 'gamma': str(gamma), 'source_displacement': str(displacement),
                     'source': 13, 'head': 2, 'source_clock': 7*k, 'head_clock': 3+5*k})
    return rows


def terminal_unit_test():
    def exponent(r):
        if r <= 0:
            return None
        n, d = r.numerator, r.denominator
        valuations = []
        for p in (2, 3):
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            while d % p == 0:
                d //= p
                e -= 1
            valuations.append(e)
        a, b = valuations
        return a // 2 if n == d == 1 and a >= 0 and a % 2 == 0 and b == -a//2 else None

    rows = []
    for n, p in ((7, 4), (27, 3)):
        z, lam = n-1, F(p-1, n-1)
        head, qh, th = p, 1/lam, 0
        while head != 1:
            odd = head % 2
            head = (3*head+1)//2 if odd else head//2
            qh *= F(2,3) if odd else 2
            th += 1
        x, qs, matches, first_descent = n, F(1), [], None
        for s in range(81):
            k = exponent(qs*(x-1)/(F(2,3)*qh))
            if k is not None:
                root = z - qs*(x-1)
                need(root == z - F(2,3)*qh*F(4,3)**k, 'terminal unit signature')
                matches.append({'source_clock': s, 'head_clock': th+1+2*k,
                                'source_endpoint': x, 'source_below_original': x<n})
            if first_descent is None and x<n:
                first_descent = s
            odd = x%2
            x = (3*x+1)//2 if odd else x//2
            qs *= F(2,3) if odd else 2
        rows.append({'source': n, 'paid': p, 'head_terminal_clock': th,
                     'head_terminal_reciprocal_slope': str(qh),
                     'first_source_descent': first_descent,
                     'matches_through_source80': matches})
    need(rows[0]['matches_through_source80'][0] == {
        'source_clock':2, 'head_clock':5, 'source_endpoint':17, 'source_below_original':False},
        'terminal membership can expand source')
    need(rows[1]['first_source_descent'] == 59, '27 original-price closure retained')
    return rows
