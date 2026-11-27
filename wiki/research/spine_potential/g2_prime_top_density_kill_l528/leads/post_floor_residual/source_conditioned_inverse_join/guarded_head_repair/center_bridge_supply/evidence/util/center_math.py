"""Exact CCB audit and finite three-stage cascade test; not a coverage proof.

Chronological words throughout. Enumerates every run length compatible with
the supplied finite head, every donor run allowed by the full q-adic guard,
and all reduced center tails up to D. Identical tails are retained: different
run lengths can give genuine deep heads. Every replacement is replayed.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
import json
import sys

MAPS = {
    "p3": (3, 1, ((-1, "1"), (-5, "110"), (-7, "101"),
                   (-10, "011"), (-17, "11110111000"))),
    "m3": (3, -1, ((1, "1"), (5, "110"), (7, "101"),
                    (10, "011"), (17, "11110111000"))),
    "p5": (5, 1, ((-1, "10"), (-2, "01"), (13, "1110000"), (1, "11000"))),
}

def check(ok, message):
    if not ok:
        raise AssertionError(message)

def value(x, w, q=3, b=1):
    for c in w:
        x = x / 2 if c == "0" else (q * x + b) / 2
    return x

def literal(n, length, q=3, b=1):
    xs, w = [n], ""
    for _ in range(length):
        w += str(n % 2)
        n = n // 2 if n % 2 == 0 else (q * n + b) // 2
        xs.append(n)
    return xs, w

def clock(w, q=3):
    return F(q ** w.count("1"), 2 ** len(w))

def valuation(n, q):
    check(n != 0, "zero valuation")
    k = 0
    while n % q == 0:
        n //= q
        k += 1
    return k

class Engine:
    def __init__(self, name, D):
        self.name, self.D = name, D
        self.q, self.b, self.centers = MAPS[name]
        self.table = defaultdict(list)
        for ci, (c, u) in enumerate(self.centers):
            check(value(F(c), u, self.q, self.b) == c, (name, c, u))
            todo = [("", F(c))]
            while todo:
                w, z = todo.pop()
                self.table[z].append((ci, w, w.count("1")))
                if len(w) < D:
                    for ch in "01":
                        ww = w + ch
                        if not ww.startswith(u):
                            todo.append((ww, value(z, ch, self.q, self.b)))

    @lru_cache(maxsize=2048)
    def replacements(self, n, w, cap):
        """Return distinct sources and their best actual heads into F_w(n)."""
        xs, actual = literal(n, len(w), self.q, self.b)
        check(actual == w, (n, w, actual))
        best = {n: (w, None)}
        for s, x in enumerate(xs):
            for ci, (c1, u1) in enumerate(self.centers):
                diff = x - c1
                if diff == 0:
                    continue
                p1, l1 = u1.count("1"), len(u1)
                e = valuation(diff, self.q)
                k = 0
                while True:
                    start = s + k * l1
                    check(F(xs[start]-c1)==F(self.q**(p1*k),2**(l1*k))*diff,
                          ('run conversion',n,s,k,c1))
                    z, o = F(c1), 0
                    for d in range(min(self.D, len(w) - start) + 1):
                        if d:
                            ch = w[start + d - 1]
                            z = value(z, ch, self.q, self.b)
                            o += ch == "1"
                        X = w[start:start + d]
                        if X.startswith(u1):
                            break
                        for cj, Y, oy in self.table.get(z, ()):
                            c2, u2 = self.centers[cj]
                            p2, l2 = u2.count("1"), len(u2)
                            for kp in range((p1*k + o + e - oy) // p2 + 1):
                                E3 = p1*k + o - p2*kp - oy
                                E2 = l2*kp + len(Y) - l1*k - d
                                m = F(c2) + diff * F(self.q)**E3 * F(2)**E2
                                if m.denominator != 1 or not (1 <= m <= cap):
                                    continue
                                m = m.numerator
                                V = u2*kp + Y
                                end = start + d
                                vw = V + w[end:]
                                if m in best and clock(vw, self.q) <= clock(best[m][0], self.q):
                                    continue
                                ys, vv = literal(m, len(vw), self.q, self.b)
                                check(vv == vw and ys[-1] == xs[-1],
                                      ("bad donor", n, w, m, vw, s, ci, k, X, cj, kp, Y))
                                if c1<0 and c2<0 and self.q==3:
                                    check(len(V)<=len(X)+valuation(m-c2,2),
                                          ('source-height length bound',m,V,X,c2))
                                K = F(self.q)**(-E3) * F(2)**(-E2)
                                check(clock(vw, self.q)/clock(w, self.q) == K/clock(w[:s], self.q),
                                      "payment mismatch")
                                best[m] = (vw, {"s": s, "center": c1, "k": k, "X": X,
                                    "partner": c2, "kp": kp, "Y": Y,
                                    "meeting": end, "donor_word": V})
                    if w[start:start+l1] != u1 or start + l1 > len(w):
                        break
                    k += 1
        return best

    def cascade(self, n, t, cap, depth=3, max_states=5000):
        xs, w = literal(n, t, self.q, self.b)
        states = {n: (w, [])}
        rows = []
        for dep in range(1, depth+1):
            nxt = dict(states)
            for m, (v, chain) in states.items():
                for u, (vv, cert) in self.replacements(m, v, cap).items():
                    if u not in nxt or clock(vv, self.q) > clock(nxt[u][0], self.q):
                        nxt[u] = (vv, chain + [{"from": m, "to": u, **cert}])
            check(len(nxt) <= max_states, ("state limit", n, t, dep, len(nxt)))
            states = nxt
            units = [(clock(v, self.q)/clock(w, self.q), u, v, chain)
                     for u, (v, chain) in states.items() if u % self.q]
            gain, u, v, chain = max(units, key=lambda row:(row[0],-row[1]))
            rows.append({"depth": dep, "states": len(states), "gain": str(gain),
                         "donor": u, "word": v, "chain": chain})
        return {"map": self.name, "D": self.D, "n": n, "t": t, "endpoint": xs[-1],
                "cap": cap, "rows": rows}

def audit():
    # Three independently replayed actual profiles and the omitted pure run.
    examples = [(8191, 51, 7475, 16, F(2**35,3**22)),
                (7, 7, 5, 0, F(2**7,3**4)),
                (32767, 51, 21305, 11, None),
                (2047, 0, 1819, 3, F(9,8))]
    out = []
    for n,t,m,M,expected in examples:
        xs,w = literal(n,t)
        ys,v = literal(m,M)
        if n == 32767:  # recover the unique hit, not an assumed word length
            ys,vv = literal(m,80)
            M = ys.index(xs[-1]); v = vv[:M]
            ys = ys[:M+1]
        check(xs[-1] == ys[-1], (n,t,m,M))
        g = clock(v)/clock(w)
        check(g > 1 and m % 3, (n,g))
        if expected is not None:
            check(g == expected, (n,g,expected))
        out.append({"n":n,"t":t,"donor":m,"M":M,"word":v,"gain":str(g)})
    e = Engine("p3", 6)
    rr = e.replacements(2047, "", 2047)
    check(rr[1819][0] == "110", rr)
    return out

if __name__ == "__main__":
    if len(sys.argv) == 1 or sys.argv[1] == "audit":
        print(json.dumps(audit(), indent=2))
    else:
        name, D, depth, capfactor = sys.argv[1], *map(int, sys.argv[2:5])
        e = Engine(name, D)
        for arg in sys.argv[5:]:
            n,t = map(int, arg.split(":"))
            result = e.cascade(n,t,n*capfactor,depth)
            print(json.dumps(result), flush=True)
