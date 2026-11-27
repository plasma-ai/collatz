"""HNF/LLL first test for the nine retained coprime two-letter sources.

Construct J=(W_e)/(G,alpha-a) as an exact dyadically saturated integer
lattice, then search its reduced basis for a generator. This is a bounded
generator search, not a principality decision. Every successful generator
is checked by norm, exact division and the selected quotient.
"""

import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path

from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form

from binomial import compositions, rho, require, states

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE / "output"
ASSETS = HERE / "assets"
ROOT.mkdir(parents=True, exist_ok=True)


def odd(n):
    n = abs(int(n))
    while n and n % 2 == 0:
        n //= 2
    return n


def welt(e):
    K, A, s = len(e), sum(e), 0
    c = [F(0)] * K
    for i, x in enumerate(e):
        n = K * s - A * i
        c[n % K] += F(2) ** (n // K)
        s += x
    return Matrix(c)


def mm(c):
    K = len(c)
    return Matrix(K, K, lambda i, j: c[(i-j) % K] * (2 if i < j else 1))


def alpha_residue(K, A, G):
    w = pow(A, -1, K)
    u = (1-A*w)//K
    return pow(2, u, G)*pow(3, w, G) % G


def ev(c, a, G):
    return sum(int(x.p)*pow(int(x.q), -1, G)*pow(a, i, G)
               for i, x in enumerate(c)) % G


def null_mod2(M):
    K = M.rows
    a = [[int(M[i,j]) % 2 for j in range(K)] for i in range(K)]
    pivots = []
    for c in range(K):
        j = next((i for i in range(len(pivots), K) if a[i][c]), None)
        if j is None:
            continue
        r = len(pivots)
        a[r], a[j] = a[j], a[r]
        for i in range(K):
            if i != r and a[i][c]:
                a[i] = [x ^ y for x,y in zip(a[i], a[r])]
        pivots.append(c)
    free = next(c for c in range(K) if c not in pivots)
    v = [0]*K
    v[free] = 1
    for r,c in enumerate(pivots):
        v[c] = a[r][free]
    return Matrix(v)


def saturated_lattice(W, G, a):
    K = len(W)
    denominator = math.lcm(*(int(x.q) for x in W))
    V = W * denominator
    M = mm(V)
    # Reduce the annihilator modulo G before multiplying: adding G times
    # an integral vector changes the extra generator by a column of M.
    delta = Matrix([pow(a, K - 1 - i, G) for i in range(K)])
    extra = M*delta/G
    require(all(x.q == 1 for x in extra), "integral inverse-ideal generator")
    index = abs(int(M.det(method="domain-ge"))) // G
    H = hermite_normal_form(M.row_join(extra).applyfunc(int), D=index)
    divisions = 0
    while index % 2 == 0:
        half = H * null_mod2(H) / 2
        require(all(x.q == 1 for x in half), "saturation")
        index //= 2
        H = hermite_normal_form(H.row_join(half).applyfunc(int), D=index)
        divisions += 1
    require(int(H.det(method="domain-ge")) == index, "saturated ideal index")
    return H, divisions


def canonical(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def lower_targets(e, G):
    K, A = len(e), sum(e)
    D = 2**A-3**K
    M = max(abs(x) for x in states(e, 3, 1))
    out = []
    for v in compositions(A, K):
        if canonical(v) != v or int(rho(v)) % G:
            continue
        if max(abs(x) for x in states(v, 3, 1)) < M:
            out.append(v)
    return out


def search_generator(W, G, a, H):
    Jnorm = int(H.det())
    B = H.T.lll().T
    K = len(W)
    tried = 0
    best = None
    # Sparse in the LLL basis, not in the power basis.
    for size in (1, 2, 3):
        for pos in itertools.combinations(range(K), size):
            for cs in itertools.product((-1, 1), repeat=size):
                if cs[0] < 0:
                    continue
                beta = sum((c * B[:,j] for j,c in zip(pos,cs)), Matrix.zeros(K,1))
                tried += 1
                n = abs(int(mm(beta).det()))
                if odd(n) != Jnorm:
                    continue
                pi = mm(beta).inv()*W
                require(all(odd(x.q) == 1 for x in pi), "generator division")
                require(ev(pi, a, G) == 0, "selected ideal")
                best = beta
                return best, pi, tried
    return best, None, tried


def dyadic_counterexample():
    e = (1,1,2,2,2,1,2,1,2,2,2)
    G = 11
    targets = lower_targets(e, G)
    require(len(targets) == 1, "retained J=1 target count")
    v = targets[0]
    gamma = mm(welt(e)).inv()*welt(v)
    require(all(odd(x.q) == 1 for x in gamma), "dyadic counterexample")
    D = 2**sum(e)-3**len(e)
    x, y = states(e, 3, D//G), states(v, 3, D//G)
    require(all(xi.denominator == 1 for xi in x+y), "literal controls")
    return dict(e=e, v=v, G=G, D=D, b=D//G, x=x, y=y,
                gamma=list(gamma), support=sum(bool(x) for x in gamma))


def run():
    data = json.loads((ASSETS / "cofactor_inputs.json").read_text())
    results = []
    for row in data:
        e, G, J = tuple(row["e"]), row["G"], row["J"]
        K, A = len(e), sum(e)
        W = welt(e)
        a = alpha_residue(K, A, G)
        H, halvings = saturated_lattice(W, G, a)
        require(int(H.det()) == J, "ideal index")
        beta, pi, tried = search_generator(W, G, a, H)
        rec = dict(e=e, G=G, J=J, halvings=halvings, tried=tried, beta=None,
                   target_supports=[])
        if beta is not None:
            rec["beta"] = list(beta)
            rec["pi"] = list(pi)
            inv = mm(pi).inv()
            targets = lower_targets(e,G)
            require(len(targets) == row["n_lower"], "target census scope")
            for v in targets:
                gamma = inv*welt(v)
                require(all(odd(x.q) == 1 for x in gamma), "target dyadic quotient")
                rec["target_supports"].append(dict(v=v, support=sum(bool(x) for x in gamma),
                                                   gamma=list(gamma)))
        results.append(rec)
        print({k:v for k,v in rec.items() if k not in ("pi", "target_supports")}, flush=True)
    out = dict(generator_tests=results, dyadic_counterexample=dyadic_counterexample())
    (ROOT / "cofactor_ideals.json").write_text(json.dumps(out, indent=2, default=str)+"\n")
    print("dyadic counterexample", out["dyadic_counterexample"], flush=True)


if __name__ == "__main__":
    run()
