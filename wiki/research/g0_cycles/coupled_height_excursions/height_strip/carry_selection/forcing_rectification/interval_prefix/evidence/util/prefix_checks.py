"""Exact common dyadic-prefix rectification tests; no source is rounded silently."""
import json
from fractions import Fraction
from pathlib import Path


def need(ok, label):
    if not ok:
        raise RuntimeError(label)


def low(n):
    return n & -n


def rho(word, ms):
    z, a = 0, 0
    for i, e in enumerate(word):
        z = ms[i % len(ms)]*z + (1 << a)
        a += e
    return z


def source(d, word, ms):
    t, a = len(word)//2, sum(word)//2
    prod = 1
    for m in ms:
        prod *= m
    D, M = (1 << a)-prod, (1 << a)+prod
    z = Fraction(d*rho(word, ms), D*M)
    xs = []
    for i, e in enumerate(word):
        need(z.denominator == 1 and z > 0 and int(z) % 2 == 1, "ordinary source")
        xs.append(int(z))
        z = (ms[i % t]*z+d)/(1 << e)
    need(z == xs[0], "source closure")
    h = [sum(word[(i+j) % (2*t)] for j in range(t))-a for i in range(2*t)]
    ell, rr = [max(-v, 0) for v in h], [max(v, 0) for v in h]
    P = [(1 << ell[i])*xs[i] for i in range(2*t)]
    Q = [(1 << rr[i])*xs[(i+t) % (2*t)] for i in range(2*t)]
    alpha = [word[i]+ell[i]-ell[i+1] for i in range(t)]
    need(all(v >= 1 for v in alpha) and sum(alpha) == a, "legal alpha")
    need(P[t:] == Q[:t] and Q[t:] == P[:t], "exchanged rows")
    return dict(d=d, word=word, ms=ms, t=t, a=a, D=D, M=M,
                P=P[:t], Q=Q[:t], alpha=alpha, xs=xs, ell=ell[:t], r=rr[:t])


def candidates(p, q, mode, extra_bits=0):
    p, q = sorted((p, q))
    out = {}
    # Every retained candidate has odd core >1. Therefore R>=3B and
    # R<p+B imply B<p/2: these finite cutoffs cover the declared family.
    for k in range(max(p.bit_length(), q.bit_length())+extra_bits+1 if mode == "shift_3" else p.bit_length()+1):
        B = 1 << k
        if mode == "shift_3":
            lo, hi = max(1, q-B+1), p+B-1
            for shift in range(-3, 4):
                for z in range(-(-(lo-shift)//B), (hi-shift)//B+1):
                    R = shift+B*z
                    if R > 0 and R//low(R) > 1:
                        out.setdefault(R, []).append((k, shift))
            continue
        if mode == "floor":
            zs = [p//B] if p//B == q//B else []
        elif mode == "floor_ceil":
            zs = ([p//B] if p//B == q//B else [])
            if (p+B-1)//B == (q+B-1)//B:
                zs.append((p+B-1)//B)
        else:
            # Exact existence of one common offset theta in [0,1).
            lo, hi = q-B+1, p+B-1
            zs = range(max(1, -(-lo//B)), hi//B+1)
        for z in zs:
            R = B*z
            if R > 0 and R//low(R) > 1:
                out.setdefault(R, []).append(k)
    return out


def primitive(word):
    return next(p for p in range(1, len(word)+1)
                if len(word) % p == 0 and all(word[i] == word[i % p] for i in range(len(word))))


def accepted(s, raw):
    t, a, d, alpha, ms, D = (s[k] for k in ("t", "a", "d", "alpha", "ms", "D"))
    b = min(low(R).bit_length()-1 for R in raw)
    R = [v >> b for v in raw]
    q = [low(v).bit_length()-1 for v in R]
    yy = [v//low(v) for v in R]
    v = [alpha[i]+q[(i+1) % t]-q[i] for i in range(t)]
    need(min(q) == 0 and max(q) <= a-t, "complete legal height range")
    need(all(e >= 1 for e in v) and sum(v) == a, "physical exponents")
    need(all((1 << v[i])*yy[(i+1) % t] == ms[i]*yy[i]+d for i in range(t)),
         "literal ordinary edges")
    N = rho(v, ms)
    need(d*N % D == 0 and d*N//D == yy[0], "full target conductor")
    p = primitive(yy)
    need(p < 2*t and a*p % t == 0 and a*p//t < 2*a, "strict original rank decrease")
    # Original-alpha carries through their complete upper zero boundary.
    for i in range(t):
        terms = (ms[i]*R[i], d*(1 << q[i]))
        rhs = (1 << alpha[i])*R[(i+1) % t]
        width = max(rhs.bit_length(), *(v.bit_length() for v in terms))+2
        carry = 0
        for bit in range(width+1):
            z = carry + sum((n >> bit) & 1 for n in terms)
            need(z % 2 == ((rhs >> bit) & 1), "binary target edge")
            carry = z//2
        need(carry == 0 and rhs >> width == 0, "upper zero boundary")
    if all(m == 3 for m in ms):
        need(not set(yy).intersection(s["xs"]), "detached ordinary component")
        # Full inclusive envelope, not merely the source strip.
        C = [0]*t
        for j in range(t):
            extreme = [1]*t
            extreme[j] = a-t+1
            eq = [0]
            for i in range(t):
                eq.append(eq[-1]+extreme[i]-alpha[i])
            eq = [z-min(eq) for z in eq[:-1]]
            for i in range(t):
                w = extreme[i:]+extreme[:i]
                Ri = Fraction((1 << eq[i])*d*rho(w, ms), D)
                C[i] = max(C[i], Ri.numerator//Ri.denominator)
        need(all(1 <= R[i] <= C[i] for i in range(t)), "complete inclusive envelope")
        coeff, A = [], 0
        for i in range(t):
            coeff.append(3**(t-1-i)*(1 << A))
            A += alpha[i]
        Nq = sum(coeff[i]*(1 << q[i]) for i in range(t))
        Nell = sum(coeff[i]*(1 << s["ell"][i]) for i in range(t))
        U0 = s["P"][0]-s["Q"][0]
        need(D*(R[0]-s["P"][0]) == d*(Nq-Nell)-(1 << a)*U0,
             "both original source endpoints in the charge")
        charge = D*s["Q"][0]-d*Nq
        need(charge != 0, "nonzero signed charge")
    return {"word": v, "y": yy, "R": R, "q": q,
            "ranks": [p, a*p//t], "rho": N, "unit_residue": N % D}


def construct(s, mode):
    sets = [candidates(p, q, mode, s["a"]-s["t"]+3) for p, q in zip(s["P"], s["Q"])]
    hits = []
    failures = {"nonintegral": 0, "outside_next_candidates": 0, "nonclosure": 0}
    for start in sets[0]:
        R, row, good = start, [], True
        for i in range(s["t"]):
            row.append(R)
            n = s["ms"][i]*R+s["d"]*low(R)
            if n % (1 << s["alpha"][i]):
                failures["nonintegral"] += 1
                good = False
                break
            R = n >> s["alpha"][i]
            if R not in sets[(i+1) % s["t"]]:
                failures["outside_next_candidates"] += 1
                good = False
                break
        if good:
            if R == start:
                hits.append(accepted(s, row))
            else:
                failures["nonclosure"] += 1
    return {"mode": mode, "phase_candidate_counts": list(map(len, sets)),
            "hits": hits, "failures_at_phase_zero_cut": failures}


def run():
    inputs = Path(__file__).resolve().parents[3]/"affine_prefix/evidence/assets/sources.json"
    result = []
    for item in json.loads(inputs.read_text())["sources"]:
        w, d = item["word"], item["d"]
        s = source(d, w, [3]*(len(w)//2))
        result.append({"d": d, "t": s["t"], "a": s["a"],
                       "results": [construct(s, mode) for mode in ("floor", "floor_ceil", "common_offset", "shift_3")]})
        if d == 5063:
            known = accepted(s, [13298,25010,42578,34465,54229,83875,32086])
            need(known["word"] == [1,1,1,1,1,4,3], "known-target consumer control")
            result[-1]["known_target_consumer_control"] = known
    s = source(1, [1,1,1,1,2,2,3,1,3,1], [9,1,3,3,3])
    result.append({"d": 1, "m": s["ms"], "t": 5, "a": 8,
                   "results": [construct(s, mode) for mode in ("floor", "floor_ceil", "common_offset", "shift_3")]})
    for k in (6, 12, 60):
        p, q = (1 << k)-3, (1 << k)+3
        need(p % 3 and q % 3 and p//low(p)>1 and q//low(q)>1, "3-unit pair")
        need(not candidates(p, q, "common_offset"), "common-prefix pure-power trap")
        shifted = candidates(p, q, "shift_3", 3)
        need((1 << k)+1 in shifted, "shifted-grid repair escapes pure-power trap")
        result.append({"pure_power_trap_k": k, "endpoints": [p, q],
                       "shifted_candidate": (1 << k)+1})
    for k in (5, 11, 61):
        p, q = (1 << k)-1, (1 << k)+2
        pp, qq = (3*p+1)//2, (3*q+2)//2
        need(all(v % 3 and v//low(v)>1 for v in (p,q,pp,qq)), "changing-height local unit control")
        need(low(p) == 1 and low(q) == 2 and low(pp) == 1 and low(qq) == 4,
             "actual local heights one and two")
        need(not candidates(p, q, "common_offset"), "positive-height pure-power trap")
        shifted = candidates(p, q, "shift_3", 3)
        repaired = (1 << k)+3
        need(repaired in shifted and repaired % 3 and repaired not in (p,q),
             "shifted grid gives a distinct 3-unit local candidate")
        result.append({"changing_height_trap_k": k, "endpoints": [p,q],
                       "next_endpoints": [pp,qq], "heights": [1,2],
                       "shifted_candidate": repaired})
    return result
