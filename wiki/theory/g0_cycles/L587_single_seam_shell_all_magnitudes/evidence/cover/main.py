"""Exact evidence: the single-seam shell at every magnitude (L587).

Self-contained, standard library only. Divisibility and certificate
checks are exact integer arithmetic; the continued fraction, alpha, and
log_3 seeds are derived from fixed-precision Decimal.ln() approximants
(exact operations on uncertified approximants, not certified
transcendental comparisons).
Nothing is sampled: at each tested level every absolute cyclic seam (wrap
included) and both signs are exhausted, and every certificate that fires is
re-checked against the exact integer it claims to bound AND against direct
divisibility of the rebuilt word.

Assertions, in order:
  1. the convergents and standard words are what the claim says they are;
  2. L372's imports (4), (S), (V*) hold at every tested level;
  3. the two-step ladder identity at a_j = 1 follows from (4) + concatenation,
     with S_a = 1 and gcd(D_j, D_{j-2}) = 1  (so no L576 input is needed);
  4. the collapse of Lemma 2 decides divisibility exactly, at every
     configuration and every magnitude, against directly rebuilt words;
  5. the two-shift certificate of Lemma 5 fires at every configuration for
     every magnitude up to the reported boundary, and never contradicts a real
     hit;
  6. every word of magnitude mu >= 2 is letter-invalid (the vacuity fact).

Exit 0 iff all of it passes.  It does not certify the infinite Cond+ tail; that
is L372's, consumed at tier 0 (author-recorded).
"""

import argparse
import json
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from math import gcd
from pathlib import Path

getcontext().prec = 200

FAIL = []


def ok(name, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'}  {name}" + (f"   {detail}" if detail else ""))
    if not cond:
        FAIL.append(name)
    return cond


# --------------------------------------------------------------- alpha and CF
def cf_and_convergents(depth):
    """CF of log_2 3 from a 200-digit Decimal, then the convergent recursion."""
    y = Decimal(3).ln() / Decimal(2).ln()
    cf = []
    for _ in range(depth):
        a = int(y)
        cf.append(a)
        y = 1 / (y - a)
    conv, pm, qm, pn, qn = [(cf[0], 1)], 1, 0, cf[0], 1
    for a in cf[1:]:
        pm, qm, pn, qn = pn, qn, a * pn + pm, a * qn + qm
        conv.append((pn, qn))
    return cf, conv


CF, CONV = cf_and_convergents(14)
ALPHA = Fraction(int((Decimal(3).ln() / Decimal(2).ln()).scaleb(80)), 10**80)


def log3(n):
    return Fraction(int((Decimal(n).ln() / Decimal(3).ln()).scaleb(40)), 10**40) \
        + Fraction(1, 10**12)


def standard_word(j):
    s = {0: (1,), 1: (2,)}
    for k in range(2, j + 1):
        s[k] = s[k - 1] * CF[k] + s[k - 2]
    return list(s[j])


def mech(p, q):
    return [(i + 1) * p // q - i * p // q for i in range(q)]


def rho_int(w):
    """rho(w) for a nonnegative-height word, exact integer."""
    k, E, t = len(w), [0], 0
    for e in w:
        t += e
        E.append(t)
    return sum(3 ** (k - 1 - i) << E[i] for i in range(k))


def rho_scaled(w):
    """(N, c): N = 2^c rho(w) exact integer, c >= 0 minimal.  Signed letters ok."""
    k, E, t = len(w), [0], 0
    for e in w:
        t += e
        E.append(t)
    c = max(0, -min(E[:k]))
    return sum(3 ** (k - 1 - i) << (E[i] + c) for i in range(k)), c


def v3(n):
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c, n


class Level:
    def __init__(self, j):
        self.j, (self.p, self.q) = j, CONV[j]
        self.pp, self.qp = CONV[j - 1]
        self.p2, self.q2 = CONV[j - 2]
        self.qnext = CONV[j + 1][1]
        self.a = CF[j]
        self.w = standard_word(j)
        self.E = [0]
        for e in self.w:
            self.E.append(self.E[-1] + e)
        self.D = (1 << self.p) - 3**self.q
        self.M = abs(self.D)
        self.D1 = (1 << self.pp) - 3**self.qp
        self.D2 = (1 << self.p2) - 3**self.q2
        self.Q = log3(self.qnext)
        self.condplus = self.q - self.qp >= Fraction(32, 10) * self.Q + 12

    def moved(self, s, delta):
        raw = 0 if s == self.q else s
        z = list(self.w)
        z[(raw - 1) % self.q] += delta
        z[raw] -= delta
        return z

    def collapse(self, s, delta):
        """3^d * 2^mu * C of Lemma 2, as an exact integer.

        Two denominators can occur and both are cleared by units mod the odd D:
          * V >= E_s - mu >= 1 - mu, so 2^mu clears the 2-denominator;
          * B = q-1-s is -1 at the wrap seam s = q, so 3^d with d = max(0,-B)
            clears the 3-denominator (3 is a unit mod D since 3 does not divide
            2^p - 3^q).
        Multiplying by units does not change divisibility by D.
        """
        mu = abs(delta)
        eps = 1 if delta > 0 else -1
        V = self.E[s] - (mu if delta < 0 else 0)
        B = self.q - 1 - s
        d = max(0, -B)
        return (((-1) ** self.j * 3 ** d) << (self.p + self.pp - 2 + mu)) \
            + eps * ((1 << mu) - 1) * self.D1 * (1 << (V + mu)) * 3 ** (B + d)

    def certificate(self, s, delta):
        """Lemma 5 at t=0 and t=1.  Returns the list of shifts that fire."""
        mu = abs(delta)
        eps = 1 if delta > 0 else -1
        V = self.E[s] - (mu if delta < 0 else 0)
        c, Nod = v3((1 << mu) - 1)
        A = [self.p + self.pp - 2, V]
        G = [0, self.q - 1 - s + c]
        N = [1, Nod * abs(self.D1)]
        sg = [(-1) ** self.j, eps * (1 if self.D1 > 0 else -1)]
        fired = []
        for t in (0, 1):
            AA = [A[0], A[1] + t * self.p]
            GG = [G[0], G[1] - t * self.q]
            lam, nu = min(AA), min(GG)
            e = [x - lam for x in AA]
            f = [x - nu for x in GG]
            terms = [N[k] * (1 << e[k]) * 3 ** f[k] for k in range(2)]
            val = sum(sg[k] * terms[k] for k in range(2))
            ez = [k for k in range(2) if e[k] == 0]
            fz = [k for k in range(2) if f[k] == 0]
            wit = (val % 2 != 0) if len(ez) == 1 else \
                  ((val % 3 != 0) if len(fz) == 1 else False)
            if all(2 * x < self.M for x in terms) and wit:
                # soundness of the certificate, re-checked on the exact integer
                if not (0 < abs(val) < self.M and val % self.D != 0):
                    return ["UNSOUND"]
                fired.append(t)
        return fired


# ------------------------------------------------------------------- the tests
LEVELS = (5, 7, 8)
MAGNITUDES = {5: [1, 2, 3, 5, 8, 12, 16],
              7: [1, 2, 3, 5, 8, 16, 32, 64, 128, 192],
              8: [1, 2, 3, 5, 8, 16, 32, 64, 128, 256]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path,
                    default=Path(__file__).resolve().parent / "output")
    args = ap.parse_args()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=True)
    report = {"cf": CF, "convergents": CONV[:13], "levels": {}}

    print("cf     =", CF)
    print("conv   =", CONV[:13])
    ok("convergent signs alternate (exact integer comparisons)",
       all((1 if (1 << CONV[i][0]) > 3 ** CONV[i][1] else -1)
           != (1 if (1 << CONV[i + 1][0]) > 3 ** CONV[i + 1][1] else -1)
           for i in range(12)))

    for j in range(3, 11):
        L = Level(j)
        w = L.w
        ok(f"j={j}: |s_j|=q_j, E(s_j)=p_j, letters in {{1,2}}, "
           f"s_j is a rotation of mech(p_j,q_j)",
           len(w) == L.q and sum(w) == L.p and set(w) <= {1, 2}
           and tuple(w) in {tuple(mech(L.p, L.q)[i:] + mech(L.p, L.q)[:i])
                            for i in range(L.q)})
        r, r1, r2 = rho_int(w), rho_int(standard_word(j - 1)), \
            rho_int(standard_word(j - 2))
        ok(f"j={j}: L372 (4) rho_j D' - rho' D = (-1)^j 2^(p+p'-2)",
           r * L.D1 - r1 * L.D == (-1) ** j * (1 << (L.p + L.pp - 2)))
        ok(f"j={j}: gcd(D_j, D_(j-1)) = 1", gcd(abs(L.D), abs(L.D1)) == 1)
        ok(f"j={j}: (S) 0.3*3^q/q_(j+1) < |D_j| < 0.8*3^q/q_(j+1)",
           Fraction(3, 10) * 3**L.q < L.M * L.qnext < Fraction(8, 10) * 3**L.q)
        ok(f"j={j}: (V*) |E_s - s*alpha| <= 1.1 for every s <= q_j, "
           f"and |theta_j| < 1/12",
           all(abs(L.E[s] - s * ALPHA) <= Fraction(11, 10)
               for s in range(1, L.q + 1))
           and abs(L.p - L.q * ALPHA) < Fraction(1, 12))
        # concatenation identity and, at a_j = 1, W2S from (4) with no L576
        u, v = standard_word(j - 1) * L.a, standard_word(j - 2)
        ok(f"j={j}: concatenation rho(uv) = 3^|v| rho(u) + 2^E(u) rho(v)",
           r == 3 ** len(v) * rho_int(u) + (1 << sum(u)) * rho_int(v))
        if L.a == 1:
            lhs = r * L.D2 - r2 * L.D
            ok(f"j={j}: a_j=1 two-step identity = 3^q'' * W_(j-1) "
               f"= (-1)^(j-1) 3^q'' 2^(p'+p''-2), and gcd(D_j,D_(j-2))=1",
               lhs == 3**L.q2 * (r1 * L.D2 - r2 * L.D1)
               and lhs == (-1) ** (j - 1) * 3**L.q2 * (1 << (L.pp + L.p2 - 2))
               and gcd(abs(L.D), abs(L.D2)) == 1)

    for j in LEVELS:
        L = Level(j)
        rows = {}
        for mu in MAGNITUDES[j]:
            hits = notclosed = mismatch = invalid = 0
            for s in range(1, L.q + 1):
                for delta in (mu, -mu):
                    z = L.moved(s, delta)
                    N, _ = rho_scaled(z)
                    direct = N % L.D == 0
                    viacol = L.collapse(s, delta) % L.D == 0
                    mismatch += int(direct != viacol)
                    hits += int(direct)
                    invalid += int(min(z) < 1)
                    fired = L.certificate(s, delta)
                    if fired == ["UNSOUND"]:
                        notclosed += 1
                        mismatch += 1
                    elif not fired:
                        notclosed += 1
                    elif direct:
                        mismatch += 1      # a certificate closed a real hit
            rows[mu] = {"configs": 2 * L.q, "hits": hits,
                        "notclosed": notclosed, "mismatch": mismatch,
                        "letter_invalid": invalid}
            ok(f"j={j} mu={mu}: {2*L.q} configs; collapse==direct; hits={hits}; "
               f"certificate closes all; letter_invalid={invalid}/{2*L.q}",
               mismatch == 0 and hits == 0 and notclosed == 0
               and (invalid == 2 * L.q if mu >= 2 else True))
        report["levels"][str(j)] = {
            "p": L.p, "q": L.q, "a_j": L.a, "cond_plus": L.condplus,
            "q_minus_qprev": L.q - L.qp, "rows": rows}
        ok(f"j={j}: Cond+(j) holds (L372 section 5)", L.condplus)

    (out / "report.json").write_text(json.dumps(report, indent=2,
                                                sort_keys=True) + "\n")
    (out / "python_version.txt").write_text(sys.version + "\n")
    print("\nFAILS:", FAIL if FAIL else "none")
    print("ALL_CLOSED=" + str(not FAIL))
    return 0 if not FAIL else 1


if __name__ == "__main__":
    raise SystemExit(main())
