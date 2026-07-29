"""Machine evidence for L351 (spine hover-root arithmetic).

Verifies, in exact integers and rationals (no floats):

1. The ray table: k = 1, 3, 5, 7 give integral anti-merge roots
   N = -1, -3, -11, -43 (k odd forces 3 | 2^k + 1).
2. The mod-4 pin: for every odd x == 1 (mod 4) with x > 1 in range,
   v_2(3x+1) >= 2 and T(x) <= (3x+1)/4 < x (so a nontrivial cycle minimum is
   == 3 (mod 4)).
3. R3-1(b) kill sweep: over a (k odd, x_min == 3 mod 4) grid,
   y_0 = 2^k x_min + N is odd, 3 y_0 + 1 = 2^k (3 x_min - 1)
   exactly, v_2(3 y_0 + 1) = k + v_2(3 x_min - 1) >= k + 2, and
   T(y_0) <= (3 x_min - 1)/4 < x_min.
4. Root-box distinguisher: v_2(3N + 1 - 2^k) = k + 1 exactly.
5. Twin mirror: N = +(2^k+1)/3 at x == 1 (mod 4) gives
   3 y_0 - 1 = 2^k (3x + 1) and a twin-map kill for every x > 1,
   failing exactly at x = 1 (the trivial twin cycle).
6. Master integer identity along sampled pair orbits (generic odd N,
   not only the ray): 2^{A^y_r} N_r = 3^r N + S_y(r) - 2^k S_x(r)
   at every step, in the Z[1/2] form via exact rationals, with the
   integer reading checked whenever e_r < 0.
7. Twin-flow decomposition: mu_r = ax_r (N/2^k) - bx_r satisfies
   mu_{r+1} = (3 mu_r - 1)/2^{v_x(r)} and N_r = 2^{k_r} mu_r + by_r
   at every step.
8. Twin-side mirror: with both orbits under the 3n-1 map, the head
   flow flips both signs: mu'_{r+1} = (3 mu'_r + 1)/2^{v'_x(r)}.
9. S-bridge: the segment identity S_x(q) = x_0 Delta_p +
   2^{p-k}(x_q - 2^k x_0) on random orbit segments and shifts k, and
   the hover-root reading S = x_0 Delta + 2^{p-k} N when the segment
   endpoint is the root state 2^k x_0 + N.

Runtime: ~0.2 s with --quick, ~1.5 s full (wider grids, longer orbits).
"""

import random
import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def v2(n):
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def t_step(x):
    """Exact 3n+1 dynamics: returns (T(x), v_2(3x+1))."""
    z = 3 * x + 1
    v = v2(z)
    return z >> v, v


def t_twin(x):
    """Exact 3n-1 dynamics: returns (T'(x), v_2(3x-1))."""
    z = 3 * x - 1
    v = v2(z)
    return z >> v, v


def orbit(x0, steps, twin=False):
    """Orbit with word data: (xs, vs, A, S) per the affine expansion."""
    step = t_twin if twin else t_step
    xs, vs = [x0], []
    for _ in range(steps):
        x, v = step(xs[-1])
        xs.append(x)
        vs.append(v)
    a = [0]
    for v in vs:
        a.append(a[-1] + v)
    s = [0]
    for r in range(steps):
        s.append(3 * s[-1] + (1 << a[r]))  # S(r+1) = 3 S(r) + 2^{A_r}
    return xs, vs, a, s


def main():
    parser = evidence_parser(__doc__.splitlines()[0])
    args = parser.parse_args()
    checker = Checker()
    quick = args.quick
    rng = random.Random(351)

    # -- 1. ray table --------------------------------------------------
    k_max = 21 if quick else 41
    rays = {k: -((1 << k) + 1) // 3 for k in range(1, k_max + 1, 2)}
    checker.check('ray integrality: 3 | 2^k + 1 for every odd k in range',
                  all(((1 << k) + 1) % 3 == 0 for k in rays))
    checker.check('ray table: k = 1, 3, 5, 7 -> N = -1, -3, -11, -43',
                  [rays[k] for k in (1, 3, 5, 7)] == [-1, -3, -11, -43])

    # -- 2. mod-4 pin ---------------------------------------------------
    x_max = 20001 if quick else 200001
    ok = True
    for x in range(5, x_max, 4):       # x == 1 (mod 4), x > 1
        nxt, v = t_step(x)
        ok = ok and v >= 2 and nxt <= (3 * x + 1) // 4 < x
    checker.check('mod-4 pin: every x == 1 (mod 4), 1 < x < '
                  f'{x_max}, has v_2(3x+1) >= 2 and T(x) < x', ok)

    # -- 3-4. R3-1(b) kill sweep + distinguisher ------------------------
    xs_grid = range(3, 4003 if quick else 40003, 4)  # x == 3 (mod 4)
    ok_kill = ok_box = True
    for k, n_root in rays.items():
        ok_box = ok_box and v2(3 * n_root + 1 - (1 << k)) == k + 1
        for x in list(xs_grid)[:200] + [rng.randrange(3, 10 ** 12, 4)
                                        for _ in range(50)]:
            y0 = (1 << k) * x + n_root
            if y0 <= 0:
                continue
            lhs = 3 * y0 + 1
            ok_kill = (ok_kill and y0 % 2 == 1
                       and lhs == (1 << k) * (3 * x - 1)
                       and v2(lhs) == k + v2(3 * x - 1)
                       and v2(3 * x - 1) >= 2
                       and t_step(y0)[0] <= (3 * x - 1) // 4 < x)
    checker.check('R3-1(b): exact step-1 kill on the whole (k, x_min) '
                  'grid incl. random 1e12-scale minima', ok_kill)
    checker.check('root-box distinguisher: v_2(3N + 1 - 2^k) = k + 1 '
                  'exactly on every ray', ok_box)

    # -- 5. twin mirror --------------------------------------------------
    ok_tw = True
    for k in list(rays)[:6]:
        n_plus = ((1 << k) + 1) // 3
        for x in range(5, 2001, 4):    # x == 1 (mod 4), x > 1
            y0 = (1 << k) * x + n_plus
            ok_tw = (ok_tw and 3 * y0 - 1 == (1 << k) * (3 * x + 1)
                     and t_twin(y0)[0] <= (3 * x + 1) // 4 < x)
        # failure exactly at x = 1: (3x+1)/4 = 1 = x, no descent
        y0 = (1 << k) + n_plus
        ok_tw = ok_tw and not t_twin(y0)[0] < 1
    checker.check('twin mirror: kill transports for every x_min > 1 and '
                  'fails exactly at the trivial twin cycle x_min = 1',
                  ok_tw)

    # -- 6-7. master identity + twin flow --------------------------------
    n_orbits = 40 if quick else 200
    steps = 60 if quick else 300
    ok_mi = ok_int = ok_head = ok_split = True
    seen_neg_e = 0
    for _ in range(n_orbits):
        k = rng.choice(list(rays))
        x0 = rng.randrange(3, 10 ** 9, 2)
        n0 = (rays[k] if rng.random() < 0.3
              else rng.randrange(-10 ** 6, 10 ** 6) * 2 + 1)  # odd N
        y0 = (1 << k) * x0 + n0
        if y0 <= 0:
            continue
        xs, vx, ax, sx = orbit(x0, steps)
        ys, vy, ay, sy = orbit(y0, steps)
        mhat = Fraction(n0, 1 << k)
        for r in range(steps + 1):
            rhs = 3 ** r * n0 + sy[r] - (1 << k) * sx[r]
            # Z[1/2] master identity: 2^{A^y_r} (y_r - 2^{k_r} x_r) = rhs
            k_r = k + ax[r] - ay[r]
            n_r = ys[r] - Fraction(2) ** k_r * xs[r]  # defect, Z[1/2]
            ok_mi = ok_mi and (1 << ay[r]) * n_r == rhs
            if k_r > 0:                # regime e_r < 0: integer reading
                seen_neg_e += 1
                ok_int = ok_int and (1 << ay[r]) * (
                    ys[r] - (1 << k_r) * xs[r]) == rhs
            # twin-flow split and recursion
            mu = Fraction(3 ** r) / (1 << ax[r]) * mhat - \
                Fraction(sx[r], 1 << ax[r])
            by = Fraction(sy[r], 1 << ay[r])
            ok_split = ok_split and Fraction(2) ** k_r * mu + by == n_r
            if r < steps:
                mu_next = Fraction(3 ** (r + 1)) / (1 << ax[r + 1]) * \
                    mhat - Fraction(sx[r + 1], 1 << ax[r + 1])
                ok_head = ok_head and \
                    mu_next == (3 * mu - 1) / (1 << vx[r])
    checker.check('master identity: Z[1/2] form exact at every step of '
                  f'{n_orbits} sampled pair orbits', ok_mi)
    checker.check('master identity: integer reading in the regime '
                  f'e_r < 0 ({seen_neg_e} step instances)',
                  ok_int and seen_neg_e > 0)
    checker.check('twin flow: mu_{r+1} = (3 mu_r - 1)/2^{v_x(r)} at '
                  'every step (the 3n-1 affine form, x-word driven)',
                  ok_head)
    checker.check('twin flow: exact split N_r = 2^{k_r} mu_r + by_r',
                  ok_split)

    # -- 8. twin-side mirror ---------------------------------------------
    ok_mirror = True
    for _ in range(n_orbits // 4):
        k = rng.choice([1, 3, 5])
        x0 = rng.randrange(7, 10 ** 6, 2)
        n0 = rng.randrange(-999, 999, 2)
        y0 = (1 << k) * x0 + n0
        if y0 <= 3:
            continue
        # both orbits under the twin (3n-1) map; short, stay positive
        xs, vx, ax, sx = orbit(x0, 25, twin=True)
        mhat = Fraction(n0, 1 << k)
        for r in range(25):
            mu = Fraction(3 ** r) / (1 << ax[r]) * mhat + \
                Fraction(sx[r], 1 << ax[r])
            mu_next = Fraction(3 ** (r + 1)) / (1 << ax[r + 1]) * mhat + \
                Fraction(sx[r + 1], 1 << ax[r + 1])
            ok_mirror = ok_mirror and \
                mu_next == (3 * mu + 1) / (1 << vx[r])
    checker.check("twin-side mirror: mu'_{r+1} = (3 mu'_r + 1)/2^{v'} — "
                  'both signs flipped', ok_mirror)

    # -- 9. S-bridge -------------------------------------------------------
    ok_seg = ok_hover = True
    for _ in range(n_orbits):
        x0 = rng.randrange(3, 10 ** 9, 2)
        q = rng.randrange(1, 40)
        k = rng.randrange(1, 12)
        xs, vx, ax, sx = orbit(x0, q)
        p = ax[q] + k
        delta = (1 << p) - 3 ** q
        ok_seg = ok_seg and sx[q] == x0 * delta + \
            (1 << (p - k)) * (xs[q] - (1 << k) * x0)
        # hover-root reading: endpoint = root state 2^k x0 + N
        n0 = xs[q] - (1 << k) * x0
        ok_hover = ok_hover and sx[q] == x0 * delta + (1 << (p - k)) * n0
    checker.check('S-bridge segment identity on random segments and '
                  'shifts k', ok_seg)
    checker.check('S-bridge hover reading: S = x_0 Delta + 2^{p-k} N at '
                  'the root state', ok_hover)

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
