"""Forcing-covariant rectification tests on complete cells.

For a positive 2t-word e of total 2a put gD=gcd(D,rho(e)), gM=gcd(M,rho(e)).
e is a primitive 3x+d cycle with d=(D/gD)(M/gM) (up to the common factor).
  DRC (minus-three rectification at its own denominator): if D|rho(e), some
      positive t-word v of total a has gM | rho^-(v)  (a literal -3 cycle at
      forcing M/gM).  At a unit source gM=M, impossible by the sign lemma.
  MRC (plus-three at its own forcing): if M|rho(e), some v has gD | rho(v).
      At a unit source gD=D, which is the win.  L7904 refutes it at (37,59),(25,40).
Every word is enumerated by half-numerator residue matching; no cutoff."""
import itertools
from util.sum_cycle_control import need
from math import gcd
from sympy import divisors

def Nval(E, n, m3=3):
    return sum(m3 ** (n - 1 - i) * (1 << e) for i, e in enumerate(E))

def comps(t, s):
    for c in itertools.combinations(range(1, s), t - 1):
        yield (0,) + c

def word(E, s):
    E = list(E) + [s]
    return [E[i + 1] - E[i] for i in range(len(E) - 1)]

def word_to_E(w):
    E, s = [], 0
    for x in w:
        E.append(s); s += x
    return E

def canon(w):
    return min(tuple(w[i:] + w[:i]) for i in range(len(w)))

def primitive(w):
    n = len(w)
    return all(w[d:] + w[:d] != w for d in range(1, n) if n % d == 0)

def heights(w, t, a):
    n = 2 * t
    return [sum(w[(i + j) % n] for j in range(t)) - a for i in range(n)]

def achievable(K, gset):
    """divisors g of K dividing some element of gset (gset = gcds with K)."""
    return {g for g in divisors(K) if any(x % g == 0 for x in gset)}

def cell(t, a):
    D, M = 2 ** a - 3 ** t, 2 ** a + 3 ** t
    halfp, halfm = set(), set()
    for E in comps(t, a):
        halfp.add(gcd(D, Nval(E, t)))
        halfm.add(gcd(M, abs(Nval(E, t, -3))))
    divp, divm = achievable(D, halfp), achievable(M, halfm)
    out = {"t": t, "a": a, "D": D, "M": M, "D_divisors": divisors(D), "M_divisors": divisors(M),
           "plus_achievable": sorted(divp), "minus_achievable": sorted(divm)}
    for name, K in (("Dfull", D), ("Mfull", M)):
        necks = {}
        for a1 in range(t, 2 * a - t + 1):
            a2 = 2 * a - a1
            tab = {}
            for E2 in comps(t, a2):
                tab.setdefault(((1 << a1) * Nval(E2, t)) % K, []).append(E2)
            for E1 in comps(t, a1):
                r = (-(3 ** t) * Nval(E1, t)) % K
                for E2 in tab.get(r, ()):
                    w = word(E1, a1) + word(E2, a2)
                    if not primitive(w):
                        continue
                    cw = canon(w)
                    if cw in necks:
                        continue
                    rho = Nval(word_to_E(list(cw)), 2 * t)
                    need(rho % K == 0, 'full numerator match')
                    H = [abs(x) for x in heights(list(cw), t, a)]
                    necks[cw] = (gcd(D, rho), gcd(M, rho), len(set(H)) > 1)
        rows = []
        for cw, (gD, gM, chg) in sorted(necks.items()):
            if name == "Dfull":
                ok = gM in divm
                rows.append({"w": list(cw), "gM": gM, "d": M // gM, "changing": chg, "DRC": ok})
            else:
                ok = gD in divp
                rows.append({"w": list(cw), "gD": gD, "d": D // gD, "changing": chg, "MRC": ok})
        key = "DRC" if name == "Dfull" else "MRC"
        out[name] = {"cycles": len(rows), "changing": sum(r["changing"] for r in rows),
                     "d_values": sorted({r["d"] for r in rows}),
                     "fail_changing": [r for r in rows if r["changing"] and not r[key]],
                     "fail_constant": [r for r in rows if not r["changing"] and not r[key]],
                     "nontrivial_pass": [r for r in rows if r[key] and (r.get("gM", 1) > 1 or r.get("gD", 1) > 1)][:20]}
    return out


def check_denominator_cell():
    r=cell(11,19)
    need(r['Dfull']['cycles']==r['Dfull']['changing']==1725,
         'complete primitive changing D-full necklaces')
    need(r['Mfull']['cycles']==r['Mfull']['changing']==694,
         'complete primitive changing M-full necklaces')
    need(min(r['Dfull']['d_values'])==49, 'least missing M cofactor')
    need(len(r['Dfull']['fail_changing'])==1 and
         r['Dfull']['fail_changing'][0]['d']==49, 'unique failed own-denominator signed supplier')
    need(r['Mfull']['d_values']==[347141], 'all mirror denominators')
    need(r['minus_achievable']==[1,5,7,35,49,245,343,409,1715,2045,2863],
         'all achievable signed numerator divisors')
