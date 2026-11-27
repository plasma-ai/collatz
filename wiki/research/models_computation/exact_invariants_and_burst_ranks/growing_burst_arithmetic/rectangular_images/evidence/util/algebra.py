"""Finite exact checks of determinant identities, guards and native controls."""
import random
from fractions import Fraction as F
from math import gcd, lcm
from flint import fmpq, fmpq_mat, ctx
from .filters import qdet, make_fields, FILTERS
from .native import setup, words, v2, min_assignment, require, actual, source
ctx.threads = 1

def matrix(seq, r, start=0):
    return [[seq[start + i + j] for j in range(r)] for i in range(r)]

def tail_and_factor_checks():
    count = 0
    for period in ([2], [3], [2, 3], [2, 2, 3], [3, 2, 3, 2]):
        w = [(period[j % len(period)], 1) for j in range(42)]
        a, K, Qs, _, T = setup(w)
        q = [F(x, 3 ** K[T]) for x in Qs]
        p = len(period)
        ratio = F(2 ** (sum(period) + p), 3 ** sum(period))
        sigma = q[p] / (1 - ratio)
        tails = [sigma - z for z in q]
        du = [q[j + 2] - 2 * q[j + 1] + q[j] for j in range(len(q) - 2)]
        for r in range(1, 9):
            slope = qdet(matrix(du, r - 1))
            B = qdet(matrix(q, r))
            require(B == slope * sigma + (-1) ** r * qdet(matrix(tails, r)), "tail formula")
            count += 1
    for seed in range(12):
        w = words("balanced_blocks", 42, seed)
        source(w)
        fields = make_fields(w, FILTERS["pair"])
        qf = fields[2]
        for X in (F(0), F(1), F(17, 11)):
            f = [-115 * X + z for z in qf]
            g = f[::2]
            require(all(f[2 * j + 1] == f[2 * j + 2] for j in range((len(f)-2)//2)), "paired filter equality")
            for r in range(2, 11):
                n = r // 2
                if r % 2:
                    main = qdet(matrix(g, n + 1))
                    other = qdet([[g[i+j+1]-g[i+j+2] for j in range(n)] for i in range(n)])
                else:
                    main = qdet(matrix(g, n, 1))
                    other = qdet([[g[i+j]-g[i+j+1] for j in range(n)] for i in range(n)])
                require(qdet(matrix(f, r)) == main * other, "full/even factorization")
                count += 1
    # A native root is in a shallower cylinder, not necessarily the full one.
    w = [(2, 1), (2, 1), (3, 1), (2, 1), (3, 1), (3, 1)]
    a, K, Qs, V, T = setup(w)
    q = [F(x, 3 ** K[T]) for x in Qs]
    A = q[2] - 2*q[1]
    B = -q[1]*q[1]
    require((A, B) == (F(-1, 81), F(-1, 81)), "cylinder witness row")
    require(a[2] == 7 and v2(191 + 1) == 6, "not depth seven")
    print("PASS tail formula, paired factorization, native guards:", count)
    print("FULL-DEPTH-CYLINDER COUNTEREXAMPLE: n0=763, V=191, k=2,2,3; row -(X+1)/81; cert=6, depth=7")

def zero_run_checks():
    rng = random.Random(7231)
    examples = [[F(rng.randrange(-2, 3)) for _ in range(18)] for _ in range(80)]
    for ell in range(2, 10):
        ss = [F(2 ** j) for j in range(18)]
        ss[ell + 1] += 1
        examples.append(ss)
    count = 0
    for f in examples:
        hs = [F(1)] + [qdet(matrix(f, r)) for r in range(1, 9)]
        for r0 in range(1, 5):
            if not hs[r0]:
                continue
            mat = fmpq_mat([[fmpq(x.numerator, x.denominator) for x in rr] for rr in matrix(f, r0)])
            rhs = fmpq_mat([[fmpq(x.numerator, x.denominator)] for x in f[r0:2*r0]])
            sol = mat.solve(rhs)
            cc = [F(int(sol[j, 0].p), int(sol[j, 0].q)) for j in range(r0)]
            for r1 in range(r0+1, 8):
                if any(hs[j] for j in range(r0+1, r1+1)):
                    break
                require(all(f[t+r0] == sum(cc[j]*f[t+j] for j in range(r0)) for t in range(r1)), "zero-run recurrence range")
                u = [f[j+1] - f[j] for j in range(len(f)-1)]
                require(all(u[t+r0] == sum(cc[j]*u[t+j] for j in range(r0)) for t in range(r1-1)), "difference recurrence range")
                count += 1
    print("PASS finite zero-run recurrence windows:", count)

def controls():
    count, zero = 0, 0
    for q, carry, original in ((3,1,27), (3,1,763), (3,1,8175), (3,1,17*2**40-1),
                               (3,-1,5), (3,-1,17), (5,1,13), (5,1,17), (5,1,7)):
        w, vs = actual(original, 45, q, carry)
        a, K, Qs, _, T = setup(w, q)
        seq = [F(vs[0]) + F(carry*x, q**K[T]) for x in Qs]
        require(all(seq[j] == F((1 << a[j])*vs[j], q**K[j]) for j in range(T+1)), "same-source full identity")
        for filt in ([1], [8,-9], [128,0,-243], [128,0,-q**5]):
            s = sum(filt)
            if not s:
                continue
            ff = [sum(p*seq[j+l] for l,p in enumerate(filt)) for j in range(len(seq)-len(filt)+1)]
            for step in (1,2):
                for r in range(2,10):
                    M = [[ff[step*(i+j)] for j in range(r)] for i in range(r)]
                    value = qdet(M)
                    offsets = [[entry - s*vs[0] for entry in rr] for rr in M]
                    B = qdet(offsets)
                    D1 = qdet([[entry+s for entry in rr] for rr in offsets])
                    A = D1-B
                    require(value == A*vs[0]+B, "affine original coefficient")
                    if not (A or B):
                        zero += 1
                        continue
                    den = lcm(A.denominator, B.denominator)
                    aa, bb = int(A*den), int(B*den)
                    g = gcd(aa,bb)
                    nu = min_assignment([[v2(x.numerator) for x in rr] for rr in M])
                    cert = nu-v2(g)
                    val = (aa*vs[0]+bb)//g
                    if val:
                        require(v2(val) >= cert, "paid valuation")
                        require((1 << max(0,cert)) <= (abs(aa//g)+abs(bb//g))*vs[0], "paid original height")
                    else:
                        zero += 1
                    count += 1
    print("PASS native originals and actual affine controls:", count, "rows; zero/source-zero cases:", zero)

def rectangular_rank_check():
    lam = F(128,243)
    rng = random.Random(667)
    count = 0
    for n in range(4,13):
        t = n//2
        cases = []
        for period in ([0], [1], [0,1], [1,0,1]):
            eps = [period[i%len(period)] for i in range(2*n+4)]
            R = sum(eps[j]*lam**j for j in range(len(period))) / (1-lam**len(period))
            cases.append((eps,R))
        for _ in range(10):
            eps = [rng.randrange(2) for j in range(2*n+4)]
            cases.append((eps,F(rng.randrange(-5,6),7)))
        for eps,R in cases:
            tails = [R]
            for i,e in enumerate(eps):
                tails.append(tails[-1]-e*lam**i)
            M = [[F(eps[j+h]) for j in range(n+1)] for h in range(1,t+1)]
            L = [lam**(-j)*tails[j+1] for j in range(n+1)]
            def rank(mat):
                return fmpq_mat([[fmpq(x.numerator,x.denominator) for x in rr] for rr in mat]).rank()
            if rank(M+[L]) == rank(M):
                require(qdet(matrix(tails,n+1,1)) == 0, "whole-kernel zero implies leading minor zero")
                count += 1
    require(count > 20, "nonvacuous rectangular zero cases")
    print("PASS whole-kernel/leading-minor implication:", count)

def weighted_rank_check():
    count = 0
    for q,carry,original in ((3,1,27),(3,1,763),(3,-1,17),(5,1,13)):
        word,vs = actual(original,48,q,carry)
        a,K,Qs,_,TT = setup(word,q)
        offsets = [F(carry*z,q**K[TT]) for z in Qs]
        W = [F(vs[0])+z for z in offsets]
        lam = F(128,q**5)
        d = [(offsets[2*j+2]-offsets[2*j])/lam**j for j in range(23)]
        for n in range(4,11):
            t,T=n//2,n+n//2+1
            M=[[d[n+h-i] for i in range(n+1)] for h in range(1,t+1)]
            L=[lam**i*W[2*(T-i)] for i in range(n+1)]
            def rank(mat):
                return fmpq_mat([[fmpq(x.numerator,x.denominator) for x in rr] for rr in mat]).rank()
            if rank(M+[L]) == rank(M):
                require(qdet(matrix(W[::2],n+1,1)) == 0, "weighted kernel zero forces leading minor zero")
                count += 1
    require(count>=14,"nonvacuous weighted recurrence cases")
    print("PASS weighted-kernel/leading-minor implication:",count)
