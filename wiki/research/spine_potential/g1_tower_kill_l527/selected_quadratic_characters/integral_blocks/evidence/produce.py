"""Construct full paid quadratic head/source fibers; outputs are discovery candidates.

Example from the repository root (use the applicable memory wrapper for larger orders):
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/produce.py seed2 23 37 --graph

The optional --graph metric charges all original coefficients and integer
corrections while selecting heads and values together. Without it, the
projection-only search is retained as a comparison. Finite reduced-basis/pair
searches provide upper witnesses, never a minimum or a cofinal theorem.
All discovered files are written only to ignored output/. Accepted witnesses
must be retained under assets/ and replayed by main.py. Uses Python exact
integers/Fraction and single-threaded python-flint; no scratch imports.
"""
import argparse
import itertools
import json
import math
import sys
import time
from fractions import Fraction as Q
from pathlib import Path
from flint import fmpz_mat, fmpq_mat, ctx
from util.common import CHECK, OUTPUT, need
from util.lattice import Source, normal_basis, combo, flat, conv, wnorm, lg, I_value, lll
from util.fiber_families import point
from util.literal_words import literal
from util.clearance_retention import orbit, thin_build, source_word

HERE=OUTPUT
sys.set_int_max_str_digits(0)

def family(kind):
    return source_word(kind)

def reduce(basis):
    return lll(basis,len(basis[0][0])) if basis else []

def frows(B, m):
    return fmpz_mat([flat(A, m) for A in B])

def frac(x):
    return Q(int(x.numerator), int(x.denominator))

def run(kind, oldm, m, graph=False):
    delta = m - oldm
    N = 2 * m - 2
    scale = 3 ** (m - 1)
    start = time.time()
    if kind.startswith('x'):
        x = int(kind[1:])
        xs, Es, c = orbit(x, 8 * m + 8)
        C = x + 1
        image = lambda A: [I_value(A, C, m)]
        typ = 'source'
        pdim = 1
    else:
        if kind == 'thin':
            w, _, _ = thin_build()
        else:
            w, _ = family(kind)
        c = literal(w)
        C = None
        Es = None
        image = lambda A: [int(v * scale) for v in point(A)]
        typ = 'point'
        pdim = 3
    c = c[:N]
    B = reduce(normal_basis(Source(c, C), m))
    r = len(B)
    BM0 = frows(B, m)
    Pff, Lff, Dff, Uff = (BM0 * BM0.transpose()).fflu()
    need(Pff == fmpz_mat([[int(i == j) for j in range(r)] for i in range(r)]), 'Pff == fmpz_mat([[int(i == j) for j in range(r)] for i in range(r)])')
    piv = []
    previous = 1
    for i in range(r):
        dd = int(Uff[i, i])
        need(dd > 0, 'dd > 0')
        piv.append(Q(dd, previous))
        previous = dd
    native_lower2 = min(piv) / scale ** 2
    rawimage = fmpz_mat([image(A) for A in B])
    if not rawimage.rank():
        record = dict(kind=kind, m=m, oldm=oldm, C=C, rank=r, selected='absent: infinity', primitive_source='0', coefficients=c)
        (HERE / f'head_{kind}_{oldm}_{m}_absent.json').write_text(json.dumps(record, indent=2) + '\n')
        print(json.dumps({k: v for k, v in record.items() if k != 'coefficients'}), flush=True)
        return
    psi = lambda A: image(A) + A[1][:delta] + A[2][:delta]
    V = fmpz_mat([psi(A) for A in B])
    H, U = V.hnf(transform=True)
    need(U * V == H and abs(int(U.det())) == 1, 'U * V == H and abs(int(U.det())) == 1')
    qrank = int(H.rank())
    converted = [combo(B, [int(U[i, j]) for j in range(r)]) for i in range(r)]
    L = converted[:qrank]
    Z = reduce(converted[qrank:])
    s = len(Z)
    need(s == r - qrank, 's == r - qrank')
    need(all((not any(psi(A)) for A in Z)), 'all((not any(psi(A)) for A in Z))')
    need(all((not any(p[:delta]) for A in Z for p in A)), 'all((not any(p[:delta]) for A in Z for p in A))')
    if Z:
        smith = fmpz_mat([[x for p in A for x in p] for A in Z]).snf()
        need(all((smith[i, i] == 1 for i in range(s))), 'all((smith[i, i] == 1 for i in range(s)))')
    Lm = frows(L, m)
    Zm = frows(Z, m) if Z else fmpz_mat(0, 3 * m)
    if Z:
        alpha = -(fmpq_mat(Zm * Zm.transpose()).inv() * fmpq_mat(Zm * Lm.transpose()))
    else:
        alpha = fmpq_mat(0, qrank)
    D = 1
    for i in range(s):
        for j in range(qrank):
            D = math.lcm(D, int(alpha[i, j].denominator))
    anum = fmpz_mat([[int(alpha[i, j].numerator) * (D // int(alpha[i, j].denominator)) for j in range(qrank)] for i in range(s)]) if s else fmpz_mat(0, qrank)
    P = D * Lm + anum.transpose() * Zm
    common = math.gcd(*(int(P[i, j]) for i in range(qrank) for j in range(3 * m)))
    Psmall = fmpz_mat([[int(P[i, j]) // common for j in range(3 * m)] for i in range(qrank)])
    red, T = Psmall.lll(transform=True)
    need(T * Psmall == red and abs(int(T.det())) == 1, 'T * Psmall == red and abs(int(T.det())) == 1')
    L = [combo(L, [int(T[i, j]) for j in range(qrank)]) for i in range(qrank)]
    Lm = T * Lm
    anum = anum * T.transpose()
    R = T * fmpz_mat([[int(H[i, j]) for j in range(H.ncols())] for i in range(qrank)])
    Pi = T * P
    lm = [[int(Lm[i, j]) for j in range(3 * m)] for i in range(qrank)]
    zi = [[int(Zm[i, j]) for j in range(3 * m)] for i in range(s)]
    aa = [[int(anum[i, j]) for j in range(qrank)] for i in range(s)]
    rr = [[int(R[i, j]) for j in range(R.ncols())] for i in range(qrank)]
    best = None
    tested = 0
    eligible = 0
    idxs = list(range(min(qrank, 32)))
    candidates = []
    for i in range(qrank):
        candidates.append([(i, 1)])
    for i, j in itertools.combinations(idxs, 2):
        for a, b in ((1, 1), (1, -1), (1, 2), (1, -2), (2, 1), (2, -1)):
            candidates.append([(i, a), (j, b)])
    for terms in candidates:
        tested += 1
        value = [sum((a * rr[i][j] for i, a in terms)) for j in range(pdim)]
        sign = 1
        if typ == 'point':
            if max(value) <= 0 and any(value):
                sign = -1
            elif min(value) < 0 or not any(value):
                continue
        else:
            if not value[0]:
                continue
            if value[0] < 0:
                sign = -1
        terms = [(i, a * sign) for i, a in terms]
        eligible += 1
        nums = [sum((a * aa[k][i] for i, a in terms)) for k in range(s)]
        rounded = [(2 * x + D) // (2 * D) for x in nums]
        vec = [sum((a * lm[i][j] for i, a in terms)) + sum((rounded[k] * zi[k][j] for k in range(s))) for j in range(3 * m)]
        cost = sum((abs(x) for x in vec))
        if best is None or cost < best[0]:
            best = (cost, terms, nums, rounded, vec)
    if graph:
        znorm = [sum((abs(x) for x in z)) for z in zi]
        grow = [[int(Pi[l, j]) for j in range(3 * m)] + [-aa[k][l] * znorm[k] for k in range(s)] for l in range(qrank)]
        grow += [[0] * (3 * m) + [D * znorm[k] if k == i else 0 for k in range(s)] for i in range(s)]
        GM = fmpz_mat(grow)
        gg = math.gcd(*(int(GM[i, j]) for i in range(r) for j in range(GM.ncols())))
        small = fmpz_mat([[int(GM[i, j]) // gg for j in range(GM.ncols())] for i in range(r)])
        RG, TG = small.lll(transform=True)
        need(TG * small == RG and abs(int(TG.det())) == 1, 'TG * small == RG and abs(int(TG.det())) == 1')
        BM = frows(L + Z, m)
        GB = TG * BM
        GI = TG * fmpz_mat([psi(A) for A in L + Z])
        bv = [[int(GB[i, j]) for j in range(3 * m)] for i in range(r)]
        iv = [[int(GI[i, j]) for j in range(pdim)] for i in range(r)]
        cand = [[(i, 1)] for i in range(r)]
        for i, j in itertools.combinations(range(min(r, 32)), 2):
            for a, b in ((1, 1), (1, -1), (1, 2), (1, -2), (2, 1), (2, -1)):
                cand.append([(i, a), (j, b)])
        best = None
        tested = 0
        eligible = 0
        for terms_g in cand:
            tested += 1
            im = [sum((a * iv[i][j] for i, a in terms_g)) for j in range(pdim)]
            sign = 1
            if typ == 'point':
                if max(im) <= 0 and any(im):
                    sign = -1
                elif min(im) < 0 or not any(im):
                    continue
            else:
                if not im[0]:
                    continue
                if im[0] < 0:
                    sign = -1
            eligible += 1
            terms_g = [(i, a * sign) for i, a in terms_g]
            vec = [sum((a * bv[i][j] for i, a in terms_g)) for j in range(3 * m)]
            cost = sum((abs(x) for x in vec))
            if best is None or cost < best[0]:
                coords = [sum((a * int(TG[i, j]) for i, a in terms_g)) for j in range(r)]
                terms = [(j, coords[j]) for j in range(qrank) if coords[j]]
                nums = [sum((a * aa[k][i] for i, a in terms)) for k in range(s)]
                best = (cost, terms, nums, coords[qrank:], vec)
    if best is None:
        print(json.dumps(dict(kind=kind, m=m, oldm=oldm, rank=r, head_image_rank=qrank, tail_kernel_rank=s, search='no eligible finite candidate')), flush=True)
        return
    cost, terms, nums, rounded, vec = best
    cs = [sum((a for i, a in terms if i == j)) for j in range(qrank)]
    lift = combo(L, cs)
    A = combo(L + Z, cs + rounded)
    need(flat(A, m) == vec and (not any(Source(c, C).series(A, N))), 'flat(A, m) == vec and (not any(Source(c, C).series(A, N)))')
    need(A[1][-1] == A[2][-1] == 0, 'A[1][-1] == A[2][-1] == 0')
    need(psi(A) == psi(lift), 'psi(A) == psi(lift)')
    price = Q(cost, scale)
    need(price == wnorm(A), 'price == wnorm(A)')
    means = [D * x + sum((nums[k] * zi[k][j] for k in range(s))) for j, x in enumerate(flat(lift, m))]
    need(all((sum((x * y for x, y in zip(means, z))) == 0 for z in zi)), 'all((sum((x * y for x, y in zip(means, z))) == 0 for z in zi))')
    near = Q(sum((abs(x) for x in means)) + sum((abs(D * rounded[k] - nums[k]) * sum((abs(x) for x in zi[k])) for k in range(s))), D * scale)
    need(price <= near, 'price <= near')
    theta2 = Q(1)
    weak_lll = True
    if s:
        ZGram = Zm * Zm.transpose()
        detZ = int(ZGram.det())
        theta2 = Q(math.prod((sum((abs(x) for x in row)) for row in zi)) ** 2, detZ)
        gram = fmpq_mat(ZGram)
        pivots = []
        for i in range(s):
            pivot = gram[i, i]
            need(pivot > 0, 'pivot > 0')
            pivots.append(frac(pivot))
            for j in range(i + 1, s):
                mu = frac(gram[j, i] / pivot)
                weak_lll &= 2 * mu * mu <= 1
            for j in range(i + 1, s):
                for k in range(j, s):
                    v = gram[j, k] - gram[j, i] * gram[i, k] / pivot
                    gram[j, k] = v
                    gram[k, j] = v
        weak_lll &= all((2 * b >= a for a, b in zip(pivots, pivots[1:])))
        need(weak_lll and theta2 <= (3 * m) ** s * 2 ** (s * (s - 1) // 2), 'weak_lll and theta2 <= (3 * m) ** s * 2 ** (s * (s - 1) // 2)')
    defect_log = lg(theta2) / 2
    residues = [x % D for x in nums]
    sq = [means[j] ** 2 + sum((residues[k] * (D - residues[k]) * zi[k][j] ** 2 for k in range(s))) for j in range(3 * m)]
    sqrt_bound = Q(sum((math.isqrt(x) + (math.isqrt(x) ** 2 != x) for x in sq)), D * scale)
    I = None
    t = None
    if C is not None:
        I = I_value(A, C, m)
        need(I > 0 and I % 2 ** N == 0, 'I > 0 and I % 2 ** N == 0')
        G = []
        for j, cj in enumerate(c):
            num = cj + (C if j == 0 else 3 * G[-1])
            need(num % 2 == 0, 'num % 2 == 0')
            G.append(num // 2)
        G2 = conv(G, G, N)
        GG = [2 * G2[k] - (3 * G2[k - 1] if k else 0) for k in range(N)]
        Q1 = [A[1][a] - 2 * C * A[2][a] for a in range(m)]
        h = [u + v for u, v in zip(conv(G, Q1, N), conv(GG, A[2], N))]
        need(all((2 * h[k] == 3 * h[k - 1] for k in range(m, N))), 'all((2 * h[k] == 3 * h[k - 1] for k in range(m, N)))')
        need(h[m - 1] % 2 ** (m - 2) == 0, 'h[m - 1] % 2 ** (m - 2) == 0')
        t = h[m - 1] // 2 ** (m - 2)
        need(I == -2 ** N * t, 'I == -2 ** N * t')
        need(price >= Q(4, 3) ** (m - 1) * 2 ** Es[(m + 1) // 2 - 1] / C ** 2, 'price >= Q(4, 3) ** (m - 1) * 2 ** Es[(m + 1) // 2 - 1] / C ** 2')
    else:
        need(min(point(A)) >= 0 and any(point(A)), 'min(point(A)) >= 0 and any(point(A))')
    primitive = math.gcd(*(int(rawimage[i, 0]) for i in range(r))) if C is not None else None
    record = dict(kind=kind, m=m, oldm=oldm, C=C, rank=r, head_image_rank=qrank, tail_kernel_rank=s, graph=graph, image_type=typ, price=str(price), correction_bound=str(near), variance_bound=str(sqrt_bound), log_price=lg(price), log_correction=lg(near), log_variance=lg(sqrt_bound), theta_squared=str(theta2), log_theta=defect_log, graph_GM_excess=defect_log / r, native_lower2=str(native_lower2), weak_lll_certified=weak_lll, primitive_source=str(primitive), source_multiple=I // primitive if I is not None else None, tested=tested, eligible=eligible, source_value=str(I), plateau=str(t), form=A, point=[str(x) for x in point(A)], head=A[1][:delta] + A[2][:delta], coefficients=c, certificate=dict(lift=A, kernel=Z, denominator=str(D), numerators=[str(x - D * b) for x, b in zip(nums, rounded)], rounded=[0] * s), seconds=time.time() - start)
    suffix = '_graph' if graph else ''
    (HERE / f'head_{kind}_{oldm}_{m}{suffix}.json').write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps({k: v for k, v in record.items() if k not in ('form', 'point', 'head', 'coefficients', 'certificate', 'price', 'correction_bound', 'variance_bound', 'source_value', 'plateau', 'theta_squared', 'primitive_source', 'native_lower2')}), flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kind',help='dense, sparse, seed2, thin, or x<positive ordinary start>')
    parser.add_argument('oldm',type=int,help='head cutoff is m-oldm; this is a splitting parameter')
    parser.add_argument('m',type=int)
    parser.add_argument('--graph',action='store_true')
    parser.add_argument('--output-dir',type=Path,default=OUTPUT,help='working storage; defaults to the owner ignored output directory')
    args=parser.parse_args()
    if not 2<=args.oldm<args.m:
        parser.error('require 2 <= oldm < m')
    if args.kind.startswith('x'):
        try:
            if int(args.kind[1:])<1:raise ValueError
        except ValueError:
            parser.error('ordinary start must be a positive integer')
    elif args.kind not in ('dense','sparse','seed2','thin'):
        parser.error('unknown retained word kind')
    ctx.threads=1
    HERE=args.output_dir
    HERE.mkdir(parents=True,exist_ok=True)
    run(args.kind,args.oldm,args.m,args.graph)
    raise SystemExit(CHECK.finish())
