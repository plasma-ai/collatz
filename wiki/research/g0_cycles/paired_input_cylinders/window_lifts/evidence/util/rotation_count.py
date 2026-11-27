"""Exact multi-arc, rotation-denominator and confined-choice checks."""

def check_rotation_count():
    """Exact tests of rotation gcd and an explicit confined binary choice family."""
    from fractions import Fraction as F
    from itertools import product
    from math import gcd
    from random import Random

    BRANCH = ((16, 9, 0), (32, 27, 1), (64, 81, 5))


    def req(b, msg):
        if not b:
            raise ValueError(msg)


    def aff(w):
        p, q, t = 1, 1, 0
        for j in w:
            pp, qq, tt = BRANCH[j]
            t = qq*t + p*tt
            p, q = p*pp, q*qq
        return p, q, t


    rng = Random(4)
    for _ in range(2000):
        u = [[rng.randrange(3) for _ in range(rng.randint(1, 6))] for _ in range(2)]
        v = [x[:] for x in u]
        for x in v:
            rng.shuffle(x)
        b = [[rng.randrange(3) for _ in range(rng.randint(0, 6))] for _ in range(2)]
        left = aff(u[0] + b[0] + u[1] + b[1])[2]
        right = aff(v[0] + b[0] + v[1] + b[1])[2]
        delta = [aff(u[j])[2] - aff(v[j])[2] for j in range(2)]
        target = aff(b[1])[1] * (aff(b[0] + u[1])[1]*delta[0]
                                   + aff(u[0] + b[0])[0]*delta[1])
        req(left - right == target, 'two-arc identity fails')


    def rotation_check(w):
        p, q, t0 = aff(w)
        D = p-q
        req(D != 0, 'zero conductor')
        common = gcd(D, t0)
        h = abs(D)
        diffs = []
        phases = []
        for i in range(len(w)):
            t = aff(w[i:] + w[:i])[2]
            phases.append(F(t, D))
            h = gcd(h, t-t0)
            diffs.append(F(t-t0, D))
        if len(set(w)) > 1:
            req(h == common, 'full rotation differences do not recover gcd')
        d = abs(D)//common
        for i, j in enumerate(w):
            p1, q1, _ = BRANCH[j]
            gap = phases[(i+1) % len(w)] - phases[i]
            req(gap.denominator == d // gcd(d, p1-q1), 'edge denominator identity fails')
        return dict(word=''.join(map(str, w)), D=str(D), g=str(common), d=str(d),
                    min_z=str(min(phases)), max_z=str(max(phases)),
                    rotation_difference_gcd=str(h),
                    integral_rotations=sum(x.denominator == 1 for x in diffs))

    rotations = 0
    for n in range(1, 9):
        for w in product(range(3), repeat=n):
            rotation_check(w)
            rotations += 1
    guarded = rotation_check((2, 1)*17 + (1,)*7)
    req(F(guarded['min_z']) > 11, 'guarded rotation control fails')


    def skeleton(n):
        # The auxiliary h is a homogeneous multiplier, not a native orbit value.
        h = F(6, 5)
        out = []
        choices = 0
        for _ in range(n):
            req(1 <= h < F(81, 64), 'base multiplier left invariant interval')
            if h < F(32, 27):
                # Either 12 or 21 has multiplier 2187/2048.
                req(F(27, 32) <= h*F(27, 32) < F(3, 2), 'first ordering interval fails')
                req(F(27, 32) <= h*F(81, 64) < F(3, 2), 'second ordering interval fails')
                h *= F(2187, 2048)
                out.append(True)
                choices += 1
            else:
                h *= F(27, 32)
                out.append(False)
        req(1 <= h < F(81, 64), 'last base multiplier left interval')
        return out, choices, h


    def instantiate(shape, bits):
        it = iter(bits)
        w = []
        for is_pair in shape:
            if is_pair:
                w.extend((1, 2) if next(it) == 0 else (2, 1))
            else:
                w.append(1)
        return tuple(w)


    rows = []
    for n in (13, 32, 64, 128, 512, 1024):
        shape, r, h = skeleton(n)
        words = product((0, 1), repeat=r) if n == 13 else [
            (0,)*r, (1,)*r, tuple(rng.randrange(2) for _ in range(r))]
        all_min = None
        tested = 0
        for bits in words:
            w = instantiate(shape, bits)
            p, q, tau = aff(w)
            req(F(q, p) == h/F(6, 5), 'skeleton and word counts differ')
            hh = F(6, 5)
            for j in w:
                pp, qq, _ = BRANCH[j]
                hh *= F(qq, pp)
                req(F(27, 32) <= hh < F(3, 2), 'full word left homogeneous strip')
            if p > q:
                z = F(tau, p-q)
                minimum = z
                for j in w:
                    pp, qq, tt = BRANCH[j]
                    z = (qq*z+tt)/pp
                    minimum = min(minimum, z)
                all_min = minimum if all_min is None else min(all_min, minimum)
            tested += 1
        rows.append(dict(macro_steps=n, independent_choices=r, blocks=n+r,
                         mass=5*n+6*r, rows=3*n+4*r, words_tested=tested,
                         contracting=h<F(6, 5), sampled_min_z=(str(all_min) if n <= 32 or all_min is None else {'floor': all_min.numerator // all_min.denominator, 'denominator_bits': all_min.denominator.bit_length()}),
                         count_coprime=gcd(n, r)==1))

    # The exact inequality e0 < 13 follows from c < 24/41, i.e. log2(3) < 65/41.
    req(3**41 < 2**65, 'exponent upper bound 13 fails')
    # c > 4/7 guarantees expansion of a pair 12, c < 2/3 descent of a 1.
    req(3**7 > 2**11 and 3**3 < 2**5, 'skeleton drift signs fail')
    out = dict(two_arc_cases=2000, exhaustive_rotation_words=rotations,
               guarded_rotation_example=guarded, confined_family=rows,
               uniform_strip_multiplier_ratio='16/9',
               count_exponent='e0=(2+2c)/(2-3c)<13<15, c=log2(3)-1',
               scope='limit of the single-window counting inequality; not a barrier to exact rotation arithmetic')
    return out
