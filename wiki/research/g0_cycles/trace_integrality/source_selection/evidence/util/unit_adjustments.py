"""Source-only binomial suppliers after certified sparse unit adjustments.

For alpha^K=2, exhaust constant-one polynomials with at most two other
nonzero coefficients, each +/-1. Retain precisely the dyadic units, and
test each and its inverse on the chosen source cofactor normalization.
No target words or target ranks choose a unit. Ranks only verify outputs.
"""

import itertools
import json
from pathlib import Path

from sympy import Matrix, Rational

from binomial import require, states
from cofactor_ideals import ev, mm, odd, welt
from normalizer import binomial_supplier

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE / "output"
ASSETS = HERE / "assets"
ROOT.mkdir(parents=True, exist_ok=True)


def units(K):
    one = Matrix([1]+[0]*(K-1))
    found = {tuple(one): dict(vector=list(one), origin=list(one), inverse=False)}
    count = 0
    for support in (1, 2):
        for pos in itertools.combinations(range(1, K), support):
            for signs in itertools.product((-1, 1), repeat=support):
                u = one.copy()
                for j,s in zip(pos, signs):
                    u[j] = s
                count += 1
                mat = mm(u)
                det = mat.det(method="domain-ge")
                if odd(det) != 1:
                    continue
                ui = mat.inv(method="DM")*one
                require(all(odd(x.q) == 1 for x in ui), "dyadic inverse")
                require(mat*ui == one, "unit identity")
                for z, inv in ((u, False), (ui, True)):
                    found[tuple(z)] = dict(vector=list(z), origin=list(u),
                                          inverse=inv, norm=det)
    return list(found.values()), count


def sources():
    out = []
    src = json.loads((ROOT/"cofactor_ideals.json").read_text())
    for row in src["generator_tests"]:
        e = tuple(row["e"])
        b = (2**sum(e)-3**len(e))//row["G"]
        out.append(dict(e=e, m=3, b=b, G=row["G"], J=row["J"], pi=row["pi"]))
    ctr = json.loads((ROOT/"normalizer.json").read_text())
    for row in ctr["controls"]:
        if row["status"] != "generator found":
            continue
        e = tuple(row["e"])
        beta = Matrix([Rational(x) for x in row["beta"]])
        pi = mm(beta).inv(method="DM")*welt(e)
        out.append(dict(e=e, m=row["m"], b=row["b"], G=row["G"],
                        J=row["J"], pi=list(pi)))
    return out


def run():
    cache, out = {}, []
    for source in sources():
        e, m, b, G = tuple(source["e"]), source["m"], source["b"], source["G"]
        K,A = len(e),sum(e)
        if K not in cache:
            cache[K] = units(K)
            print("units",K,"candidates",cache[K][1],"adjustments",len(cache[K][0]),flush=True)
        variants, tested = cache[K]
        pi = Matrix([Rational(x) for x in source["pi"]])
        ai = pow(A,-1,K)
        residue = pow(2,(1-A*ai)//K,G)*pow(m,ai,G) % G
        hits, total_trials, total_images = {}, 0, 0
        for variant in variants:
            u = Matrix(variant["vector"])
            adjusted = mm(u)*pi
            require(ev(adjusted,residue,G) == 0,"selected ideal after unit")
            rec = binomial_supplier(e, adjusted, m, b)
            total_trials += rec["trials"]
            total_images += rec["images"]
            for hit in rec["descents"]:
                v = tuple(hit["v"])
                key = min(v[j:]+v[:j] for j in range(K))
                if key not in hits:
                    hits[key] = dict(**hit, unit=variant,
                                     adjusted_pi=list(adjusted))
        ans = dict(**source, unit_candidates=tested, adjustments=len(variants),
                   trials=total_trials, images=total_images, descents=list(hits.values()))
        out.append(ans)
        (ROOT/"unit_adjustments.json").write_text(json.dumps(out,indent=2,default=str)+"\n")
        print("source",K,m,b,"J",source["J"],"trials",total_trials,
              "images",total_images,"descents",len(hits),flush=True)
    # Exact proof identity for the natural positive unit inverse.
    for K in cache:
        s = Matrix.ones(K,1)
        alpha_minus_one = Matrix([-1,1]+[0]*(K-2))
        require(mm(s)*alpha_minus_one == Matrix([1]+[0]*(K-1)),"smoothing unit")
    print("complete",len(out),flush=True)


if __name__ == "__main__":
    run()
