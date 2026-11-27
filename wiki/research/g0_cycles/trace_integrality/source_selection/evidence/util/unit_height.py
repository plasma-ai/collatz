"""Choose a unit power by an exact global height minimum on its integer ray.

H(c)=sum c_i^2*alpha^(2i) for the positive alpha with alpha^K=2.
Its embedding formula makes H(U^n*pi) strictly convex and coercive for
each nonconstant integral norm-one unit U. No target participates in the
choice of n. All comparisons use a rational isolating interval for alpha.
"""

import json
from fractions import Fraction
from pathlib import Path

from sympy import Matrix, Rational

from binomial import require
from cofactor_ideals import mm
from normalizer import binomial_supplier
from unit_adjustments import sources, units

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE / "output"
ASSETS = HERE / "assets"
ROOT.mkdir(parents=True, exist_ok=True)


def height(c):
    K = len(c)
    out = [Rational(0)]*K
    for i, x in enumerate(c):
        out[2*i % K] += x*x*2**(2*i//K)
    return out


class ExactSign:
    def __init__(self, K):
        self.K = K
        self.lo, self.hi = Fraction(1), Fraction(2)
        for _ in range(32):
            self.refine()

    def refine(self):
        mid = (self.lo+self.hi)/2
        if mid**self.K < 2:
            self.lo = mid
        else:
            self.hi = mid

    def __call__(self, c):
        if not any(c):
            return 0
        c = [Fraction(int(x.p),int(x.q)) for x in c]
        while True:
            low,high = Fraction(0),Fraction(0)
            for a in reversed(c):
                products = [low*self.lo,low*self.hi,high*self.lo,high*self.hi]
                low,high = min(products)+a,max(products)+a
            if low > 0:
                return 1
            if high < 0:
                return -1
            for _ in range(16):
                self.refine()


def subtract(a,b):
    return [x-y for x,y in zip(a,b)]


def minimize(pi,u,sign):
    U = mm(u)
    require(abs(U.det(method="domain-ge")) == 1,"integral norm-one unit")
    Ui = U.inv(method="DM")
    current = pi
    n = 0
    hc = height(current)
    right, left = U*current, Ui*current
    dr = sign(subtract(height(right),hc))
    dl = sign(subtract(height(left),hc))
    require(dr >= 0 or dl >= 0,"discrete strict convexity")
    if dr < 0:
        direction, transform = 1,U
    elif dl < 0:
        direction, transform = -1,Ui
    else:
        return current,n,(dl,dr)
    for _ in range(512):
        nxt = transform*current
        hn = height(nxt)
        if sign(subtract(hn,hc)) >= 0:
            dl = sign(subtract(height(Ui*current),hc))
            dr = sign(subtract(height(U*current),hc))
            require(dl >= 0 and dr >= 0,"global discrete minimum certificate")
            return current,n,(dl,dr)
        current,hc = nxt,hn
        n += direction
    raise RuntimeError("height ray search exceeded the computational guard")


def run():
    cache,signs,out = {},{},[]
    for source in sources():
        e,m,b = tuple(source["e"]),source["m"],source["b"]
        K = len(e)
        if K not in cache:
            variants,_ = units(K)
            # One orientation of each ray; inverses have the same minimum.
            unique = {tuple(row["origin"]) for row in variants
                      if any(row["origin"][1:])}
            cache[K] = [Matrix(u) for u in sorted(unique)]
            signs[K] = ExactSign(K)
        pi = Matrix([Rational(x) for x in source["pi"]])
        records = []
        for u in cache[K]:
            adjusted,n,neighbors = minimize(pi,u,signs[K])
            supplied = binomial_supplier(e,adjusted,m,b)
            records.append(dict(unit=list(u),power=n,neighbor_signs=neighbors,
                                pi=list(adjusted),height_polynomial=height(adjusted),
                                supplier=supplied))
        ans = dict(**source,rays=records)
        out.append(ans)
        (ROOT/"unit_height.json").write_text(json.dumps(out,indent=2,default=str)+"\n")
        print("height",K,m,b,"J",source["J"],"powers",[x["power"] for x in records],
              "descents",[len(x["supplier"]["descents"]) for x in records],flush=True)
    # The explicit quadratic factor has norm 1 on every tested odd degree.
    norms=[]
    for K in range(3,26,2):
        r=(K+1)//2
        epsilon=1 if K%8 in (3,5) else -1
        u=Matrix([1,1]+[0]*(K-2))
        u[r]+=epsilon
        det=mm(u).det(method="domain-ge")
        require(det==1,"quadratic unit family")
        norms.append(dict(K=K,epsilon=epsilon,norm=det))
    (ROOT/"quadratic_units.json").write_text(json.dumps(norms,indent=2,default=str)+"\n")
    print("complete",len(out),"quadratic units",len(norms),flush=True)


if __name__ == "__main__":
    run()
