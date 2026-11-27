"""Finite tests of the local ledger, original source carries, and fixed-source restrictions."""

from fractions import Fraction as F
import math
from .arithmetic import Map, Tape, require

def v2(z):
    require(z > 0, 'v2 positive argument')
    return (z & -z).bit_length() - 1

def ordinary_carry():
    rows = []
    for T in [Map('3x+1', 3, 1), Map('3x-1', 3, -1), Map('5x+1', 5, 1)]:
        cases = 0
        post_boundary_bits = 0
        for n in [1, 3, 7, 27, 97, 871, 6171, 2 ** 120, 8 ** 51 - 5]:
            x, r, z, A, C = (n, 0, 0, 1, 0)
            for t in range(650):
                require((1 << t) * z == A * r + C, 'least-residue endpoint')
                require((1 << t) * x == A * n + C, 'fixed original source')
                require(r == n % (1 << t), 'literal source residue')
                e = x % 2
                b = (e - z) % 2
                require(b == n >> t & 1, 'carry recovers original digit')
                if t >= n.bit_length():
                    require(b == 0 and r == n and (z == x), 'last source bit boundary')
                    post_boundary_bits += 1
                r += b << t
                z += A * b
                z = (T.Q * z + T.c) // 2 if e else z // 2
                C = T.Q ** e * C + T.c * e * (1 << t)
                A *= T.Q ** e
                x = T.step(x)
                cases += 1
        rows.append(dict(map=T.name, steps=cases, zero_bits_after_boundary=post_boundary_bits))
    return rows

def local_balance():
    rows = []
    pal = [(F(1), F(-1)), (F(1), F(0)), (F(1), F(1)), (F(1, 2), F(-1, 2)), (F(1, 2), F(1, 2)), (F(3, 2), F(1, 2)), (F(1, 3), F(-1, 3))]
    for T in [Map('3x+1', 3, 1), Map('3x-1', 3, -1), Map('5x+1', 5, 1)]:
        count = 0
        bad = 0
        examples = []
        for x in range(2, 351):
            e = x % 2
            xp = T.step(x)
            X, Xp = (x + T.sh, xp + T.sh)
            if X <= 0 or Xp <= 0:
                continue
            Gx = F(1) if e else 1 + T.sh / X
            targets = {}
            for ap, bp in pal:
                v = ap * xp + bp
                if v.denominator == 1 and v + T.sh > 0:
                    targets.setdefault(int(v), []).append((ap, bp))
            for a, b in pal:
                y = a * x + b
                if y.denominator != 1 or y + T.sh <= 0:
                    continue
                y = int(y)
                cur, q, Gy, dip = (y, 0, F(1), y)
                eta = (y + T.sh) / (a * X)
                for k in range(121):
                    if cur + T.sh <= 0:
                        break
                    if cur in targets:
                        for ap, bp in targets[cur]:
                            etap = (cur + T.sh) / (ap * Xp)
                            R = F(T.Q ** q, 2 ** k) * a / (ap * T.mu(e))
                            require(R == Gx * etap / (Gy * eta), 'local balance identity')
                            count += 1
                            if R != 1:
                                bad += 1
                                if R < 1 and dip < y / 4 and (x > 100) and (len(examples) < 3):
                                    examples.append(dict(x=x, y=y, k=k, dip=dip, R=str(R), output_deposit_product=str(Gy)))
                    if cur % 2:
                        q += 1
                    else:
                        Gy *= 1 + T.sh / (cur + T.sh)
                    cur = T.step(cur)
                    dip = min(dip, cur)
        rows.append(dict(map=T.name, exact_edges=count, bad_edges=bad, dip_examples=examples))
    return rows

def finite_orbit(n, cap=30000):
    out = [n]
    for _ in range(cap):
        if out[-1] == 1:
            return out
        z = out[-1]
        out.append((3 * z + 1) // 2 if z % 2 else z // 2)
    raise RuntimeError('finite orbit cap reached')

def exact_envelope(xs):
    D = [0] * len(xs)
    D[-1] = 3
    for t in range(len(xs) - 2, -1, -1):
        D[t] = max(3 * v2(xs[t] + 1), D[t + 1] - 2)
    return D

def crash_windows():
    rows = []
    for n in [27] + [2 ** k for k in (20, 100, 300)] + [8 ** N - 5 for N in (3, 5, 7, 11, 21, 51)]:
        xs = finite_orbit(n)
        Ds = exact_envelope(xs)
        anchors = [t for t in range(len(xs) - 1) if Ds[t] == 3 * v2(xs[t] + 1) and Ds[t] <= 6 and (xs[t] >= 100)]
        crash = []
        for t in anchors:
            w = 21 * (xs[t] + 2).bit_length()
            value = min(xs[t:min(len(xs), t + w + 1)])
            if value * value < xs[t]:
                crash.append(t)
        rows.append(dict(source_bits=n.bit_length(), source_kind='seed_27' if n == 27 else 'power_of_two' if n & n - 1 == 0 else 'L4540', steps=len(xs) - 1, shallow_pd=len(anchors), crash_windows=len(crash), initial_envelope=Ds[0], first_crash=crash[:5], crashes_after_last_source_bit=sum((t >= n.bit_length() for t in crash))))
    return rows

def clock_comparison():
    pairs = [(2, 1), (3, 2), (8, 5), (19, 12), (65, 41), (84, 53), (485, 306), (1054, 665), (24727, 15601)]
    rows = []
    t = 0
    extra = 0
    for p, q in pairs:
        a, b = (3 ** q, 2 ** p)
        require(a != b, 'nontrivial unit jump')
        require(q * abs(a - b) <= min(a, b), 'small logarithmic jump')
        k = p + 1
        t += k
        extra += k - 1
        require(t + 1 + extra <= 2 * (t + 1), 'linear cumulative clock')
        rows.append(dict(p=p, q=q, k=k, input_time=t, output_clock_after_edge=t + 1 + extra))
    return rows

def formal_tape_cuts():
    tape = Tape()
    tape.block((1, 1, 0) * 512)
    cuts = []
    for i in range(16, 30):
        while tape.t < i ** 3:
            tape.filler()
        s = tape.t
        tape.append(1 - tape.endpoint % 2)
        tape.block([int(e) for e in bin(i - 14)[3:]] + [0])
        cuts.append((i, s, tape.t, tape.residue.bit_length()))
    for _ in range(3000):
        tape.filler()
    values = []
    Z = 3
    for t, e in enumerate(tape.word):
        values.append(Z)
        if e:
            Z = 3 * Z + (1 << t)
    rows = []
    for i, s, t, bits in cuts:
        logceil = (values[t] + (2 << t) - 1).bit_length() - t
        w = 21 * logceil
        jmin = t
        for j in range(t + 1, t + w + 1):
            if values[j] << jmin < values[jmin] << j:
                jmin = j
        require(values[jmin] ** 2 << t >= values[t] << 2 * jmin, 'formal sample stays above square-root floor')
        ratio = F(values[jmin], values[t]) * F(2) ** (t - jmin)
        rows.append(dict(stage=i, forced_bit=s, cut=t, residue_bits=bits, log2_formal_value=math.log2(values[t]) - t, min_window_ratio=float(ratio), crashes_below_sqrt=False))
        require(bits > s, 'unbounded original bit forced')
    return rows

def restricted_supplier():
    rows = []
    n0 = 17948509257119
    sigma_expected = F(17 * 3 ** 22, 2 ** 38)
    T = Map('3x+1', 3, 1)
    for lift in (0, 1, 2, 5, 11, 37):
        n = n0 + (1 << 45) * lift
        mm = F(17 * 3 ** 19 * (27 * n + 59), 2 ** 38) - 2
        require(mm.denominator == 1 and mm > 0, 'paid original source')
        m = int(mm)
        require(m + 1 >> v2(m + 1) < n + 1 >> v2(n + 1), 'original odd-part price')
        x, y, ox, oy, t, s = (n, m, 0, 0, 0, 0)
        while t < 36:
            ox += x % 2
            x = T.step(x)
            t += 1
        while s < 3:
            oy += y % 2
            y = T.step(y)
            s += 1
        returns = 0
        samples = []
        failure = None
        for _ in range(200):
            d = v2(x + 1)
            if d not in (2, 3):
                break
            a = F(17, 32)
            b = F(-75 if d == 2 else -55, 32)
            if y != a * x + b:
                break
            sig = a * F(2) ** (s - t) * F(3) ** (ox - oy)
            require(sig == sigma_expected, 'restricted completion coset')
            Hx = F((x + 1) * 2 ** t, 3 ** ox)
            Hy = F((y + 1) * 2 ** s, 3 ** oy)
            eta = F(y + 1, a * (x + 1))
            require(Hy / Hx == sig * eta, 'completion boundary identity')
            if len(samples) < 3:
                samples.append(dict(t=t, s=s, d=d, sigma=str(sig), Hy_over_Hx=str(Hy / Hx)))
            xp, yp, oxp, oyp = (x, y, ox, oy)
            for _ in range(d + 1):
                oxp += xp % 2
                oyp += yp % 2
                xp = T.step(xp)
                yp = T.step(yp)
            dn = v2(xp + 1)
            if dn not in (2, 3):
                t += d + 1
                s += d + 1
                x, y, ox, oy = (xp, yp, oxp, oyp)
                break
            bp = F(-75 if dn == 2 else -55, 32)
            if yp != a * xp + bp:
                failure = dict(t=t, x=x, y=y, d=d, next_depth=dn, proposed_endpoint=str(a * xp + bp), actual_endpoint=yp)
                require((a * xp + bp).denominator != 1, 'integral endpoint would force the advertised output word')
                break
            t += d + 1
            s += d + 1
            x, y, ox, oy = (xp, yp, oxp, oyp)
            returns += 1
        rows.append(dict(lift=lift, n=n, m=m, returns_checked=returns, first_outside_t=t, outside_depth=v2(x + 1), samples=samples))
        rows[-1]['first_unpaid_lookahead'] = failure
    return rows
