"""Nonlinear absolute fold, cyclic additive repairs and constant shifts.

Every candidate is solved in Fraction arithmetic.  Word enumeration is
complete only in the explicitly listed small target cells.  Large mirror
controls receive the exact fold and constant-shift tests, not a word census.
"""
from fractions import Fraction
from collections import Counter
import json
from pathlib import Path

EV = Path(__file__).resolve().parents[1]
from util.arithmetic import profile, target, rho, low, valuation, require, compositions, primitive_period
from util.finite_correction import finite_columns


def fold(p, scale):
    t, D = p["t"], p["D"]
    W = [abs(scale*x) for x in p["U"][:t]]
    f = [(1 << p["alpha"][i]) * W[(i+1) % t] - 3*W[i] for i in range(t)]
    require(sum(c*v for c, v in zip(p["c"], f)) == D*W[0], "new conductor D")
    for i in range(t):
        U, U1 = p["U"][i], p["U"][i+1]
        eta = 1 if U > 0 else -1
        h, H = p["h"][i], p["H"][i]
        s = 1 if h >= 0 else -1
        expected = (-scale*eta*s*((1 << H)-1) if U*U1 > 0
                    else scale*((1 << H)-1)-6*W[i])
        require(f[i] == expected, "fold forcing by crossing sign")
    return W, f


def translation_test(p, W, f, target_forcing):
    t = p["t"]
    if any(x.denominator != 1 for x in W):
        return dict(status="nonordinary folded input")
    W, f = [int(x) for x in W], [int(x) for x in f]
    # Positivity and any alpha=1 edge give a complete finite shift range.
    ones = [i for i in range(t) if p["alpha"][i] == 1]
    require(ones, "a<2t gives an alpha=1 phase")
    lower, upper = 1-min(W), min(f[i]-target_forcing for i in ones)
    hits = []
    for b in range(lower, upper+1):
        R = [x+b for x in W]
        if any(f[i]+((1 << p["alpha"][i])-3)*b != target_forcing*low(R[i])
               for i in range(t)):
            continue
        q = [valuation(x) for x in R]
        v = [p["alpha"][i]+q[(i+1) % t]-q[i] for i in range(t)]
        require(min(v) > 0 and sum(v) == p["a"], "translation literal word")
        require(target_forcing*sum(c*(1 << z) for c,z in zip(p["c"], q)) == p["D"]*R[0],
                "translation full D")
        hit = dict(b=b, R=R, q=q, word=v)
        hits.append(hit)
    return dict(target_forcing=target_forcing, lower=lower, upper=upper, hits=hits)


def all_corrections(p, W, f, d):
    t, a, D = (p[k] for k in ("t", "a", "D"))
    count, ordinary, positive_box, closest, denoms = 0, 0, 0, None, Counter()
    for word in compositions(t, a):
        q = [0]
        for i in range(t-1):
            q.append(q[-1]+word[i]-p["alpha"][i])
        m = min(q)
        q = [x-m for x in q]
        v, N, R = target(p, q, d)
        require(tuple(v) == word, "all cyclic target words")
        E = [R[i]-W[i] for i in range(t)]
        E.append(E[0])
        for i in range(t):
            require((1 << p["alpha"][i])*E[i+1] == 3*E[i]+d*(1 << q[i])-f[i],
                    "every exact additive correction edge")
        require(D*E[0] == N-D*W[0], "additive correction full conductor")
        count += 1
        denoms[R[0].denominator] += 1
        is_integer = all(x.denominator == 1 for x in R)
        ordinary += is_integer
        in_box = is_integer and all(R[i] < p["forcing"]*p["S"][i] for i in range(t))
        positive_box += in_box
        require(max(q) <= a-t, "finite canonical height range")
        universal_bound = Fraction(d*(1 << (2*(a-t)))*(3**t-2**t), D)
        require(max(R) <= universal_bound, "finite universal row bound")
        if is_integer:
            RR = [int(x) for x in R]
            for i in range(t):
                finite_columns(RR[i], RR[i+1] << p["alpha"][i], q[i], d)
                if in_box:
                    require(1-W[i] <= E[i] <= p["forcing"]*p["S"][i]-1-W[i],
                            "finite signed folded correction range")
            period = primitive_period(word)
            require(period <= t < 2*t and sum(word[:period]) <= a < 2*a,
                    "strict original primitive ranks")
            if d == p["forcing"]:
                require(not {RR[i] >> q[i] for i in range(t)} & {int(x) for x in p["x"]},
                        "same-forcing target shares no original odd value")
                P, Q = [int(d*x) for x in p["P"]], [int(d*x) for x in p["Q"]]
                U = [x-y for x,y in zip(P,Q)]
                EO = [RR[i]-P[i] for i in range(t+1)]
                I = D*Q[0]-N
                require(EO[-1] == EO[0]+U[0], "original signed seam retained")
                require(I == D*(Q[0]-RR[0]) and I != 0, "nonzero original quotient")
                if all(q[i] in (0,p["H"][i]) for i in range(t)):
                    uh = [Fraction((1 << p["A"][i])*U[i], 3**i) for i in range(t+1)]
                    flags = [(-1 if q[i] else 1)*(1 if p["h"][i] >= 0 else -1) == -1
                             for i in range(t)]
                    phi, i = Fraction(U[0]), 0
                    while i < t:
                        if not flags[i]:
                            i += 1
                            continue
                        start = i
                        while i < t and flags[i]:
                            i += 1
                        phi += uh[i]-uh[start]
                    require(3**t*phi == I, "both endpoints of every internal switch")
        score = (max(abs(x) for x in E), sum(abs(x) for x in E), R[0])
        if closest is None or score < closest[0]:
            closest = (score, dict(word=word, q=q, R=[str(x) for x in R],
                                  correction=[str(x) for x in E],
                                  ordinary=is_integer, in_source_box=in_box,
                                  N=N, D=D, full_D=N % D == 0))
    return dict(target_forcing=d, words=count, ordinary_words=ordinary,
                ordinary_words_in_source_box=positive_box,
                denominator_counts=dict(sorted(denoms.items())), closest=closest[1])


def check_folds():
    fx = json.loads((EV / "assets/fixtures.json").read_text())
    js = json.loads((EV / "assets/joint_sources.json").read_text())
    src = [(c["word"], c["forcing"], "S") for c in js["controls"] if c["forcing"] in (59, 2741)]
    src += [(c["word"], c["forcing"], "U") for c in js["mirror_controls"]]
    src += [(fx["interior"]["word"], 5063, "I"), (js["switch_word"], 2617, "I")]
    out = []
    for word, d, kind in src:
        p = profile(word, d)
        p["forcing"] = d
        require(primitive_period(word) == 2*p["t"] and p["t"] % 2 == 1,
                "original primitive odd-half source rank")
        require(p["a"] < 2*p["t"] and len(set(p["H"])) > 1, "changing source height")
        require(all(x.denominator == 1 and x > 0 for x in p["x"]), "one positive ordinary source")
        actual_W, actual_f = fold(p, d)
        unit_W, unit_f = fold(p, 1)
        for i in range(2*p["t"]):
            j = (i+1) % (2*p["t"])
            for field, height in (("P", "ell"), ("Q", "r")):
                R, Z = int(d*p[field][i]), int(d*p[field][j]) << p["alpha"][i]
                finite_columns(R, Z, p[height][i], d)
        rec = dict(kind=kind, forcing=d, t=p["t"], a=p["a"], D=p["D"], M=p["M"],
                   alpha=p["alpha"][:p["t"]], H=p["H"][:p["t"]],
                   actual_fold=[str(x) for x in actual_W], actual_forcing=[str(x) for x in actual_f],
                   unit_fold=[str(x) for x in unit_W], unit_forcing=[str(x) for x in unit_f],
                   translations=[translation_test(p, actual_W, actual_f, k) for k in (1, d)],
                   unit_translation=translation_test(p, unit_W, unit_f, 1))
        if p["t"] <= 9:
            rec["all_corrections"] = [all_corrections(p, actual_W, actual_f, k) for k in (1, d)]
        out.append(rec)
    # Ordinary unit finite-edge counterexample to an uncorrected local fold.
    P, Q, alpha, PP, QQ = 7, 24, 1, 11, 40
    require(3*P+low(P) == (1 << alpha)*PP and 3*Q+low(Q) == (1 << alpha)*QQ,
            "ordinary unit paired edge")
    require((1 << alpha)*abs(PP-QQ)-3*abs(P-Q) == 7 != low(abs(P-Q)),
            "fold fails literal forcing on an ordinary unit edge")
    local_cases = 0
    for H in range(1, 15):
        for u in range(1, (1 << H)//3+1, 2):
            b = (1 << H)-1-3*u
            if b <= 0:
                continue
            for al in range(1, H+1):
                if b % (1 << al):
                    continue
                v = b >> al
                if (1 << al)*v == 3*u+1:
                    require(v == low(v), "a literal folded crossing has odd core one")
                    require(H % 2 == 1 and u == ((1 << (H-1))-1)//3,
                            "literal folded crossing formula")
                    local_cases += 1
    require(local_cases == 42, "complete small local fold test")
    expected = json.loads((EV / "assets/rectification_repairs.json").read_text())
    for rec in out:
        exp = next(x for x in expected["translations"] if x["forcing"] == rec["forcing"])
        for key, actual in zip(("unit_range", "source_range"), rec["translations"]):
            require([actual["lower"], actual["upper"]] == exp[key] and not actual["hits"],
                    "complete constant-translation interval")
        unit = rec["unit_translation"]
        if exp["unit_scaled_range"] is None:
            require(unit["status"] == "nonordinary folded input", "rational fold scope")
        else:
            require([unit["lower"], unit["upper"]] == exp["unit_scaled_range"] and not unit["hits"],
                    "ordinary-U unit translation exclusion")
        if "all_corrections" not in rec:
            continue
        counts = next(x for x in expected["target_counts"] if x["forcing"] == rec["forcing"])
        for results, count, in_box in zip(rec["all_corrections"],
                (counts["unit_ordinary"], counts["source_ordinary"]), (0, counts["in_box"])):
            require((results["words"], results["ordinary_words"],
                     results["ordinary_words_in_source_box"])
                    == (counts["words"], count, in_box), "complete cyclic fold correction table")
        denoms = expected["unit_denominators"].get(str(rec["forcing"]))
        if denoms is not None:
            require(rec["all_corrections"][0]["denominator_counts"]
                    == {int(k):v for k,v in denoms.items()}, "every unit correction denominator")
    return out
