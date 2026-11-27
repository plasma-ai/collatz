"""Same-original matched-zero transport; finite tests and exact cycle tails.

All originals are fixed within a row. A family of rows is not one orbit.
This script never supplies a hypothetical divergent minimum.
"""
from .core import require
from fractions import Fraction as F
import json
from math import log2, ceil
from .tiles import I, lift, J_z, depth_z, iterate_z, Dtile, Wtile
from .guarded_transport import M, U
from .ordinary_anchors import anchor
from .anchor_depth import shadow, branch
from .bank import fast_D

def lg(x):
    return round(log2(x.numerator) - log2(x.denominator), 6) if x > 0 else None

def trace(z, cap=30000):
    ans = []
    t = 0
    j = 0
    while True:
        d = depth_z(z)
        ans.append((t, z, d))
        if z == 2:
            return ans
        require(j < cap, 'j < cap')
        z = ((z >> d) * 3 ** d + 1) // 2
        t += d + 1
        j += 1

def extend(xs, L):
    while len(xs) < L:
        t, z, d = xs[-1]
        require(z == 2 and d == 1, 'z == 2 and d == 1')
        xs.append((t + 2, 2, 1))

def full_depths(xs):
    ans = [None] * len(xs)
    best = 3 - 2 * xs[-1][0]
    for j in range(len(xs) - 1, -1, -1):
        t, z, d = xs[j]
        best = max(best, 3 * d - 2 * t)
        ans[j] = best + 2 * t
    return ans

def evaluate(name, N, A, B, focus=(), boundaries=()):
    Z = A * N + B
    require(Z.denominator == 1 and Z > 1 and (J_z(int(Z)) < J_z(N)), 'Z.denominator == 1 and Z > 1 and (J_z(int(Z)) < J_z(N))')
    Z = int(Z)
    xx, yy = (trace(N), trace(Z))
    cycle_returns = (len(xx) - 1, len(yy) - 1)
    L = max(len(xx), len(yy)) + 2
    extend(xx, L)
    extend(yy, L)
    es = [y[0] - x[0] for x, y in zip(xx, yy)]
    deltas = [es[j + 1] - es[j] for j in range(L - 1)]
    Ei = [0] * L
    sup = -2 * es[-1]
    for j in range(L - 2, -1, -1):
        sup = max(sup, 3 * deltas[j] - 2 * es[j])
        Ei[j] = sup + 2 * es[j]
    dx, dy = (full_depths(xx), full_depths(yy))
    require(all((v >= 0 for v in Ei)), 'all((v >= 0 for v in Ei))')
    require(all((dy[j] <= dx[j] + Ei[j] for j in range(L))), 'all((dy[j] <= dx[j] + Ei[j] for j in range(L)))')
    low = es[-1]
    for j in range(L - 1, -1, -1):
        low = min(low, es[j])
        require(2 * (es[j] - low) <= Ei[j], '2 * (es[j] - low) <= Ei[j]')
    rows = []
    maxcarry = F(-10 ** 9)
    amax = F(0)
    amin = None
    a, b = (A, B)
    px = py = F(1)
    cx = F(N)
    cy = F(Z)
    forward_floor = None
    for j, (x, y) in enumerate(zip(xx, yy)):
        t, X, d = x
        s, Y, dp = y
        e = es[j]
        require(a == A * F(3, 2) ** e and a * X + b == Y, 'a == A * F(3, 2) ** e and a * X + b == Y')
        require(px == F(3 ** (t - j), 2 ** t) and py == F(3 ** (s - j), 2 ** s), 'px == F(3 ** (t - j), 2 ** t) and py == F(3 ** (s - j), 2 ** s)')
        require(F(Y, py) == cy and F(X, px) == cx, 'F(Y, py) == cy and F(X, px) == cx')
        require(py / px == F(3, 2) ** e, 'py / px == F(3, 2) ** e')
        rho = b / (a * X)
        require(cy == A * cx * (1 + rho), 'cy == A * cx * (1 + rho)')
        maxcarry = max(maxcarry, rho)
        amax = max(amax, a)
        amin = a if amin is None else min(amin, a)
        if forward_floor is None and J_z(X) < J_z(N):
            forward_floor = (j, t)
        if t in focus or j in (0, cycle_returns[0], cycle_returns[1]) or t in boundaries:
            require((cy - Z) ** 2 <= F(3, 2) ** Ei[0] * (cx - N) ** 2, '(cy - Z) ** 2 <= F(3, 2) ** Ei[0] * (cx - N) ** 2')
            rows.append(dict(j=j, t=t, s=s, e=e, delta=deltas[j] if j < L - 1 else 0, input_d=d, source_d=dp, input_D=dx[j], source_D=dy[j], E=Ei[j], log2_completion=lg(cy / Z), log2_carry_factor=lg(1 + rho)))
        if j < L - 1:
            an = a * F(3, 2) ** deltas[j]
            bn = F(3 ** dp, 2 ** (dp + 1)) * b + (1 - an) / 2
            px *= F(3 ** d, 2 ** (d + 1))
            py *= F(3 ** dp, 2 ** (dp + 1))
            cx += F(1, 2 * px)
            cy += F(1, 2 * py)
            a, b = (an, bn)
    require(all((t in {x[0] for x in xx} for t in focus)), 'all((t in {x[0] for x in xx} for t in focus))')
    r = dict(name=name, input_bits=N.bit_length(), input_native_mod3=(N - 1) % 3, input_D=dx[0], source_D=dy[0], original_d=[xx[0][2], yy[0][2]], zero_returns_to_one=list(cycle_returns), first_forward_J9_drop=forward_floor, e_range=[min(es), max(es)], delta_range=[min(deltas), max(deltas)], E_at_origin=Ei[0], largest_E_on_input_D6=max((Ei[j] for j in range(L) if dx[j] <= 6), default=None), source_min_clock_on_input_D6=min((yy[j][0] for j in range(L) if dx[j] <= 6), default=None), log2_slope_range=[lg(amin), lg(amax)], max_log2_carry_factor=lg(maxcarry + 1), rows=rows)
    print(json.dumps(r), flush=True)
    return r

def families():
    cases = [('W6_W20_W7', [Wtile(r) for r in (6, 20, 7)]), ('mixed_W_deep', [Wtile(6), Dtile(7), Wtile(20), Dtile(16), Wtile(7), Dtile(32)])]
    for name, pairs in cases:
        head = I * 3 + ''.join((p[0] for p in pairs)) + I * 6
        N = lift(head + '0' * (2 * len(head)))
        evaluate(name, N, F(119, 128), F(-9, 32))
    for d in (7, 16, 32, 64):
        u, v = Dtile(d)
        head = I * (2 * d) + u + I * (2 * d)
        N = lift(head + '0' * (2 * len(head)))
        evaluate('119_deep_' + str(d), N, F(119, 128), F(-9, 32))
        head = I * 3 + '1' * d + '0' * 8 + I * 30
        N = lift(head + '0' * (2 * len(head)))
        evaluate('73_deep_' + str(d), N, F(657, 512), F(145, 128))
    for d in (7, 12, 32, 64):
        q = d - 2
        am, v = anchor(q)
        r = 2 * d
        ell = (len(v) + 2) // 3 + 3
        pre = U + '1110' + I * r
        head = pre + '1' * d + '0' + I * ell
        N = lift(head + '0' * (2 * len(head)))
        evaluate('G_anchor_' + str(d), N, *M, focus=(len(pre), len(pre) + d + 1))
    first, clearing = anchor(5)
    require(first == 1, 'first == 1')
    entrance = U + '1110' + I * 14 + '1' * 7 + '0' + I * 5
    require(len(entrance) == 88, 'len(entrance) == 88')
    for j in (10, 16, 24, 40, 64):
        V = 6 * j
        h = V
        L = 2 * j - 1
        pole = -F(4 * (3 ** (j + 11) + 17), 17)
        w, last = shadow(pole, h + 3)
        flip = '0' if branch(last) == '1' else '1'
        head = entrance + I * L + w + flip
        N = lift(head + '0' * (4 * len(head)))
        evaluate('fixed_anchor_' + str(j), N, *M, focus=(88, 88 + 3 * L))

def stronger_floor():
    for r0 in (4, 6, 8, 9, 10, 12, 16, 20, 24, 28):
        entry = I * r0 + '0' + I * 2 + '1110'
        A = F(51, 512) * F(9, 8) ** r0
        B = 4 * A - F(257, 512)
        head = entry + I * 30
        N = lift(head + '0' * (2 * len(head)))
        Z = A * N + B
        require(Z.denominator == 1 and depth_z(int(Z)) >= 4, 'Z.denominator == 1 and depth_z(int(Z)) >= 4')
        xx = trace(N)
        drop = next(((j, t) for j, (t, x, d) in enumerate(xx) if J_z(x) < J_z(N)), None)
        print(json.dumps(dict(name='G_floor_entry_' + str(r0), entry_clock=len(entry), source_paid=J_z(int(Z)) < J_z(N), source_original_depth=depth_z(int(Z)), source_scale=str(A), first_forward_J9_drop=drop)), flush=True)
    r0 = 12
    A = F(51, 512) * F(9, 8) ** r0
    B = 4 * A - F(257, 512)
    U0 = I * r0 + '0' + I * 2
    for d in (7, 16, 32, 64):
        q = d - 2
        am, v = anchor(q)
        r = 6 * d
        ell = (len(v) + 2) // 3 + 3
        pre = U0 + '1110' + I * r
        head = pre + '1' * d + '0' + I * ell
        N = lift(head + '0' * (2 * len(head)))
        row = evaluate('G_floor_deep_' + str(d), N, A, B, focus=(len(pre), len(pre) + d + 1))
        require(row['first_forward_J9_drop'][1] > len(head), "row['first_forward_J9_drop'][1] > len(head)")
    first, clearing = anchor(5)
    entrance = U0 + '1110' + I * 14 + '1' * 7 + '0' + I * 5
    require(len(entrance) == 112, 'len(entrance) == 112')
    for j in (10, 16, 24, 40, 64):
        V = 6 * j
        h = V
        L = 2 * j - 1
        pole = -F(4 * (3 ** (j + 11) + 17), 17)
        w, last = shadow(pole, h + 3)
        flip = '0' if branch(last) == '1' else '1'
        head = entrance + I * L + w + flip
        N = lift(head + '0' * (4 * len(head)))
        Z = A * N + B
        require(Z.denominator == 1, 'Z.denominator == 1')
        X = iterate_z(N, entrance)
        source_entry = '1111' + I * 14 + '00101' + clearing
        Y = iterate_z(int(Z), source_entry)
        require(len(source_entry) == 66 and Y == 2 + F(34, 3 ** 12) * (X + 4), 'len(source_entry) == 66 and Y == 2 + F(34, 3 ** 12) * (X + 4)')
        row = evaluate('fixed_anchor_floor_' + str(j), N, A, B, focus=(112, 112 + 3 * L))
        row['floor_through_prescribed_head'] = row['first_forward_J9_drop'][1] > len(head)
        print(json.dumps(dict(name='unbuffered_floor_verdict_' + str(j), head_length=len(head), first_drop=row['first_forward_J9_drop'], holds=row['floor_through_prescribed_head'])), flush=True)

def word_depths(w):
    ds = [0] * (len(w) + 1)
    for t in range(len(w) - 1, -1, -1):
        ds[t] = ds[t + 1] + 1 if w[t] == '1' else 0
    return ds

def floor_certificate(w):
    ds = word_depths(w + '0')
    o = 0
    for t in range(len(w) + 1):
        e = 9 * t + 8 * (ds[t] - 2)
        if e > 0 and 3 ** (9 * o) < 2 ** e:
            return (t, e, 9 * o)
        if t < len(w):
            o += int(w[t])
    return None

def buffered_floor():
    r0 = 12
    A = F(51, 512) * F(9, 8) ** r0
    B = 4 * A - F(257, 512)
    head0 = I * r0 + '0' + I * 2 + '1110'
    first, clearing = anchor(5)
    require(first == 1 and floor_certificate(head0 + I) is None, 'first == 1 and floor_certificate(head0 + I) is None')
    for j in (10, 16, 24, 40, 64):
        V = 6 * j
        L = 2 * j - 1
        pole = -F(4 * (3 ** (j + 11) + 17), 17)
        w, last = shadow(pole, V + 3)
        flip = '0' if branch(last) == '1' else '1'
        R = 14

        def make(R):
            return head0 + I * R + '1' * 7 + '0' + I * (5 + L) + w + flip
        base = make(R)
        ds = word_depths(base + '0')
        o = 0
        deficit = 0
        for t, d in enumerate(ds[:len(base) + 1]):
            deficit = max(deficit, 9 * t + 8 * (d - 2) - 9 * o * log2(3))
            if t < len(base):
                o += int(base[t])
        R += max(0, ceil(deficit / (18 * log2(3) - 27)))
        while floor_certificate(make(R)) is not None:
            R += 1
        head = make(R)
        N = lift(head + '0' * (4 * len(head)))
        Z = A * N + B
        require(Z.denominator == 1 and Z > 1 and (J_z(int(Z)) * 2 ** 16 < J_z(N)), 'Z.denominator == 1 and Z > 1 and (J_z(int(Z)) * 2 ** 16 < J_z(N))')
        Z = int(Z)
        entrance = head0 + I * R + '1' * 7 + '0' + I * 5
        ventrance = '1111' + I * R + '00101' + clearing
        X = iterate_z(N, entrance)
        Y = iterate_z(Z, ventrance)
        require(Y == 2 + F(34, 3 ** 12) * (X + 4), 'Y == 2 + F(34, 3 ** 12) * (X + 4)')
        k = F(X + 4, 3 ** 12 * 2 ** (V - 1))
        require(k.denominator == 1 and k > 0 and k.numerator % 2, 'k.denominator == 1 and k > 0 and k.numerator % 2')
        spike = iterate_z(Y, '10' * (V // 2) + '0')
        require(depth_z(spike) == V, 'depth_z(spike) == V')
        dx0, dx, dy = (fast_D(N), fast_D(X), fast_D(Y))
        require(dx0 == dx == 6 and dy >= 6 * j - 2, 'dx0 == dx == 6 and dy >= 6 * j - 2')
        xi = entrance.count('0')
        yi = ventrance.count('0')
        require(xi - yi == 9, 'xi - yi == 9')
        Ymatch = iterate_z(Y, '10' * 9)
        t, s = (len(entrance), len(ventrance) + 18)
        require(s - t == -28, 's - t == -28')
        require(fast_D(Ymatch) >= 6 * j + 34, 'fast_D(Ymatch) >= 6 * j + 34')
        val = N
        for bit in head:
            require(J_z(val) >= J_z(N), 'J_z(val) >= J_z(N)')
            val = iterate_z(val, bit)
        require(J_z(val) >= J_z(N), 'J_z(val) >= J_z(N)')
        print(json.dumps(dict(name='buffered_fixed_anchor_' + str(j), padding_I=R, input_bits=N.bit_length(), original_depths=[depth_z(N), depth_z(Z)], input_D=[dx0, dx], source_anchor_D=dy, original_input_landing=t, original_source_anchor_landing=len(ventrance), matched_source_landing=s, matched_clock_defect=s - t, matched_source_D=fast_D(Ymatch), E_lower_bound=6 * j + 28, forward_J9_floor_through=len(head), floor_certificate='3^(9O)>=2^(9t+8d-16)', complete_global_minimum=False)), flush=True)

def main():
    families()
    stronger_floor()
    buffered_floor()
    print('Exact paired-even and buffered-floor fixtures pass; no infinite supplier asserted.', flush=True)
