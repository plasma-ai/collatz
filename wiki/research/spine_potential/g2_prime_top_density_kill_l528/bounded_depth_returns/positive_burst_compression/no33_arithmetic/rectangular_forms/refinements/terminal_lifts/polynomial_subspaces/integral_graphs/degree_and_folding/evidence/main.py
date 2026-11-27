"""Exact evidence for degree costs and Gaussian residuals.

Run with the repository's uv run --no-sync python. Uses Python exact integers,
single-threaded python-flint, and tools.Checker. All inputs resolve beside this
file; writes no files. Default checks every retained certificate, recomputes
constant and uniform folded constructions, and replays saturated coefficient
kernels at n=6,9. Expected runtime below five minutes, memory below 4 GiB.
--quick omits only the largest formula orders, retaining every stored input.
Checks survive python -O. Finite tests prove no cofinal selector or L528.
"""
import gzip
import itertools
import json
import sys
from pathlib import Path

import flint
from tools import Checker, evidence_parser
from util.coefficient_kernel import coefficient_basis
from util.polynomials import (
    P, Y, basis, det, det2, eval_scaled, exponents, frame, lead, p2,
    popov_bits, qbinom, require, uniform, val, words,
)

flint.ctx.threads = 1
sys.set_int_max_str_digits(0)
sys.stdout.reconfigure(line_buffering=True)
ASSETS = Path(__file__).resolve().parent / "assets"


def load(name):
    return json.loads(gzip.decompress((ASSETS / (name + ".json.gz")).read_bytes()))


def matrix(n, bits, columns):
    ee = exponents(bits, n)
    return [[Y**ee[i-k+2*n-1] for k in columns] for i in range(1, n+1)]


def matmul(a, b):
    return [[sum((x*y for x,y in zip(row,col)), P()) for col in zip(*b)] for row in a]


def norm(a):
    return max(sum(abs(int(v)) for v in p) for row in a for p in row)


def degree(a):
    return max(int(p.degree()) for row in a for p in row)


def terminal(n, name):
    word = words(20*n+10)[name]
    M = 18*n
    c0 = n-(n+1)//2+1
    c = c0 + int(word[M-c0:M+2-c0] == [1,0])
    return c, word[M+1-2*n:M+n]


def odd_input(d):
    n,L,c = d["n"],d["L"],d["c"]
    columns = list(range(c,2*n+1))
    require(d["columns"] == columns, "entire adjacent terminal support")
    c1,bits = terminal(n,d["name"])
    require(c == c1 and bits == d["bits"], "one specified global word")
    R = [P(p) for p in d["R"]]
    require(len(R) == len(columns), "coordinate count")
    require(max(p.degree() for p in R) <= L, "full reconstructed degree")
    A = matrix(n,bits,columns)
    require(all(not sum((a*b for a,b in zip(row,R)),P()) for row in A),
            "all original polynomial rows")
    require(int(R[n][0]) % 2 == 1, "specified odd coordinate")
    H = max(abs(int(x)) for p in R[n:] for x in p)
    require(H == d["free_height"], "actual free height")
    r = [eval_scaled(p,L) for p in R]
    price = 576*72**L*H
    require(max(map(abs,r)) <= price < 9**(n*n+1)*2**(16*n*n),
            "complete reconstruction and specialization price")
    require(r[n] % 2 == 1, "evaluated odd character")
    return {"n": n, "word": d["name"], "L": L, "free_height": H}


def constant(n):
    c = n//2+1
    cols = list(range(c,2*n+1))
    R = [(-1)**j*Y**(c*(n-j))*qbinom(n,j) for j in range(n+1)]
    R += [P()]*(len(cols)-len(R))
    require(all(not sum((p*Y**((i-k)*(i-k-1)//2) for k,p in zip(cols,R)),P())
                for i in range(1,n+1)), "Gaussian kernel relation")
    require(int(R[n][0]) % 2 and max(abs(int(x)) for p in R[n:] for x in p) == 1,
            "odd free height one")
    D = (n+c)**2//4
    require(max(p.degree() for p in R) == D, "exact degree")
    common = Y**(n*c*(c-1)//2)
    for a in range(1,n):
        common *= (1-Y**a)**(n-a)
    first = det([[Y**((i-k)*(i-k-1)//2) for k in cols[:n]] for i in range(1,n+1)])
    last = det([[Y**((i-k)*(i-k-1)//2) for k in range(n+1,2*n+1)] for i in range(1,n+1)])
    require(first == common or first == -common, "exact first consecutive minor")
    SQ_lower = int(last.degree()-common.degree())
    require(SQ_lower == n*(n*(n+1)-c*(c-1))//2, "Pluecker lower bound")
    scalar_lower = SQ_lower-(n-c)*D
    require(scalar_lower > 5*n*n//2, "scalar surrogate counterexample")
    require(576*72**D < 9**(n*n+1)*2**(16*n*n), "counterexample still has paid input")
    return {"n": n, "odd_degree": D, "scalar_lower": scalar_lower, "cap": 5*n*n//2}


def coordinates(rows, K, pivot):
    """Coordinates in a square nonsingular free-coordinate minor over F_2[Y]."""
    N = [row[pivot:] for row in K]
    denominator = det2(N)
    require(bool(denominator), "free coordinate minor")
    out = []
    for row in rows:
        cr = []
        for j in range(len(K)):
            B = [p[:] for p in N]
            B[j] = row[pivot:]
            q,rem = divmod(det2(B),denominator)
            require(not rem, "integral polynomial module coordinates")
            cr.append(q)
        require(all(row[k] == sum((cr[j]*K[j][k] for j in range(len(K))),p2(0))
                    for k in range(len(row))), "module reconstruction")
        out.append(cr)
    return out


def torsion(n,L):
    d = load(f"torsion_alternating_{n}")
    core = load(f"height_core_alternating_{n}_{L}")
    saved_mod2 = load(f"height_mod2_alternating_{n}_{L}")
    c,bits = terminal(n,"alternating")
    require(d["bits"] == bits == core["bits"] == saved_mod2["bits"], "fixed alternating bits")
    cols = list(range(c,2*n+1))
    require(d["columns"] == cols == core["columns"], "terminal columns")
    A = matrix(n,bits,cols)
    g,maximum = P(),-1
    for subset in itertools.combinations(range(len(cols)),n):
        minor = det([[row[k] for k in subset] for row in A])
        g = g.gcd(minor)
        maximum = max(maximum,int(minor.degree()))
    SQ = maximum-int(g.degree())
    K = basis(n,exponents(bits,n),cols,2)
    d2 = sorted(lead(row)[0] for row in K)
    S2,tau = sum(d2),SQ-sum(d2)
    require(SQ == d["SQ"] and d2 == d["d2"] and tau == d["tau"], "exact index and torsion length")
    require(L >= max(d2)+tau, "proved global-generation degree used")
    lifted = coefficient_basis(core)
    E = [[p2(a) for a in row] for row in popov_bits(lifted)]
    require(len(E) == len(K), "full integral reduction rank")
    # Both retained bases must be the same integral-reduction module, not just
    # rational-function bases of the same rank.
    retained_E = [[flint.nmod_poly(p,2) for p in row] for row in d["E"]]
    saved_E = [[p2(a) for a in row] for row in popov_bits(saved_mod2["mod2_basis"])]
    for other in (retained_E,saved_E):
        transform = coordinates(other,E,n)
        require(det2(transform) == p2(1), "same F_2[Y] integral-reduction module")
    retained_K = [[flint.nmod_poly(p,2) for p in row] for row in d["K"]]
    require(det2(coordinates(retained_K,K,n)) == p2(1), "complete retained binary kernel")
    C = coordinates(E,K,n)
    SE = sum(lead(row)[0] for row in E)
    infinity = SQ-SE
    determinant = det2(C)
    r = len(C)
    lower = p2(0)
    for i in range(r):
        for j in range(r):
            lower = lower.gcd(det2([[C[a][b] for b in range(r) if b != j]
                                   for a in range(r) if a != i]))
    ann,rem = divmod(determinant,lower)
    require(not rem and int(determinant.degree()) == SE-S2, "quotient Smith invariant degree")
    require(list(map(int,ann)) == d["annihilator_affine"] and infinity == d["tau_infinity"] == 0,
            "annihilator and infinity contribution")
    require(max(d2)+int(ann.degree()) == d["annihilator_bound"], "annihilator-sensitive bound")
    return {"n": n, "SQ": SQ, "S2": S2, "annihilator_degree": int(ann.degree()),
            "lift_degree_bound": d["annihilator_bound"]}


def folded(n):
    result,R = uniform(n)
    if n <= 18:
        d = load(f"uniform_folded_{n}")
        require(R == [P(p) for p in d["R"]], "literal retained uniform input")
        require(all(result[k] == d[k] for k in result), "uniform input summaries")
    return result


def balanced(n,name):
    d = load(f"balanced_fold_{name}_{n}")
    t = n//2
    c,bits = terminal(n,name)
    word = words(20*n+10)[name]
    require(all(word[2*j]+word[2*j+1] == 1 for j in range(len(word)//2)), "balanced pairs")
    ee = exponents(bits,n)
    M = 18*n
    require(all(ee[h+2*n-1] == h*h//2+(word[M+2*(h//2)] if h%2 else 0)
                for h in range(1-2*n,n+1)), "exact parity exponent identity")
    cols = list(range(c,2*n+1))
    A = matrix(n,bits,cols)
    erows,orows = list(range(1,n,2)),list(range(0,n,2))
    pivots = [j for j,k in enumerate(cols) if k%2 == 0][:t]
    free = [j for j in range(len(cols)) if j not in pivots]
    require([cols[j] for j in pivots] == d["pivot_columns"] and n in free, "pivots and required free coordinate")
    B = [[A[i][j] for j in pivots] for i in erows]
    C = [[A[i][j] for j in free] for i in erows]
    J = [[A[i][j] for j in pivots] for i in orows]
    G = [[A[i][j] for j in free] for i in orows]
    D = P(d["D"])
    cyclo = P([1])
    for j in range(1,t):
        cyclo *= 1-Y**(4*j)
    require(D == Y**d["K"]*cyclo and D.degree() == d["D_degree"], "full reconstruction denominator")
    U = [[P(p) for p in row] for row in d["U"]]
    BU = matmul(B,U)
    require(all(BU[i][j] == (D if i == j else 0) for i in range(t) for j in range(t)),
            "exact inverse identity")
    require(min(val(p) for row in U for p in row if p) == 0 or d["K"] == 0,
            "least monomial pole-clearing exponent")
    require(degree(U) == d["inverse_degree"] and norm(U) == d["inverse_l1"] <= 2**(2*t-2),
            "inverse degree and coefficient price")
    UC = matmul(U,C)
    JUC = matmul(J,UC)
    S = [[D*x-y for x,y in zip(a,b)] for a,b in zip(G,JUC)]
    require(S == [[P(p) for p in row] for row in d["S"]], "exact Schur residual")
    require(degree(S) == d["residual_degree"] and norm(S) == d["residual_l1"] <= 2**(t-1)+t*t*2**(2*t-2),
            "raw residual price")
    normalized = []
    for row in S:
        g = P()
        for p in row:
            g = g.gcd(p)
        require(bool(g), "nonzero residual row")
        normalized.append([p//g for p in row])
    require(normalized == [[P(p) for p in row] for row in d["normalized"]], "exact row-content division")
    require(degree(normalized) == d["normalized_degree"] and norm(normalized) == d["normalized_l1"],
            "normalized residual prices")
    cr = d["cross_ratio"]
    i,j = cr["rows"]
    a,b = cr["cols"]
    num,den = S[i][a]*S[j][b],S[i][b]*S[j][a]
    g = num.gcd(den)
    num,den = num//g,den//g
    require(num == P(cr["numerator"]) and den == P(cr["denominator"]), "reduced cross ratio")
    require(num.degree() != val(num) or den.degree() != val(den), "monomial-scaling obstruction")
    W = frame(n)
    oldcols = list(range(t+1,2*n+1))
    require(all(not sum((p*Y**((i-k)**2//2) for p,k in zip(row,oldcols)),P())
                for row in W for i in range(1,n+1)), "cardinal alternating kernel")
    prime,point = d["rank_prime"],d["rank_point"]
    def evaluate(p):
        out = 0
        for a in reversed(p):
            out = (out*point+int(a)) % prime
        return out
    actual = [[pow(point,ee[i-k+2*n-1],prime) for k in oldcols] for i in range(1,n+1)]
    residual = [[sum(a*evaluate(b) for a,b in zip(row,v)) % prime for v in W] for row in actual]
    require(residual == d["rank_matrix"] and flint.nmod_mat(residual,prime).rank() == t,
            "unchanged-frame intersection is zero")
    if name == "tm" and n == 6:
        witness = load("input_tm_6_60")
        R = [P(p) for p in witness["R"]]
        f = [[R[j]] for j in free]
        require(all(not row[0] for row in matmul(S,f)), "projected paid odd input solves residual")
        numer = matmul(UC,f)
        require(all(numer[i][0] == -D*R[j] for i,j in enumerate(pivots)), "every reconstruction divisibility")
        require(not all(not R[j]%D for j in free) and int(R[n][0])%2,
                "nontrivial congruence with odd character")
    return {"n": n, "word": name, "D_degree": int(D.degree()), "raw_degree": degree(S),
            "primitive_degree": degree(normalized), "unchanged_frame_rank": t}


def other_periodic(name):
    d = load(name)
    n,c,L = d["n"],d["c"],d["L"]
    R = [P(p) for p in d["R"]]
    cols = list(range(c,c+len(R)))
    require(all(not sum((p*Y**((i-k)**2//2) for p,k in zip(R,cols)),P())
                for i in range(1,n+1)), "retained periodic rows")
    require(max(p.degree() for p in R) == L and int(R[n][0]) % 2, "degree and odd character")
    Hf = max(abs(int(x)) for p in R[n:] for x in p)
    require(576*72**L*Hf < 9**(n*n+1)*2**(16*n*n), "full retained graph price")
    if n == 30:
        g = P()
        for p in R:
            g = g.gcd(p)
        require(g == 1 and L == 2746 > 5*n*n//2, "primitive adjacent degree-cap failure")
    else:
        require(L == 32 and Hf == 3, "small targeted odd repair")
    return {"n": n, "degree": L, "free_height": Hf}


def controls():
    def affine(word,m=3,sign=1):
        a,b,k = 1,1,0
        for bit in word:
            if bit == "1":
                a,k = m*a,m*k+sign*b
            b *= 2
        return a,b,k
    families = [
        (["1101110","1110110"],243,128,[287,251],3),
        (["110","101"],9,8,[5,7],3),
        (["11110111000","11110110100"],2187,2048,[2363,2491],4),
    ]
    for blocks,a,b,offsets,depth in families:
        require([affine(w) for w in blocks] == [(a,b,k) for k in offsets], "exact block affine maps")
        require(a > b and max(len(run) for u in blocks for v in blocks for run in (u+v).split("0")) == depth,
                "growth factor and junction odd-run bound")
    for m,sign,cycle in [(3,-1,[1]),(3,-1,[5,7,10]),(3,-1,[17,25,37,55,82,41,61,91,136,68,34]),
                         (5,1,[1,3,8,4,2]),(5,1,[13,33,83,208,104,52,26])]:
        for i,x in enumerate(cycle):
            require(((m*x+sign)//2 if x%2 else x//2) == cycle[(i+1)%len(cycle)], "native control cycle")
        word = "".join(str(x%2) for x in cycle)
        a,b,k = affine(word,m,sign)
        require((b-a)*cycle[0] == k, "control affine identity")
    require(3**200 < 2**317 and 5**328 > 2**540, "multiplier-specific leading price")
    return {"positive_block_families": len(families), "native_control_cycles": 5}


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    expected = {
        *(f"input_{name}_{n}_{L}.json.gz" for name,n,L in [
            ("tm",6,60),("tm",9,120),("tm",12,170),("alternating",6,45),("alternating",9,110)]),
        *(f"{kind}_alternating_{n}{suffix}.json.gz" for n,L in [(6,45),(9,110)]
          for kind,suffix in [("torsion",""),("height_core",f"_{L}"),("height_mod2",f"_{L}")]),
        *(f"balanced_fold_{name}_{n}.json.gz" for name in ("tm","p1010010101") for n in (6,18)),
        "uniform_folded_6.json.gz","uniform_folded_18.json.gz",
        "period2_saturated_6.json.gz","period2_adjacent_30.json.gz",
    }
    checker.check("complete retained input coverage", {p.name for p in ASSETS.iterdir()} == expected)
    def check(name, operation):
        try:
            result = operation()
            checker.check(name,True)
            if result is not None:
                print("    "+json.dumps(result))
        except Exception as exc:
            checker.check(name,False,str(exc))
    check("block costs and native controls",controls)
    for n in ((24,) if args.quick else (24,30)):
        check(f"constant-word scalar refutation n={n}",lambda n=n: constant(n))
    for name,n,L in [("tm",6,60),("tm",9,120),("tm",12,170),("alternating",6,45),("alternating",9,110)]:
        check(f"actual {name} odd input n={n}",lambda name=name,n=n,L=L: odd_input(load(f"input_{name}_{n}_{L}")))
    for n,L in [(6,45),(9,110)]:
        check(f"exact integral torsion including infinity n={n}",lambda n=n,L=L: torsion(n,L))
    for n in ((6,18) if args.quick else (6,18,30)):
        check(f"literal uniform folded product n={n}",lambda n=n: folded(n))
    for n in (6,18):
        for name in ("tm","p1010010101"):
            check(f"balanced-pair residual {name} n={n}",lambda n=n,name=name: balanced(n,name))
    for name in ("period2_saturated_6","period2_adjacent_30"):
        check(name,lambda name=name: other_periodic(name))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
