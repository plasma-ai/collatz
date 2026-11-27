"""Exact completion clocks, ordinary families, and signed, quinary, and formal controls."""

from fractions import Fraction as F
from .arithmetic import Map, Tape, require
from .local_tests import finite_orbit, v2

class Profile:

    def __init__(self, T, n):
        self.T = T
        self.x = [n]
        self.p = [F(1)]
        self.h = [n + T.sh]

    def extend(self):
        e = self.x[-1] % 2
        p = self.p[-1] * self.T.mu(e)
        x = self.T.step(self.x[-1])
        h = (x + self.T.sh) / p
        require(h == self.h[-1] + (self.T.sh / self.p[-1] if not e else 0), 'h == self.h[-1] + (self.T.sh / self.p[-1] if not e else 0)')
        self.x.append(x)
        self.p.append(p)
        self.h.append(h)

    def at(self, t):
        while len(self.x) <= t:
            self.extend()

def order(n):
    d = v2(n + 1)
    return (n + 1 >> d, d)

def queue(T, n, m, alpha, t0, tmax, s0=0, s_cap=50000):
    x, y = (Profile(T, n), Profile(T, m))
    sign = 1 if T.sh > 0 else -1
    rows = []
    s = s0
    y.at(s)
    for t in range(t0, tmax + 1):
        x.at(t)
        theta = alpha * x.h[t]
        require(sign * (theta - y.h[s]) >= 0, 'sign * (theta - y.h[s]) >= 0')
        while True:
            if s >= s_cap:
                raise RuntimeError('finite output cap reached, not a proved stall')
            y.at(s + 1)
            if sign * (y.h[s + 1] - theta) > 0:
                break
            s += 1
        a = alpha * y.p[s] / x.p[t]
        beta = y.x[s] + T.sh - a * (x.x[t] + T.sh)
        require(beta == y.p[s] * (y.h[s] - theta), 'beta == y.p[s] * (y.h[s] - theta)')
        require(y.x[s] % 2 == 0, 'y.x[s] % 2 == 0')
        require(0 <= -sign * beta < abs(T.sh), '0 <= -sign * beta < abs(T.sh)')
        rows.append(dict(t=t, s=s, a=a, beta=beta, x=x.x[t], y=y.x[s]))
    return (rows, x, y)

def summarize(rows):
    return dict(input_start=rows[0]['t'], input_end=rows[-1]['t'], output_start=rows[0]['s'], output_end=rows[-1]['s'], min_slope=str(min((z['a'] for z in rows))), max_slope=str(max((z['a'] for z in rows))), distinct_slopes=len(set((z['a'] for z in rows))), largest_output_advance=max([0] + [b['s'] - a['s'] for a, b in zip(rows, rows[1:])]))

def b_sources():
    T = Map('3x+1', 3, 1)
    alpha = F(17 * 3 ** 22, 2 ** 38)
    result = []
    for j in (0, 1, 2, 5, 11, 37):
        n = 17948509257119 + (1 << 45) * j
        m = F(17 * 3 ** 19 * (27 * n + 59), 2 ** 38) - 2
        require(m.denominator == 1, 'm.denominator == 1')
        m = int(m)
        require(order(m) < order(n), 'order(m) < order(n)')
        xs = finite_orbit(n)
        stop = next((t for t in range(36, len(xs)) if order(xs[t]) < order(n)))
        require(all((order(z) >= order(n) for z in xs[:stop])), 'all((order(z) >= order(n) for z in xs[:stop]))')
        rows, xp, yp = queue(T, n, m, alpha, 36, stop - 1, 3)
        canonical = []
        for t in range(36, stop):
            s = t - 33
            xp.at(t)
            yp.at(s)
            a = alpha * yp.p[s] / xp.p[t]
            beta = yp.x[s] + 1 - a * (xp.x[t] + 1)
            canonical.append((t, a, beta))
        positive = next((t for t, a, beta in canonical if beta > 0), None)
        result.append(dict(lift=j, n=n, m=m, source_bit_boundary=n.bit_length(), first_smaller_input=stop, queue=summarize(rows), first_positive_synchronous_gap=positive, first_states=[dict(t=z['t'], s=z['s'], a=str(z['a']), beta=str(z['beta'])) for z in rows[:9]], last_state=dict(t=rows[-1]['t'], s=rows[-1]['s'], a=str(rows[-1]['a']), beta=str(rows[-1]['beta']))))
    return result

def half_family():
    T = Map('3x+1', 3, 1)
    result = []
    for N in (5, 7, 11, 21, 51, 101):
        n = 8 ** N - 5
        m = (n - 1) // 2
        require(order(m) < order(n), 'order(m) < order(n)')
        xs = finite_orbit(n)
        stop = next((t for t in range(1, len(xs)) if order(xs[t]) < order(n)), len(xs) - 1)
        rows, xp, yp = queue(T, n, m, F(1, 2), 0, stop - 1)
        require(len(rows) > 3 * N, 'len(rows) > 3 * N')
        for r in range(4, N + 1):
            z = rows[3 * r]
            require(z['s'] == 2, "z['s'] == 2")
            require(z['a'] == F(3, 8) * F(8, 9) ** r, "z['a'] == F(3, 8) * F(8, 9) ** r")
            require(z['beta'] == -1 + F(3, 2) * F(8, 9) ** r, "z['beta'] == -1 + F(3, 2) * F(8, 9) ** r")
            require(z['x'] == 9 ** r * 8 ** (N - r) - 5, "z['x'] == 9 ** r * 8 ** (N - r) - 5")
        at_boundary = rows[3 * N]
        require(n.bit_length() == 3 * N, 'n.bit_length() == 3 * N')
        D = [0] * len(xs)
        D[-1] = 3
        for t in range(len(xs) - 2, -1, -1):
            D[t] = max(3 * v2(xs[t] + 1), D[t + 1] - 2)
        shallow = [z for z in rows[3 * N:] if D[z['t']] <= 6]
        result.append(dict(N=N, source_bit_boundary=3 * N, first_smaller_input=stop, input_reaches_one=len(xs) - 1, queue=summarize(rows), boundary=dict(s=at_boundary['s'], a=str(at_boundary['a']), beta=str(at_boundary['beta']), full_envelope=D[3 * N]), shallow_post_boundary=len(shallow), min_slope_shallow_post_boundary=str(min((z['a'] for z in shallow), default=F(0)))))
    return result

def controls():
    tests = [(Map('5x+1', 5, 1), 13, 1, F(1)), (Map('3x-1', 3, -1), 7, 5, F(1, 2)), (Map('3x-1', 3, -1), 17, 5, F(1, 8))]
    out = []
    for T, n, m, alpha in tests:
        rows, xp, yp = queue(T, n, m, alpha, 0, 160)
        out.append(dict(map=T.name, source=n, output=m, shift=str(T.sh), queue=summarize(rows), first=[dict(t=z['t'], s=z['s'], a=str(z['a']), beta=str(z['beta'])) for z in rows[:5]]))
    return out

def compact_denominators():
    T = Map('3x+1', 3, 1)
    rows = []
    for B in (10, 30, 100, 300):
        n = 1 << B
        zs, xp, yp = queue(T, n, 1, F(1), B + 1, B + 1)
        z = zs[0]
        require(z['x'] == 2 and 1 <= z['a'] < F(4, 3), "z['x'] == 2 and 1 <= z['a'] < F(4, 3)")
        require(n.bit_length() == B + 1, 'n.bit_length() == B + 1')
        rows.append(dict(B=B, source_bit_boundary=B + 1, s=z['s'], slope=str(z['a']), beta=str(z['beta']), slope_denominator_bits=z['a'].denominator.bit_length()))
    return rows

def source_complement():
    out = []
    for q in (3, 5):
        pos, neg = (Map('plus', q, 1), Map('minus', q, -1))
        tests = 0
        for n in (1, 3, 5, 27, 97, 871, 8 ** 21 - 5, (1 << 100) + 123):
            B = n.bit_length()
            x, w = (n, (1 << B) - n)
            O = 0
            for t in range(B):
                require(x + w == (1 << B - t) * q ** O, 'x + w == (1 << B - t) * q ** O')
                require(x % 2 == w % 2, 'x % 2 == w % 2')
                O += x % 2
                x, w = (pos.step(x), neg.step(w))
                require(x > 0 and w > 0, 'x > 0 and w > 0')
                tests += 1
            require(x + w == q ** O and x % 2 != w % 2, 'x + w == q ** O and x % 2 != w % 2')
        out.append(dict(q=q, matched_steps=tests, cases=8, first_mismatch='exactly B'))
    return out

def formal_tape_test():
    tape = Tape()
    tape.block([1, 1, 0] * 512)
    cuts = []
    for i in range(16, 19):
        while tape.t < i ** 3:
            tape.filler()
        tape.append(1 - tape.endpoint % 2)
        tape.block([int(e) for e in bin(i - 14)[3:]] + [0])
        cuts.append((tape.t, tape.residue))
    q3 = Map('plus', 3, 1)
    qm = Map('minus', 3, -1)
    lift_checks = []
    for cut, n in cuts:
        B = n.bit_length()
        x, w = (n, (1 << B) - n)
        O = 0
        for t in range(B):
            require(x % 2 == w % 2 == tape.word[t], 'x % 2 == w % 2 == tape.word[t]')
            require(x + w == (1 << B - t) * 3 ** O, 'x + w == (1 << B - t) * 3 ** O')
            O += x % 2
            x, w = (q3.step(x), qm.step(w))
        require(x + w == 3 ** O and x % 2 != w % 2, 'x + w == 3 ** O and x % 2 != w % 2')
        lift_checks.append(dict(cut=cut, source_bits=B, mismatch_at=B, source_is_three=n == 3))
    L = tape.t

    def bit(t):
        return tape.word[t] if t < L else (1, 1, 0)[(t - L) % 3]

    def profile(n, upto):
        xs, ps, hs = ([F(n)], [F(1)], [F(n + 1)])
        for t in range(upto):
            e = bit(t)
            x = (3 * xs[-1] + 1) / 2 if e else xs[-1] / 2
            p = ps[-1] * F(3 if e else 1, 2)
            h = (x + 1) / p
            require(h == hs[-1] + (1 / ps[-1] if not e else 0), 'h == hs[-1] + (1 / ps[-1] if not e else 0)')
            xs.append(x)
            ps.append(p)
            hs.append(h)
        return (xs, ps, hs)
    x, px, hx = profile(27, L + 200)
    y, py, hy = profile(13, L + 2000)
    Kx = (x[L] + 5) / px[L]
    Ky = (y[L] + 5) / py[L]
    alpha = Ky / Kx
    s = 0
    selected = []
    for t in range(L + 101):
        theta = alpha * hx[t]
        require(hy[s] <= theta < Ky, 'hy[s] <= theta < Ky')
        while s + 1 < len(hy) and hy[s + 1] <= theta:
            s += 1
        require(s + 1 < len(hy) and bit(s) == 0, 's + 1 < len(hy) and bit(s) == 0')
        a = alpha * py[s] / px[t]
        beta = y[s] + 1 - a * (x[t] + 1)
        require(-1 < beta <= 0, '-1 < beta <= 0')
        if t in [c for c, n in cuts] or t == L + 100:
            selected.append(dict(t=t, s=s, slope_bits=(a.numerator.bit_length(), a.denominator.bit_length()), input_integer=x[t].denominator == 1, output_integer=y[s].denominator == 1))
    return dict(prefix_length=L, finite_lift_complements=lift_checks, exact_formal_queue_checks=L + 101, selected=selected, warning='Three forced-bit L4541 prefixes; the continued 110 tail is formal, not an ordinary orbit or the full infinite L4541 tape.')
