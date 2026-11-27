"""First tests of pair deletion and removing the profile multiplicity factor."""
from exact_tools import Q, rho, source, balanced_runs, primitive
from math import gcd

def test_profile(H, r):
    alpha, rev = balanced_runs(H, r)
    t, a = (len(alpha), sum(alpha))
    A, peak, peakval = (0, 0, 0)
    for i, letter in enumerate(alpha):
        val = t * A - a * i
        if val > peakval:
            peak, peakval = (i, val)
        A += letter
    rotated = alpha[peak:] + alpha[:peak]
    R = rho(rotated)
    Phi = Q(R, 1 << a)
    D, M = ((1 << a) - 3 ** t, (1 << a) + 3 ** t)
    B = 1 << H
    w, signs, xs, ys, Ds, Ms = source(alpha, rev, H)
    if not (D, M) == (Ds, Ms):
        raise RuntimeError('Failed obligation: (D, M) == (Ds, Ms)')
    if not Phi > Q(r, 9):
        raise RuntimeError('Failed obligation: Phi > Q(r, 9)')
    if not Phi <= Q(t, 3):
        raise RuntimeError('Failed obligation: Phi <= Q(t, 3)')
    if not primitive(w):
        raise RuntimeError('Failed obligation: primitive(w)')
    print('profile', {'H': H, 'r': r, 't': t, 'a': a, 'primitive': primitive(w), 'peak': peak, 'Phi_integer_part': Phi.numerator // Phi.denominator, 'Phi_gt_r_over_9_exact': True, 'gD': gcd(B + 1, D), 'gM': gcd(B - 1, M), 'M_integral': xs[0] % M == 0, 'S_integral': (B + 1) * rho(alpha) % D == 0})

def test_deletion():
    alpha = [1, 4, 1, 4, 2, 4]
    H, rev = (3, {1, 3, 5})
    w, signs, xs, ys, D, M = source(alpha, rev, H)
    den = D * M // gcd(D * M, xs[0])
    kept_alpha, kept_rev = ([2, 4], {1})
    w2, _, xs2, _, D2, M2 = source(kept_alpha, kept_rev, H)
    if not primitive(w):
        raise RuntimeError('Failed obligation: primitive(w)')
    if not all((den * n % (D * M) == 0 for n in xs + ys)):
        raise RuntimeError('Failed obligation: all((den * n % (D * M) == 0 for n in xs + ys))')
    reduced = Q(den * xs2[0], D2 * M2)
    if not reduced.denominator > 1:
        raise RuntimeError('Failed obligation: reduced.denominator > 1')
    if not den * (xs[0] - ys[0]) // (D * M) % 4 == 0:
        raise RuntimeError('Failed obligation: den * (xs[0] - ys[0]) // (D * M) % 4 == 0')
    if not den * (xs[2] - ys[2]) // (D * M) % 4 == 0:
        raise RuntimeError('Failed obligation: den * (xs[2] - ys[2]) // (D * M) % 4 == 0')
    print('deletion', {'alpha': alpha, 'H': H, 'word': w, 'forcing': den, 'kept_word': w2, 'new_start_at_same_forcing': str(reduced), 'equal_shared_depth': 2, 'scope': 'forcing-d integer control, not a forcing-one countercycle'})
test_deletion()
for H, r in [(3, 101), (35, 101), (35, 503)]:
    test_profile(H, r)
