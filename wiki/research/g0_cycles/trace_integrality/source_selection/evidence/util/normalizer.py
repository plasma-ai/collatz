"""Source-only binomial decoding after a cofactor-ideal normalization.

No admitted targets are read or enumerated to choose multipliers. For each
shift, two coordinate equations determine a,b; the free coordinate ranges
over every value allowed by positive letters. Exact power-of-two, literal
closure and original-rank tests decide the resulting image.
"""

import itertools
import json
import math
from pathlib import Path

from sympy import Matrix, Rational

from binomial import require, rho, states
from cofactor_ideals import ev, mm, odd, saturated_lattice, welt

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE / "output"
ASSETS = HERE / "assets"
ROOT.mkdir(parents=True, exist_ok=True)


def period(e):
    return next(p for p in range(1, len(e)+1)
                if len(e) % p == 0 and e[:p]*(len(e)//p) == e)


def exact_power(x):
    if x <= 0:
        return None
    n,d = int(x.p),int(x.q)
    if n & (n-1) or d & (d-1):
        return None
    return n.bit_length()-d.bit_length()


def decode(c, K, A):
    z = [exact_power(x) for x in c]
    if any(x is None for x in z) or z[0] != 0:
        return None
    S = [z[(-A*i) % K]+(A*i+K-1)//K for i in range(K)] + [A]
    e = tuple(S[i+1]-S[i] for i in range(K))
    if min(e) < 1:
        return None
    require(welt(e) == c, "exact prefix decode")
    return e


def binomial_supplier(e, pi, m, b):
    K,A = len(e),sum(e)
    require(math.gcd(K,A) == 1, "coprime coordinate solver")
    target_ranks, images, count = {}, {}, 0
    source_rank = (period(e), max(abs(x) for x in states(e,m,b)))
    ai = pow(A,-1,K)
    M = mm(pi)
    for sigma in range(1,K):
        q = M[:,sigma]
        j = next((j for j in range(1,K) if pi[0]*q[j]-pi[j]*q[0]), None)
        if j is None:
            continue
        det = pi[0]*q[j]-pi[j]*q[0]
        i = (-j*ai) % K
        for S in range(i, A-K+i+1):
            z = S-(A*i+K-1)//K
            val = Rational(2)**z
            a = (q[j]-q[0]*val)/det
            bcoef = (pi[0]*val-pi[j])/det
            if odd(a.q) != 1 or odd(bcoef.q) != 1:
                continue
            count += 1
            c = a*pi+bcoef*q
            v = decode(c,K,A)
            if v is None:
                continue
            y = states(v,m,b)
            require(all(x.denominator == 1 for x in y), "literal integral image")
            require(all(m*y[j]+b == 2**v[j]*y[(j+1)%K] for j in range(K)),
                    "complete literal rows")
            canonical = min(v[j:]+v[:j] for j in range(K))
            rank = (period(v),max(abs(x) for x in y))
            images[canonical] = dict(v=v, sigma=sigma, a=a, b=bcoef,
                                     rank=rank, y=y)
            if rank < source_rank and period(v) > 1:
                target_ranks[canonical] = images[canonical]
    return dict(e=e, source_rank=source_rank, trials=count,
                images=len(images), descents=list(target_ranks.values()))


def generator_for_control(e,m,b):
    K,A = len(e),sum(e)
    D = 2**A-m**K
    G = abs(D//b)
    require(D % b == 0, "minimal forcing expected")
    w = pow(A,-1,K)
    u = (1-A*w)//K
    a = pow(2,u,G)*pow(m,w,G) % G
    W = welt(e)
    require(ev(W,a,G) == 0,"source selected ideal")
    H,halvings = saturated_lattice(W,G,a)
    Jnorm = int(H.det(method="domain-ge"))
    print("ideal built",K,"norm bits",Jnorm.bit_length(),flush=True)
    B = H.T.lll().T
    tested = 0
    for size in (1,2):
        for pos in itertools.combinations(range(K),size):
            for signs in itertools.product((-1,1),repeat=size):
                if signs[0] < 0:
                    continue
                if tested >= 80:
                    return None,dict(G=G,J=Jnorm,tested=tested,status="bounded search unresolved")
                beta = sum((s*B[:,j] for s,j in zip(signs,pos)),Matrix.zeros(K,1))
                tested += 1
                if odd(mm(beta).det(method="domain-ge")) != Jnorm:
                    continue
                pi = mm(beta).inv(method="DM")*W
                require(all(odd(x.q)==1 for x in pi),"dyadic quotient")
                require(ev(pi,a,G)==0,"selected normalized element")
                return pi,dict(G=G,J=Jnorm,beta=list(beta),tested=tested,status="generator found")
    return None,dict(G=G,J=Jnorm,tested=tested,status="bounded search unresolved")


def run():
    data = json.loads((ROOT/"cofactor_ideals.json").read_text())
    rows = []
    for row in data["generator_tests"]:
        e = tuple(row["e"])
        b = (2**sum(e)-3**len(e))//row["G"]
        pi = Matrix([Rational(x) for x in row["pi"]])
        rec = binomial_supplier(e,pi,3,b)
        rec.update(G=row["G"],J=row["J"],b=b)
        rows.append(rec)
        print("supplier", e, "J",row["J"],"descents",len(rec["descents"]),flush=True)
    controls = [((1,2),3,-1), ((1,1,1,2,1,1,4),3,-1),
                ((1,4),5,1),((1,3,3),5,1),((1,1,5),5,1)]
    least = json.loads((HERE.parents[1] / "ordinary_cofactor/evidence/assets/least_sources.json").read_text())
    controls += [(tuple(x["word"]),3,x["b"]) for x in least]
    cr = []
    def save():
        (ROOT/"normalizer.json").write_text(json.dumps(
            dict(sources=rows,controls=cr),indent=2,default=str)+"\n")
    save()
    for e,m,b in controls:
        print("starting control",len(e),m,b,flush=True)
        pi,rec = generator_for_control(e,m,b)
        rec.update(e=e,m=m,b=b)
        if pi is not None:
            rec["supplier"] = binomial_supplier(e,pi,m,b)
        cr.append(rec)
        save()
        print("control",len(e),m,b,rec["status"],
              len(rec.get("supplier",{}).get("descents",[])),flush=True)
    save()


if __name__ == "__main__":
    run()
