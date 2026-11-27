"""Exact local resets, bounded exhaustive comparison and original mixed intervals."""
from .arithmetic import OUT, F, need, WHOLE, PRE, make_source, A, full_trace, min_product, W19, Z19
from .envelopes import step, v2, v3, p3, extend_cycles
def local_resets():
    rows = []
    for h in (1, 2, 5, 12, 22, 40, 80):
        J = h
        z = 3 ** J
        unit = pow(206, -1, z) + z
        x = 2 ** h * ((206 * unit - 1) // z) - 1
        y = 2 ** h * unit
        C = 206 * y - z * (x + 1)
        need(C == 2 ** h and v3(y) == 0 and (x > 0) and (y > 0), 'residual_resets: C == 2 ** h and v3(y) == 0 and (x > 0) and (y > 0)')
        xx, yy = (x, y)
        for i in range(h):
            need(xx % 2 == 1 and yy % 2 == 0, 'residual_resets: xx % 2 == 1 and yy % 2 == 0')
            xx, yy = (step(xx), step(yy))
            need(206 * yy - 3 ** (J - i - 1) * (xx + 1) == 2 ** (h - i - 1), 'residual_resets: 206 * yy - 3 ** (J - i - 1) * (xx + 1) == 2 ** (h - i - 1)')
        need(xx % 2 == 0 and 206 * yy == xx + 2, 'residual_resets: xx % 2 == 0 and 206 * yy == xx + 2')
        rows.append(dict(h=h, J=J, x=str(x), y=str(y), C=str(C), final_J=0, final_C=1, final_pole=-208, input_multiplier=str(F(3 ** h, 2 ** h))))
    return rows

def full_exit_resets():
    """Certified local full exits at arbitrary J; displayed small exact tests.

    For general J, primitive order of 2 modulo 3**J supplies an exponent M
    with 206*2**M=1 mod 3**J. No acquisition from a paid source is claimed.
    """
    rows = []
    for J in range(1, 7):
        z = 3 ** J
        order = 2 * 3 ** (J - 1)
        target = pow(206, -1, z)
        M = next((i for i in range(order) if pow(2, i, z) == target)) + order
        unit = 2 ** M
        x = 2 ** J * ((206 * unit - 1) // z) - 1
        y = 2 ** (J + M)
        need(206 * y - 3 ** J * (x + 1) == 2 ** J, 'residual_resets: 206 * y - 3 ** J * (x + 1) == 2 ** J')
        xx, yy = (x, y)
        for i in range(J):
            need(xx % 2 and yy % 2 == 0, 'residual_resets: xx % 2 and yy % 2 == 0')
            xx, yy = (step(xx), step(yy))
        need(206 * yy == xx + 2, 'residual_resets: 206 * yy == xx + 2')
        need(xx % 2 == yy % 2 == 0, 'residual_resets: xx % 2 == yy % 2 == 0')
        xx, yy = (step(xx), step(yy))
        need(206 * yy == xx + 1, 'residual_resets: 206 * yy == xx + 1')
        _, _, depth = full_trace(y)
        need(depth[0] == 0, 'residual_resets: depth[0] == 0')
        rows.append(dict(J=J, M=M, source=str(x), companion=str(y), output_full_D=0, input_current_depth=J, endpoint_J=0, endpoint_C=1, extra_zero_root=-1, initial_output_smaller=y < x))
    return rows

def evolve(J, C, f):
    e = 1 - C % 2
    need(J >= 0 or e == 1, 'residual_resets: J >= 0 or e == 1')
    z = 3 ** J if J >= 0 else 0
    if f:
        numerator = 3 * C + 206 - 3 * (1 - e) * z
    else:
        numerator = C - (1 - e) * z
    need(numerator % 2 == 0, 'residual_resets: numerator % 2 == 0')
    return (J + f - e, numerator // 2, e)

def search():
    frontier = [(22, 9 * 3 ** 22 - 206, 0, 0)]
    counts = []
    hits = []
    for depth in range(1, 19):
        following = []
        for J, C, w, z in frontier:
            for f in (0, 1):
                jj, cc, e = evolve(J, C, f)
                need(cc and (jj <= 0 or cc % 3), 'residual_resets: cc and (jj <= 0 or cc % 3)')
                ww = w << 1 | e
                zz = z << 1 | f
                h = v2(cc)
                odd = cc // 2 ** h
                if jj > 0 and h >= jj and (abs(odd) <= 103):
                    hits.append(dict(length=depth, J=jj, C=str(cc), h=h, odd=odd, W=f'{ww:0{depth}b}', Z=f'{zz:0{depth}b}'))
                following.append((jj, cc, ww, zz))
        counts.append(dict(length=depth, states=len(following), hits=len(hits)))
        frontier = following
        if hits:
            break
    return (counts, hits)

def actual_mixed():
    results = []
    for q in (32, 64, 128, 256):
        n = make_source(WHOLE + '011' * q + '11111')
        xs, xo, xd = full_trace(n)
        m = A(xs[36])
        ys, yo, yd = full_trace(m)
        extend_cycles(xs, xo, xd, ys, yo, yd)
        t0, s0 = (len(WHOLE), len(WHOLE) - 36)
        limit = min(len(xs) - t0, len(ys) - s0) - 1
        i = 0
        runs = []
        while i < limit:
            if xs[t0 + i] % 2 != 1 or ys[s0 + i] % 2 != 0:
                i += 1
                continue
            start = i
            while i < limit and xs[t0 + i] % 2 == 1 and (ys[s0 + i] % 2 == 0):
                i += 1
            h = i - start
            j0 = 12 + yo[s0 + start] - yo[s0] - xo[t0 + start] + xo[t0]
            if j0 >= h:
                C = 206 * ys[s0 + start] - 3 ** j0 * (xs[t0 + start] + 1)
                need(C and C % 3 and (C % 2 ** h == 0), 'residual_resets: C and C % 3 and (C % 2 ** h == 0)')
                need(206 * ys[s0 + i] - 3 ** (j0 - h) * (xs[t0 + i] + 1) == C // 2 ** h, 'residual_resets: 206 * ys[s0 + i] - 3 ** (j0 - h) * (xs[t0 + i] + 1) == C // 2 ** h')
                runs.append(dict(t=t0 + start, h=h, J=j0, Jafter=j0 - h, C_bits=abs(C).bit_length(), C_v2=v2(C)))
        results.append(dict(q=q, count=len(runs), longest=max(runs, key=lambda r: r['h'])))
    return results
