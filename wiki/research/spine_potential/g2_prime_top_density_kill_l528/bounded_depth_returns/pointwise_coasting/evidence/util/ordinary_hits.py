"""Exact finite ordinary-hit controls and full-depth certificates.

The source sets, coefficient sets, cut windows and Hensel parameters are
explicit below. Every assertion is an optimization-safe require() check.
No private discovery output is read. These finite histories do not supply
an infinite ordinary orbit or cofinal incidence.
"""

from bisect import bisect_left, bisect_right
from fractions import Fraction as F

from .arithmetic import require


def step(x, q=3, c=1):
    return (q * x + c) // 2 if x % 2 else x // 2


def orbit(n, q=3, c=1, cap=100000):
    xs, seen = ([], {})
    x = n
    while x not in seen and len(xs) < cap:
        seen[x] = len(xs)
        xs.append(x)
        x = step(x, q, c)
    return (xs, seen.get(x))


def palette(q=3, radius=2, den=None, offset=2):
    den = den or 4 * q
    return sorted(
        {
            (F(2) ** i * F(q) ** j, F(b, den))
            for i in range(-radius, radius + 1)
            for j in range(-1, 2)
            for b in range(-offset * den, offset * den + 1)
        }
    )


def normalized_step(A, B, e, q=3, c=1):
    delta = (e + B.numerator % 2) % 2
    An = F(q) ** (delta - e) * A
    Bn = (q**delta * B + c * delta - c * An * e) / 2
    require(
        An.numerator % 2 and An.denominator % 2 and Bn.denominator % 2,
        'exact obligation: An.numerator % 2 and An.denominator % 2 and Bn.denominator % 2',
    )
    return (An, Bn, delta)


def normalized_periodic(word, q=3, c=1, cycles=30):
    require(word[0] == 1, 'exact obligation: word[0] == 1')
    A, B = (F(1, q), -F(q + c, 2 * q))
    states = []
    for t in range(1, len(word) * cycles):
        e = word[t % len(word)]
        A, B, delta = normalized_step(A, B, e, q, c)
        if t % len(word) == 0:
            states.append(dict(t=t, A=str(A), B=str(B)))
    a, b = (F(1), F(0))
    for e in word:
        a = q**e * a / 2
        b = (q**e * b + c * e) / 2
    n = b / (1 - a)
    m = (n - 1) / 2
    return dict(
        q=q,
        c=c,
        word=''.join(map(str, word)),
        n=str(n),
        m=str(m),
        samples=states[:6] + states[-2:],
    )


def valuation(f):

    def vz(n):
        return (abs(n) & -abs(n)).bit_length() - 1

    return 1000000 if not f else vz(f.numerator) - vz(f.denominator)


def arithmetic_controls():
    out = []
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        pal = palette(q)
        av = max((valuation(a) for a, b in pal))
        bv = min((valuation(b) for a, b in pal if b))
        x = F(3)
        first = None
        last_integral_hit = -1
        for t in range(100):
            if x.denominator != 1 and first is None:
                first = t
            if first is not None:
                require(
                    valuation(x) == -1 - (t - first),
                    'exact obligation: valuation(x) == -1 - (t - first)',
                )
            if any(((a * x + b).denominator == 1 for a, b in pal)):
                last_integral_hit = t
            e = (1, 1, 0)[t % 3]
            x = (q**e * x + c * e) / 2
        require(
            last_integral_hit <= first - 1 + av - bv,
            'exact obligation: last_integral_hit <= first - 1 + av - bv',
        )
        rows = []
        for n in [27, 6171, 8**15 - 5, 17948509257119]:
            m = (n - 1) // 2
            x, y = (step(n, q, c), m)
            A, B = (F(1, q), -F(q + c, 2 * q))
            escapes = []
            original_u = n + 1 >> valuation(F(n + 1))
            first_lower = None
            for s in range(1200):
                require(A * x + B == y, 'exact obligation: A * x + B == y')
                require(
                    B.denominator == 1 or A.denominator % B.denominator == 0,
                    'exact obligation: B.denominator == 1 or A.denominator % B.denominator == 0',
                )
                if q == 3 and c == 1:
                    u = x + 1 >> valuation(F(x + 1))
                    if u < original_u and first_lower is None:
                        first_lower = s + 1
                if (
                    s + 1 >= n.bit_length()
                    and (A < F(1, 9) or A > 9 or abs(B) > 2)
                    and (len(escapes) < 2)
                ):
                    escapes.append(
                        dict(
                            input_t=s + 1,
                            output_s=s,
                            input=str(x),
                            output=str(y),
                            A=str(A),
                            B=str(B),
                            no_smaller_input_odd_part_so_far=first_lower is None
                            if (q, c) == (3, 1)
                            else None,
                        )
                    )
                A, B, delta = normalized_step(A, B, x % 2, q, c)
                require(delta == y % 2, 'exact obligation: delta == y % 2')
                x, y = (step(x, q, c), step(y, q, c))
            rows.append(
                dict(
                    n=str(n),
                    bits=n.bit_length(),
                    first_lower_odd_part=first_lower,
                    post_boundary_escapes=escapes,
                )
            )
        out.append(
            dict(
                q=q,
                c=c,
                formal_first_noninteger=first,
                largest_slope_v2=av,
                smallest_offset_v2=bv,
                formal_last_any_integer_palette_hit=last_integral_hit,
                ordinary=rows,
            )
        )
    return out


def prefix_bank(n, q=3, c=1, cap=30000):
    m = (n - 1) // 2
    xs, xc = orbit(n, q, c, cap)
    ys, yc = orbit(m, q, c, cap)
    Bn = n.bit_length()

    def value(zs, cyc, j):
        if j < len(zs):
            return zs[j]
        require(cyc is not None, 'exact obligation: cyc is not None')
        return zs[cyc + (j - cyc) % (len(zs) - cyc)]

    A, B = (F(1, q), -F(q + c, 2 * q))
    pal = {(F(1, 2), F(-1, 2)), (F(1), F(0))}
    for t in range(1, Bn + 1):
        require(
            A * value(xs, xc, t) + B == value(ys, yc, t - 1),
            'exact obligation: A * value(xs, xc, t) + B == value(ys, yc, t - 1)',
        )
        pal.add((A, B))
        A, B, _ = normalized_step(A, B, value(xs, xc, t) % 2, q, c)
    ypos = {y: s for s, y in enumerate(ys)}
    s = 0
    failure = None
    bad = []
    a, b = (F(1, 2), F(-1, 2))
    oy = [0]
    for y in ys:
        oy.append(oy[-1] + y % 2)
    original_u = n + 1 >> valuation(F(n + 1))
    first_lower = None
    for t, x in enumerate(xs[1:1500], start=1):
        if (
            q == 3
            and c == 1
            and (x + 1 >> valuation(F(x + 1)) < original_u)
            and (first_lower is None)
        ):
            first_lower = t
        hits = []
        for ap, bp in pal:
            z = ap * x + bp
            if z.denominator != 1 or z not in ypos:
                continue
            sn = ypos[z]
            if sn < s and yc is not None and (sn >= yc):
                period = len(ys) - yc
                sn += (s - sn + period - 1) // period * period
            if sn >= s:
                hits.append((sn, ap, bp))
        if not hits:
            failure = dict(
                t=t,
                x=str(x),
                previous_output_s=s,
                after_last_bit=t >= Bn,
                first_lower_input_odd_part=first_lower,
            )
            break
        sn, ap, bp = min(hits)
        k = sn - s

        def op(j):
            if j < len(oy):
                return oy[j]
            require(yc is not None, 'exact obligation: yc is not None')
            cycles, rest = divmod(j - yc, len(ys) - yc)
            return oy[yc] + cycles * (oy[-1] - oy[yc]) + oy[yc + rest] - oy[yc]

        R = F(q ** (op(sn) - op(s)), 2**k) * a / (ap * F(q ** (xs[t - 1] % 2), 2))
        if R != 1:
            bad.append(
                dict(
                    t=t - 1,
                    s=s,
                    k=k,
                    R=str(R),
                    a=str(a),
                    b=str(b),
                    an=str(ap),
                    bn=str(bp),
                    x=str(xs[t - 1]),
                    y=str(value(ys, yc, s)),
                    xp=str(x),
                    yp=str(value(ys, yc, sn)),
                )
            )
        s, a, b = (sn, ap, bp)
    return dict(
        q=q,
        c=c,
        n=str(n),
        m=str(m),
        bits=Bn,
        palette=len(pal),
        full_output_future_known=yc is not None,
        first_failure=failure,
        nonexact_edges=bad[:12],
    )


def boundary_box(n, q=3, c=1, cap=30000, stop_on_descent=False):
    m = (n - 1) // 2
    xs, xc = orbit(n, q, c, cap)
    ys, yc = orbit(m, q, c, cap)

    def value(zs, cyc, j):
        if j < len(zs):
            return zs[j]
        require(cyc is not None, 'exact obligation: cyc is not None')
        return zs[cyc + (j - cyc) % (len(zs) - cyc)]

    A, B = (F(1, q), -F(q + c, 2 * q))
    slopes = {F(1, 2), F(1)}
    H = F(1, 2)
    for t in range(1, n.bit_length() + 1):
        slopes.add(A)
        H = max(H, abs(B))
        A, B, _ = normalized_step(A, B, value(xs, xc, t) % 2, q, c)
    low, high = (min(slopes - {F(1, 2)}), max(slopes))
    a = low
    while a <= high:
        slopes.add(a)
        a *= q
    values = sorted(ys)
    positions = {v: s for s, v in enumerate(ys)}
    s = 0
    first_lower = None
    orig = n + 1 >> valuation(F(n + 1))
    failure = None
    max_clock = 0
    tested = 0
    for t, x in enumerate(xs[1:1500], start=1):
        tested = t
        if (
            q == 3
            and c == 1
            and (x + 1 >> valuation(F(x + 1)) < orig)
            and (first_lower is None)
        ):
            first_lower = t
        if stop_on_descent and first_lower is not None:
            break
        hit = None
        for a in slopes:
            lo, hi = (a * x - H, a * x + H)
            for v in values[bisect_left(values, lo) : bisect_right(values, hi)]:
                sn = positions[v]
                if sn < s and yc is not None and (sn >= yc):
                    period = len(ys) - yc
                    sn += (s - sn + period - 1) // period * period
                if sn >= s and (hit is None or sn < hit):
                    hit = sn
        if hit is None:
            failure = dict(
                t=t,
                x=str(x),
                previous_output_s=s,
                after_last_bit=t >= n.bit_length(),
                first_lower_input_odd_part=first_lower,
            )
            break
        max_clock = max(max_clock, hit - s)
        s = hit
    return dict(
        q=q,
        c=c,
        n=str(n),
        bits=n.bit_length(),
        slope_count=len(slopes),
        min_slope=str(min(slopes)),
        max_slope=str(max(slopes)),
        offset_bound=str(H),
        full_output_future_known=yc is not None,
        first_failure=failure,
        first_lower_input_odd_part=first_lower,
        max_advance=max_clock,
        tested=tested,
    )


def full_depth_from_cycle(xs, cyc):
    require(cyc is not None, 'exact obligation: cyc is not None')
    D = [0] * len(xs)
    for t in range(cyc, len(xs)):
        D[t] = max(
            (
                3 * valuation(F(xs[cyc + (t - cyc + h) % (len(xs) - cyc)] + 1)) - 2 * h
                for h in range(len(xs) - cyc)
            )
        )
    for t in range(cyc - 1, -1, -1):
        D[t] = max(3 * valuation(F(xs[t] + 1)), D[t + 1] - 2)
    return D


def local_depth(z):
    J = 13 * (z + 1).bit_length()
    x = z
    best = 0
    for j in range(J + 1):
        best = max(best, 3 * valuation(F(x + 1)) - 2 * j)
        x = step(x)
    return best


def final_controls():

    def order(x):
        d = valuation(F(x + 1))
        return (x + 1 >> d, d)

    require(3**200 < 2**317, 'exact obligation: 3 ** 200 < 2 ** 317')
    for n in range(1, 257):
        xs, cyc = orbit(n)
        require(
            local_depth(n) == full_depth_from_cycle(xs, cyc)[0],
            'exact obligation: local_depth(n) == full_depth_from_cycle(xs, cyc)[0]',
        )
    witnesses = []
    for n, cut in [(7, 5), (507, 10), (8**31 - 5, 101), (17948509257119, 46)]:
        xs, xc = orbit(n)
        ys, yc = orbit((n - 1) // 2)
        require(
            all((order(x) >= order(n) for x in xs[: cut + 1])),
            'exact obligation: all((order(x) >= order(n) for x in xs[:cut + 1]))',
        )
        Dx, Dy = (full_depth_from_cycle(xs, xc), full_depth_from_cycle(ys, yc))
        row = dict(
            n=str(n),
            m=str((n - 1) // 2),
            order_n=order(n),
            order_m=order((n - 1) // 2),
            cut=cut,
            input_prefix_minimum=True,
            D_input_0=Dx[0],
            input_initial_pd=Dx[0] == 3 * order(n)[1],
        )
        if n == 507:
            require(
                (xs[9], ys[8], xs[10], ys[55]) == (724, 728, 362, 122),
                'exact obligation: (xs[9], ys[8], xs[10], ys[55]) == (724, 728, 362, 122)',
            )
            require(
                sum((y % 2 for y in ys[8:55])) == 28,
                'exact obligation: sum((y % 2 for y in ys[8:55])) == 28',
            )
            row.update(
                input_cuts=[(t, xs[t], Dx[t]) for t in (9, 10)],
                output_cuts=[(s, ys[s], Dy[s]) for s in (8, 55)],
                edge=prefix_bank(n)['nonexact_edges'][0],
            )
        witnesses.append(row)
    controls = []
    for q, c, seeds in [(3, -1, [1, 5, 7, 10, 17]), (5, 1, [1, 13, 27, 43, 83])]:
        for n in seeds:
            xs, cyc = orbit(n, q, c, cap=1000)
            require(cyc is not None, 'exact obligation: cyc is not None')
            fixed_odd = any(((q - 2) * x + c == 0 for x in xs))
            if not fixed_odd:
                for x in xs:
                    if x % 2:
                        d = valuation(F((q - 2) * x + c))
                        y = x
                        for _ in range(d):
                            require(y % 2, 'exact obligation: y % 2')
                            y = step(y, q, c)
                        require(y % 2 == 0, 'exact obligation: y % 2 == 0')
            controls.append(
                dict(
                    q=q,
                    c=c,
                    n=n,
                    cycle=list(map(str, xs[cyc:])),
                    infinite_odd_fixed_point=fixed_odd,
                )
            )
    return dict(
        local_depth_matches_full_future_sources=256,
        witnesses=witnesses,
        native_odd_run_controls=controls,
    )


def v2(x):
    require(x, 'exact obligation: x')
    return (abs(x) & -abs(x)).bit_length() - 1


def order(x):
    d = v2(x + 1)
    return (x + 1 >> d, d)


def depth_with_witness(z):
    x, best, witness = (z, 0, (0, z, v2(z + 1)))
    for j in range(13 * (z + 1).bit_length() + 1):
        d = v2(x + 1)
        if 3 * d - 2 * j > best:
            best, witness = (3 * d - 2 * j, (j, x, d))
        x = step(x)
    return (best, witness)


def family(N):
    n, B = (8**N - 5, 3 * N)
    m = (n - 1) // 2
    x, y = (9**N - 5, 3 ** (3 * N - 3) - 1)
    a = F(3) ** (N - 3)
    b = 5 * a - 1
    require(a * x + b == y, 'exact obligation: a * x + b == y')
    xx, yy = (n, m)
    min_so_far = True
    for t in range(B):
        min_so_far &= order(xx) >= order(n)
        require(
            xx % 2 == (1, 1, 0)[t % 3], 'exact obligation: xx % 2 == (1, 1, 0)[t % 3]'
        )
        xx = step(xx)
    require(xx == x, 'exact obligation: xx == x')
    for s in range(B - 1):
        yy = step(yy)
    require(yy == y, 'exact obligation: yy == y')
    min_so_far &= order(x) >= order(n)
    Dx, wx = depth_with_witness(x)
    Dy, wy = depth_with_witness(y)
    repaired_m = n >> N
    require(
        repaired_m == 2 ** (2 * N) - 1,
        'exact obligation: repaired_m == 2 ** (2 * N) - 1',
    )
    repaired_y = 3 ** (2 * N) - 1
    require(repaired_y == x + 4, 'exact obligation: repaired_y == x + 4')
    require(
        order(repaired_m) < order(n), 'exact obligation: order(repaired_m) < order(n)'
    )
    Dr, wr = depth_with_witness(repaired_y)
    lower = None
    for j in range(10 * N + 100):
        if order(xx) < order(n):
            lower = B + j
            break
        xx = step(xx)
    return dict(
        N=N,
        B=B,
        Dx=Dx,
        Dy=Dy,
        Dx_witness=[wx[0], wx[2]],
        Dy_witness=[wy[0], wy[2]],
        input_minimum_through_boundary=min_so_far,
        first_lower_after_boundary=lower,
        slope_exponent=N - 3,
        output_four_step_depth=v2(step(step(step(step(y)))) + 1),
        deletion_output_clock=2 * N,
        deletion_Dy=Dr,
        deletion_Dy_witness=[wr[0], wr[2]],
    )


def hensel_family(max_depth=12):
    ell = 1
    out = []
    for k in range(1, max_depth + 1):
        modulus = 2 ** (k + 4)
        if pow(3, 12 * ell, modulus) != -15 % modulus:
            ell += 2 ** (k - 1)
        require(ell % 2 == 1, 'exact obligation: ell % 2 == 1')
        require(
            pow(3, 12 * ell, modulus) == -15 % modulus,
            'exact obligation: pow(3, 12 * ell, modulus) == -15 % modulus',
        )
        N = 4 * ell + 1
        row = family(N)
        row.update(requested_depth=k, ell=ell)
        require(
            row['output_four_step_depth'] >= k,
            "exact obligation: row['output_four_step_depth'] >= k",
        )
        out.append(row)
    return out


def deletion_bank(n):
    bank = sorted({n >> j for j in range(1, n.bit_length()) if n >> j})
    require(
        all((order(m) < order(n) for m in bank)),
        'exact obligation: all((order(m) < order(n) for m in bank))',
    )
    return bank


def source_palette(n, xs):
    B = n.bit_length()
    P = set(palette())
    odd = 0
    for j in range(1, B):
        odd += xs[j - 1] % 2
        m = n >> j
        A = F(1, 3**odd)
        Beta = F(m) - A * xs[j]
        require(Beta.denominator % 2, 'exact obligation: Beta.denominator % 2')
        y = m
        for t in range(j, B + 1):
            require(A * xs[t] + Beta == y, 'exact obligation: A * xs[t] + Beta == y')
            P.add((A, Beta))
            A, Beta, delta = normalized_step(A, Beta, xs[t] % 2)
            require(delta == y % 2, 'exact obligation: delta == y % 2')
            y = step(y)
    return sorted(P)


def multi_source(n, V=6, W=6, carry_palette=False):
    bank = deletion_bank(n)
    xs, xc = orbit(n)
    require(xc is not None, 'exact obligation: xc is not None')
    Dx = full_depth_from_cycle(xs, xc)
    loss = next((t for t, x in enumerate(xs) if order(x) < order(n)), len(xs))
    union = {}
    for m in bank:
        ys, yc = orbit(m)
        require(yc is not None, 'exact obligation: yc is not None')
        Dy = full_depth_from_cycle(ys, yc)
        for s, y in enumerate(ys):
            if y not in union:
                union[y] = (m, s, Dy[s])
            else:
                require(union[y][2] == Dy[s], 'exact obligation: union[y][2] == Dy[s]')
    P = source_palette(n, xs) if carry_palette else palette()
    half_orbit, half_cycle = orbit((n - 1) // 2)
    require(
        half_cycle is not None, 'half-source comparison has a complete output future'
    )
    half_values = set(half_orbit)
    rows = []
    for t in range(n.bit_length(), loss):
        if Dx[t] > V:
            continue
        hits = []
        half_hits = 0
        for a, b in P:
            y = a * xs[t] + b
            half_hits += y.denominator == 1 and y in half_values
            if y.denominator == 1 and y in union:
                m, s, Dy = union[y]
                hits.append((Dy, m, s, a, b, y))
        good = [h for h in hits if h[0] <= W]
        hit = min(good) if good else None
        rows.append(
            dict(
                t=t,
                Dx=Dx[t],
                hits=len(hits),
                half_hits=half_hits,
                good=len(good),
                example=None
                if hit is None
                else dict(
                    Dy=hit[0],
                    m=str(hit[1]),
                    s=hit[2],
                    a=str(hit[3]),
                    b=str(hit[4]),
                    y=str(hit[5]),
                ),
            )
        )
    return dict(
        n=str(n),
        bits=n.bit_length(),
        sources=len(bank),
        palette_size=len(P),
        unique_output_states=len(union),
        loss=loss,
        anchors=len(rows),
        any_hit_anchors=sum((r['hits'] > 0 for r in rows)),
        half_hit_anchors=sum((r['half_hits'] > 0 for r in rows)),
        certified_anchors=sum((r['good'] > 0 for r in rows)),
        rows=rows,
    )


def bank_controls():
    for n in range(2, 10000):
        deletion_bank(n)

    def native_order(n, q, c):
        z = (q - 2) * n + c
        if z == 0:
            return None
        d = v2(z)
        return (z >> d, d)

    failures = []
    for q, c in [(3, -1), (5, 1)]:
        for n in range(3, 300):
            if native_order(n, q, c) is None:
                continue
            bad = [
                m
                for m in deletion_bank(n)
                if native_order(m, q, c) is not None
                and native_order(m, q, c) >= native_order(n, q, c)
            ]
            if bad:
                failures.append(
                    dict(
                        q=q,
                        c=c,
                        n=n,
                        m=bad[0],
                        order_n=native_order(n, q, c),
                        order_m=native_order(bad[0], q, c),
                    )
                )
                break
    return dict(positive_three_payment_checked=9998, cousin_native_failures=failures)


def family_controls():
    rows = []
    for N in (3, 5, 7, 15):
        n = 8**N + 5
        m = 2 ** (2 * N) + 1
        x, y = (n, m)
        for j in range(3 * N):
            require(
                x % 2 == (1, 1, 0)[j % 3], 'exact obligation: x % 2 == (1, 1, 0)[j % 3]'
            )
            x = step(x, 3, -1)
        for j in range(2 * N):
            require(y % 2, 'exact obligation: y % 2')
            y = step(y, 3, -1)
        require(
            x == 9**N + 5 and y == x - 4,
            'exact obligation: x == 9 ** N + 5 and y == x - 4',
        )
        require(
            v2(n - 1) == 2 and v2(m - 1) == 2 * N,
            'exact obligation: v2(n - 1) == 2 and v2(m - 1) == 2 * N',
        )
        require(
            m - 1 >> v2(m - 1) < n - 1 >> v2(n - 1),
            'exact obligation: m - 1 >> v2(m - 1) < n - 1 >> v2(n - 1)',
        )
        rows.append(
            dict(
                q=3,
                c=-1,
                N=N,
                input_bitlength=n.bit_length(),
                input_cut=3 * N,
                output_cut=2 * N,
                a='1',
                b='-4',
                paid_native=True,
            )
        )
    for N in (8, 16, 24):
        n = 7 * (8**N - 1) // 17
        require(
            17 * n == 7 * (8**N - 1), 'exact obligation: 17 * n == 7 * (8 ** N - 1)'
        )
        m = (4**N - 1) // 3
        require(3 * m == 4**N - 1, 'exact obligation: 3 * m == 4 ** N - 1')
        x, y = (n, m)
        for j in range(3 * N):
            require(
                x % 2 == (1, 1, 0)[j % 3], 'exact obligation: x % 2 == (1, 1, 0)[j % 3]'
            )
            x = step(x, 5, 1)
        for j in range(2 * N):
            require(y % 2, 'exact obligation: y % 2')
            y = step(y, 5, 1)
        require(
            x == 7 * (25**N - 1) // 17 and 21 * y == 17 * x,
            'exact obligation: x == 7 * (25 ** N - 1) // 17 and 21 * y == 17 * x',
        )
        require(
            v2(3 * n + 1) == 2 and v2(3 * m + 1) == 2 * N,
            'exact obligation: v2(3 * n + 1) == 2 and v2(3 * m + 1) == 2 * N',
        )
        require(
            3 * m + 1 >> v2(3 * m + 1) < 3 * n + 1 >> v2(3 * n + 1),
            'exact obligation: 3 * m + 1 >> v2(3 * m + 1) < 3 * n + 1 >> v2(3 * n + 1)',
        )
        rows.append(
            dict(
                q=5,
                c=1,
                N=N,
                input_bitlength=n.bit_length(),
                input_cut=3 * N,
                output_cut=2 * N,
                a='17/21',
                b='0',
                paid_native=True,
            )
        )
    return rows


def noncanonical_bank(n, V=6, W=6):
    xs, xc = orbit(n)
    Dx = full_depth_from_cycle(xs, xc)
    Ox = [0]
    for x in xs:
        Ox.append(Ox[-1] + x % 2)
    loss = next((t for t, x in enumerate(xs) if order(x) < order(n)), len(xs))
    union = {}
    for j in range(1, n.bit_length()):
        m = n >> j
        ys, yc = orbit(m)
        Dy = full_depth_from_cycle(ys, yc)
        Q = 0
        for s, y in enumerate(ys):
            if y > 2 and Dy[s] <= W:
                union.setdefault(y, []).append((m, j, s, Q, Dy[s]))
            Q += y % 2
    P = palette()
    count = anchors = 0
    examples = []
    for t in range(n.bit_length(), loss):
        if Dx[t] > V:
            continue
        anchors += 1
        at_this_cut = 0
        for a, b in P:
            y = a * xs[t] + b
            if y.denominator != 1 or y not in union:
                continue
            for m, j, s, Q, Dy in union[y]:
                natural = F(2) ** (t - s - j) * F(3) ** (Q - Ox[t])
                if natural == a:
                    continue
                at_this_cut += 1
                if len(examples) < 3:
                    require(
                        local_depth(int(y)) == Dy,
                        'exact obligation: local_depth(int(y)) == Dy',
                    )
                    examples.append(
                        dict(
                            t=t,
                            s=s,
                            j=j,
                            m=str(m),
                            x=str(xs[t]),
                            y=str(y),
                            a=str(a),
                            b=str(b),
                            natural_a=str(natural),
                            Dx=Dx[t],
                            Dy=Dy,
                        )
                    )
        count += at_this_cut > 0
    return dict(
        n=str(n),
        bits=n.bit_length(),
        anchors=anchors,
        noncanonical_certified_anchors=count,
        examples=examples,
    )


def run():
    controls = final_controls()
    carry_controls = arithmetic_controls()
    periodic = normalized_periodic((1, 1, 0), cycles=12)
    require(
        periodic['n'] == '-5' and periodic['m'] == '-3',
        'periodic formal obstruction uses the negative source',
    )

    prefix = [
        prefix_bank(n) for n in (507, 17948509257119, 8**7 - 5, 8**15 - 5, 8**31 - 5)
    ]
    require(
        [r['first_failure']['t'] for r in prefix] == [14, 46, 22, 46, 94],
        'original-bit half-source palette failure cuts',
    )
    require(
        all(r['full_output_future_known'] for r in prefix),
        'prefix palette failures read complete output futures',
    )
    boxes = [boundary_box(n) for n in (7, 8**31 - 5)]
    require(
        [r['first_failure']['t'] for r in boxes] == [5, 101],
        'filled coefficient boxes fail at the displayed cuts',
    )
    require(
        all(r['full_output_future_known'] for r in boxes),
        'filled-box failures read complete output futures',
    )

    cases = [507, 17948509257119] + [8**N - 5 for N in (7, 15, 31, 63, 127)]
    bank = [multi_source(n) for n in cases]
    require(
        [r['anchors'] for r in bank] == [2, 25, 5, 7, 10, 28, 39],
        'original-minimum shallow windows have the reported sizes',
    )
    require(
        [r['loss'] for r in bank] == [11, 75, 26, 52, 104, 223, 435],
        'first strictly smaller original input orders',
    )
    require(
        [r['half_hit_anchors'] for r in bank] == [2, 0, 0, 0, 0, 0, 0],
        'half-source alone misses every tested power-family minimum window',
    )
    require(
        [r['certified_anchors'] for r in bank] == [2, 0, 5, 7, 10, 28, 39],
        'finite prefix-source bank certified-hit counts',
    )
    carry_bank = multi_source(17948509257119, carry_palette=True)
    require(
        (
            carry_bank['sources'],
            carry_bank['unique_output_states'],
            carry_bank['palette_size'],
            carry_bank['any_hit_anchors'],
        )
        == (44, 1093, 1038, 0),
        '45-bit all-prefix carry palette has no hit',
    )
    require(
        [r['t'] for r in carry_bank['rows']]
        == list(range(46, 53)) + list(range(55, 67)) + list(range(69, 75)),
        '45-bit zero-hit window is exactly the stated window',
    )

    audited = canonical = 0
    for row in bank:
        n = int(row['n'])
        xs, _ = orbit(n)
        for r in row['rows']:
            hit = r['example']
            if hit is None:
                continue
            t, s, m = r['t'], hit['s'], int(hit['m'])
            j = next(j for j in range(1, n.bit_length()) if n >> j == m)
            a, b = F(hit['a']), F(hit['b'])
            ys, _ = orbit(m)
            x, y = xs[t], ys[s]
            require(
                a * x + b == y and order(m) < order(n),
                'actual hit and original payment',
            )
            require(
                all(order(z) >= order(n) for z in xs[: t + 1]),
                'minimum through selected cut',
            )
            require(
                local_depth(x) == r['Dx'] and local_depth(y) == hit['Dy'],
                'local full-depth certificate agrees with the complete eventual orbit',
            )
            O, Q = sum(z % 2 for z in xs[:t]), sum(z % 2 for z in ys[:s])
            Cx, Cy = 2**t * x - 3**O * n, 2**s * y - 3**Q * m
            rem = n - 2**j * m
            lhs = (2**t * 3**Q - a * 2 ** (s + j) * 3**O) * n
            rhs = (
                2**t * 3**Q * rem
                - 2 ** (t + j) * Cy
                + a * 2 ** (s + j) * Cx
                + b * 2 ** (s + j + t)
            )
            require(lhs == rhs, 'two original-source carry equations at an actual hit')
            natural = F(2) ** (t - s - j) * F(3) ** (Q - O)
            audited += 1
            canonical += a == natural
    require(
        audited == canonical == 91,
        'all 91 selected certificates use their canonical labels',
    )

    noncanonical = [noncanonical_bank(n) for n in cases]
    require(
        [r['noncanonical_certified_anchors'] for r in noncanonical]
        == [2, 0, 0, 0, 0, 0, 0],
        'all-source search isolates the noncanonical reset control',
    )
    lifted = hensel_family(10)
    unique = {r['N']: r for r in lifted}
    require(
        [(r['N'], r['Dx'], r['Dy'], r['deletion_Dy']) for r in unique.values()]
        == [
            (5, 10, 10, 0),
            (261, 10, 13, 0),
            (773, 10, 16, 0),
            (1797, 10, 19, 10),
            (3845, 10, 22, 0),
        ],
        'Hensel examples retain full input and both output depth certificates',
    )
    require(
        all(r['input_minimum_through_boundary'] for r in lifted),
        'Hensel source prefixes retain their original minimum through the last bit',
    )
    require(
        [r['first_lower_after_boundary'] for r in unique.values()]
        == [17, 974, 2973, 6724, 15407],
        'Hensel first smaller input orders',
    )
    return dict(
        local_controls=controls,
        carry_controls=carry_controls,
        periodic=periodic,
        prefix_banks=prefix,
        filled_boxes=boxes,
        source_bank=bank,
        carry_bank=carry_bank,
        selected_certificates=audited,
        noncanonical=noncanonical,
        hensel=list(unique.values()),
        payment_controls=bank_controls(),
        cousin_hits=family_controls(),
    )
