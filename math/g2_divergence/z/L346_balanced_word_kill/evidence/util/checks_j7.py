#!/usr/bin/env python3
"""pod_P12 round 2 -- machine leg for Proposition J7 (rotation words,
complexity 2n: codings of irrational rotations by an interval [1-c, 1)
with c not in Z + alpha*Z).

J7A: threshold algebra: g(s) = beta + s(1+2*beta) in the u1 = beta
     regime; root s_3* of g = 1; regime validity (s_3* < 0.32943).
J7B: GS' structure: S_m = two singleton visit streams (A near 1-c,
     B near 1), each with two-value return gaps {q_{m+1}, q_{m+1}+q_m};
     no pair structure (generic c).
J7C: three-step chain events + EXACT certified seed floors via affine
     inversion (no supply lemma in the functional): for each event
     (n, M): any x realizing the first n + q_m + M letters satisfies
     x >= (2^n * ceil((2^agr - A_u)/q_u) - A_n)/3^{o_n} exactly.
     Report floor bit-lengths across scales: growth = kill.

Everything exact integers except the final reporting.
"""
import math
from fractions import Fraction

L3 = math.log2(3.0)
GAMMA = 1.0 / L3
NU = 1.0 - GAMMA


def convergents(a):
    out = []
    pm1, qm1 = 1, 0
    p, q = 0, 1
    for ai in a:
        p, pm1 = ai * p + pm1, p
        q, qm1 = ai * q + qm1, q
        out.append((p, q))
    return out


def j7a():
    print("=" * 72)
    print("J7A: three-step threshold algebra")
    print("=" * 72)

    def beta(s):
        return (1.0 + s) * NU

    def f(s):
        return s * (1.0 + beta(s))

    def u1(s):
        return max(beta(s), f(s))

    def g(s):
        return u1(s) + max(beta(s), s * (1.0 + beta(s) + u1(s)))
    # root of g = 1
    lo, hi = 0.0, 0.6
    for _ in range(200):
        mid = (lo + hi) / 2
        if g(mid) < 1.0:
            lo = mid
        else:
            hi = mid
    print(f"root s_3* of g(s)=1: {lo:.5f} (doc claims 0.27325)")
    # quadratic form root (u1 = beta regime): 2 nu s^2 + (1+3nu)s + nu-1 = 0
    aa, bb, cc = 2 * NU, 1 + 3 * NU, NU - 1
    r = (-bb + math.sqrt(bb * bb - 4 * aa * cc)) / (2 * aa)
    print(f"quadratic-form root: {r:.5f}   match: {abs(r-lo) < 1e-4}")
    # regime validity: below s_x where f = beta
    sx = (-1 + math.sqrt(1 + 4 * NU * NU)) / (2 * NU)
    print(f"u1=beta regime bound s_x = {sx:.5f} > s_3*: {r < sx}")
    print(f"ones-density threshold c* = (1+s_3*)/L3 = {(1+r)/L3:.5f}")
    print()
    return r


class RotWord:
    """w_t = 1 iff {t*alpha + rho} >= 1 - c, exact vs deep convergent."""

    def __init__(self, conv, rho, c, n_letters):
        # deep convergent
        pN, qN = next((p, q) for p, q in conv if q > 10**28)
        self.pN, self.qN = pN, qN
        b = rho.denominator
        gden = c.denominator
        e = c.numerator
        M = qN * b
        step = (pN * b) % M
        cur = (rho.numerator % b) * qN
        # threshold: frac >= 1 - e/g  <=>  cur * g >= M * (g - e)
        thrK = M * (gden - e)
        bits = bytearray(n_letters)
        pos = []  # keep cur values for classification at mismatches
        for t in range(n_letters):
            bits[t] = 1 if cur * gden >= thrK else 0
            pos.append(cur)
            cur += step
            if cur >= M:
                cur -= M
        self.bits, self.pos, self.M, self.gden, self.e = \
            bits, pos, M, gden, e

    def classify(self, t):
        """A = near partition point 1-c; B = near 1 (=0)."""
        num = self.pos[t]
        d_c = abs(num * self.gden - self.M * (self.gden - self.e))
        d_1 = min(num, self.M - num) * self.gden
        return "A" if d_c < d_1 else "B"


def affine(bits, i, j):
    o, A = 0, 0
    p2 = 1
    for t in range(i, j):
        if bits[t]:
            A = 3 * A + p2
            o += 1
        p2 <<= 1
    return o, A


def exact_floor(bits, n, qm, M1):
    """Exact seed floor from event (n, M1): returns bit length or None."""
    agr = qm + M1
    o_u, A_u = affine(bits, n, n + qm)
    q_u = 3 ** o_u - (1 << qm)
    if q_u <= 0:
        return None, "subcrit"
    if 2 * A_u > (1 << agr):
        return None, "Acond"
    y_floor = ((1 << agr) - A_u + q_u - 1) // q_u
    o_n, A_n = affine(bits, 0, n)
    num = y_floor * (1 << n) - A_n
    if num <= 0:
        return 0, "ok"
    x_floor = -(-num // 3 ** o_n)
    return x_floor.bit_length() - 1, "ok"


def j7bc():
    print("=" * 72)
    print("J7B/C: structure + exact 3-step floors on rotation words")
    print("=" * 72)
    angles = [("alpha=[0;2,2,2,...]", [2] * 80),
              ("alpha=[0;1,1,1,...]", [1] * 170)]
    ok_struct = True
    for aname, cf in angles:
        conv = convergents(cf)
        for s_target in (0.10, 0.20, 0.27, 0.40):
            c_float = (1.0 + s_target) / L3
            c = Fraction(round(c_float * 10000), 10000)
            s = float(c) * L3 - 1.0
            for pname, rho in (("rho=1/7", Fraction(1, 7)),
                               ("rho=377/1000", Fraction(377, 1000))):
                scales = [i for i, (p, q) in enumerate(conv)
                          if 60 <= q <= 12000 and i + 1 < len(conv)
                          and conv[i + 1][1] <= 30000]
                need = max(4 * (conv[i + 1][1] + conv[i][1]) + conv[i][1]
                           for i in scales) + 10
                W = RotWord(conv, rho, c, need)
                bits = W.bits
                rows = []
                for i in scales:
                    qm, qm1 = conv[i][1], conv[i + 1][1]
                    # collect first elements of S_m with classes
                    elems = []
                    lim = min(need - qm, 3 * (qm1 + qm))
                    for t in range(lim):
                        if bits[t] != bits[t + qm]:
                            elems.append((t, W.classify(t)))
                            if len(elems) >= 10:
                                break
                    if len(elems) < 4:
                        continue
                    # per-stream two-value return check
                    okgap = True
                    for cl in ("A", "B"):
                        st = [t for t, k in elems if k == cl]
                        for a, b in zip(st, st[1:]):
                            if b - a not in (qm1, qm1 + qm):
                                okgap = False
                    # adjacency (pairs) should NOT dominate: count adjacent
                    adj = sum(1 for (t1, _), (t2, _) in zip(elems, elems[1:])
                              if t2 == t1 + 1)
                    # chain events
                    t0, cl0 = elems[0]
                    # step-2 event at n = t0+1
                    nxt = elems[1][0]
                    ev2 = (t0 + 1, nxt - (t0 + 1))
                    # step-3: first element of the other stream
                    others = [t for t, k in elems if k != cl0]
                    ev3 = None
                    if others:
                        t2 = others[0]
                        after = [t for t, _ in elems if t > t2]
                        if after:
                            ev3 = (t2 + 1, after[0] - (t2 + 1))
                    floors = []
                    for (n, M1) in [(0, t0), ev2] + ([ev3] if ev3 else []):
                        fb, why = exact_floor(bits, n, qm, M1)
                        floors.append(fb if fb is not None else -1)
                    cert = max(floors)
                    rows.append((i, qm, qm1, t0, cl0, adj, okgap, cert))
                    if not okgap:
                        ok_struct = False
                # compact report
                line = " ".join(f"m{i}(q={qm}):{cert}" +
                                ("" if okgap else "!GAPVIOL")
                                for i, qm, qm1, t0, cl0, adj, okgap, cert
                                in rows)
                adjtot = sum(r[5] for r in rows)
                growing = all(b[7] > a[7] * 1.2 for a, b in
                              zip(rows, rows[1:])) if len(rows) > 2 else None
                print(f"  {aname} s={s:.3f} {pname}: adjpairs={adjtot} "
                      f"floors(bits): {line}  growing={growing}")
    print(f"\nJ7B structure (per-stream two-value gaps): "
          f"{'PASS' if ok_struct else 'FAIL'}")
    print()
    return ok_struct


if __name__ == "__main__":
    j7a()
    j7bc()
