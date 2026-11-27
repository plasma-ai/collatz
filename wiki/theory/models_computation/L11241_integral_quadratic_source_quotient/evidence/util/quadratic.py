"""Integral quadratic maps, exact formal identities and native affine images."""
import importlib.util
import itertools
import math
import random
from fractions import Fraction
from pathlib import Path
from flint import fmpz_mat

ALG_PATH = Path(__file__).resolve().parents[3] / 'L11240_homogeneous_source_images/evidence/util/algebra.py'
_spec = importlib.util.spec_from_file_location('homogeneous_algebra', ALG_PATH)
alg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(alg)
contact, convolution, native = alg.contact, alg.convolution, alg.native
kernel, products, image_basis = alg.kernel, alg.products, alg.image_basis
line_coeffs = alg.line_coeffs

def generators(D,p=243,q=128):
    monos=list(itertools.combinations_with_replacement(range(D+1),2))
    lookup={m:i for i,m in enumerate(monos)}
    canonical=[lookup[(k//2,(k+1)//2)] for k in range(2*D+1)]
    rows=[]
    for t,(i,j) in enumerate(monos):
        if t!=canonical[i+j]:
            row=[0]*len(monos);row[t]=1;row[canonical[i+j]]=-1;rows.append(row)
    for k in range(2*D):
        row=[0]*len(monos);row[canonical[k+1]]=q;row[canonical[k]]=-p;rows.append(row)
    return fmpz_mat(rows),monos


def bezout(p, q):
    a = pow(p, -1, q)
    if a > q // 2:
        a -= q
    b = (1 - a*p) // q
    if a*p + b*q != 1:
        raise RuntimeError('Bezout')
    return a, b


def lowering(row, monos, e, D, p=243, q=128):
    """Return integer L with Q(source)=R L(source) for every source X."""
    f = [0] * (2*D+1)
    L = [0] * (D+1)
    a, b = bezout(p, q)
    for coeff, (i, j) in zip(row, monos):
        coeff = int(coeff)
        f[i+j] += coeff
        # Q-M_(i+j) is the sum of these consecutive toric exchanges.
        while i + 1 < j:
            L[i+1] += coeff * e[j-1] * a
            L[i] += coeff * e[j-1] * b
            L[j] -= coeff * e[i] * a
            L[j-1] -= coeff * e[i] * b
            i += 1
            j -= 1
    prev = 0
    for k in range(2*D):
        num = q*prev-f[k]
        if num % p:
            raise RuntimeError('leading polynomial not divisible')
        c = num // p
        h = k // 2
        L[(k+1)//2] += c * e[h]
        prev = c
    if f[-1] != q*prev:
        raise RuntimeError('remaining leading coefficient')
    norm = sum(abs(int(x)) for x in row)
    if (p-q)*sum(map(abs, L)) > (2*(abs(a)+abs(b))*(D//2)*(p-q)+1)*norm:
        raise RuntimeError('linear norm bound')
    return L


def reduced_generators(e, D, p=243, q=128):
    monos = list(itertools.combinations_with_replacement(range(D+1), 2))
    lookup = {m: i for i, m in enumerate(monos)}
    h = next(i for i, bit in enumerate(e[:D]) if bit)
    pivot = D-h-1
    rows = []
    labels = []
    for k in range(D):
        if k == pivot:
            continue
        if k < pivot:
            i, j, sign = h, D-k, 1
        else:
            i, j, sign = D-k-1, h+1, -1
        row = [0] * len(monos)
        row[lookup[(i, j)]] = sign
        row[lookup[(i+1, j-1)]] = -sign
        rows.append(row)
        labels.append(('toric', k))
    canonical = [lookup[(k//2, (k+1)//2)] for k in range(2*D+1)]
    for k in range(2*D):
        row = [0] * len(monos)
        row[canonical[k+1]] = q
        row[canonical[k]] = -p
        rows.append(row)
        labels.append(('adjacent', k))
    return fmpz_mat(rows), monos, labels


def efficient_contacts(e, E, monos, K):
    used = {j for row in E.tolist() for j, v in enumerate(row) if v}
    jets = {j: convolution(e[monos[j][0]:monos[j][0]+K],
                           e[monos[j][1]:monos[j][1]+K], K) for j in used}
    cols = []
    for row in E.tolist():
        col = [0] * K
        for j, c in enumerate(row):
            if c:
                for k in range(K):
                    col[k] += int(c) * jets[j][k]
        cols.append(col)
    return fmpz_mat([[col[k] for col in cols] for k in range(K)])


def source_matrix(e, D, monos, p=243, q=128, R=115):
    endpoints = []
    for i in range(D + 1):
        c = R * sum(e[k] * q**k * p**(i-1-k) for k in range(i))
        endpoints.append([q**(D-i) * c, q**(D-i) * p**i])
    columns = []
    for i, j in monos:
        bi, ai = endpoints[i]
        bj, aj = endpoints[j]
        columns.append([bi * bj, bi * aj + ai * bj, ai * aj])
    return fmpz_mat([[c[k] for c in columns] for k in range(3)])


def inspect(e, J, keep=False, p=243, q=128, R=115):
    D = J + 1
    K = 2 * J
    hdet = int(fmpz_mat([[e[i+j] for j in range(J+1)] for i in range(J+1)]).det())
    if not hdet:
        return None
    A, monos = contact(e, D, 2, K)
    G, _ = generators(D, p, q)
    S = source_matrix(e, D, monos, p, q, R)
    image = G * S.transpose()
    pairs = []
    for row in image.tolist():
        b, a, c = map(int, row)
        if c or a % (R * q**D) or b % (R**2 * q**D):
            raise RuntimeError('universal source content')
        pairs.append([b // (R**2 * q**D), a // (R * q**D)])
    C = kernel(A * G.transpose())
    ip = image_basis(C, fmpz_mat(pairs).transpose())
    if ip.nrows() != 2:
        raise RuntimeError('image rank')
    det = abs(int(ip.det()))
    L = D + K
    if det % q**L:
        raise RuntimeError('image congruence index')
    y = native(e, p, q, R, 0 if R == 1 else 106)[0]
    for B, a in ip.tolist():
        if (int(a) * y + R * int(B)) % q**L:
            raise RuntimeError('normalized image conductor')
    out = {'J': J, 'hankel_det': hdet, 'extra_image_index': det // q**L}
    if keep or out['extra_image_index'] != 1:
        out['word'] = e
        out['image_basis'] = [[int(x) for x in row] for row in ip.tolist()]
    return out


def triple(row, monos, e, D):
    # z^(2D) Q(phi) = A(z) F^2 + B(z) F + C(z), F=phi_0.
    A, B, C = [[0]*(2*D+1) for _ in range(3)]
    for w, (i, j) in zip(row, monos):
        w = int(w)
        shift = 2*D-i-j
        A[shift] += w
        for k in range(i):
            B[shift+k] -= w*e[k]
        for k in range(j):
            B[shift+k] -= w*e[k]
        for k in range(i):
            for ell in range(j):
                C[shift+k+ell] += w*e[k]*e[ell]
    return A, B, C


def compress(row, monos, e, D, p=243, q=128):
    E, _, labels = reduced_generators(e, D, p, q)
    f = [0]*(2*D+1)
    for w, (i,j) in zip(row,monos):
        f[i+j] += int(w)
    cs, prev = [], 0
    for k in range(2*D):
        num = q*prev-f[k]
        if num % p:
            raise RuntimeError('nonintegral quotient')
        prev = num//p
        cs.append(prev)
    if f[-1] != q*prev:
        raise RuntimeError('quotient remainder')
    adj = [sum(cs[k]*int(E[D-1+k,j]) for k in range(2*D)) for j in range(len(monos))]
    t = [int(x)-y for x,y in zip(row,adj)]
    A,B,C = triple(t,monos,e,D)
    if any(A) or any(B[:D]) or any(C[:D]):
        raise RuntimeError('toric formal shape')
    P = B[D:2*D]
    coef = [P[k] for typ,k in labels if typ=='toric'] + cs
    result = [sum(c*int(E[i,j]) for i,c in enumerate(coef)) for j in range(len(monos))]
    if triple(row,monos,e,D) != triple(result,monos,e,D):
        raise RuntimeError('lost symbolic formal image')
    if (p-q)*sum(map(abs,result)) > (2*D*(p-q)+p+q)*sum(abs(int(x)) for x in row):
        raise RuntimeError('compression price')
    return result


def structural_checks():
    rng = random.Random(1124140)
    counts = {'exhaustive_prefixes':0, 'symbolic_rows':0, 'toric_determinants':0}
    for D in range(2,7):
        J = D-1
        for bits in itertools.product((0,1),repeat=D):
            if not any(bits):
                continue
            e = list(bits)+[rng.randrange(2) for _ in range(3*D)]
            G,monos = generators(D)
            counts['exhaustive_prefixes'] += 1
            E,_,_ = reduced_generators(e,D)
            A,_ = contact(e,D,2,2*J)
            TE = A*E.transpose()
            T = fmpz_mat([[TE[i,j] for j in range(J)] for i in range(J)])
            H = fmpz_mat([[e[i+j] for j in range(J+1)] for i in range(J+1)])
            if abs(int(T.det())) != abs(int(H.det())):
                raise RuntimeError('determinant identity')
            counts['toric_determinants'] += 1
            S = source_matrix(e,D,monos)
            for _ in range(3):
                c = [rng.randrange(-4,5) for _ in range(G.nrows())]
                row = [sum(c[i]*int(G[i,j]) for i in range(G.nrows())) for j in range(len(monos))]
                eff = compress(row,monos,e,D)
                ell = lowering(row,monos,e,D)
                ep=[]
                for i in range(D+1):
                    toll=115*sum(e[k]*128**k*243**(i-1-k) for k in range(i))
                    ep.append([128**(D-i)*toll,128**(D-i)*243**i])
                orig=[sum(int(S[k,j])*row[j] for j in range(len(monos))) for k in range(3)]
                lin=[115*128**D*sum(ell[i]*ep[i][k] for i in range(D+1)) for k in range(2)]+[0]
                if orig != lin:
                    raise RuntimeError('symbolic affine lowering')
                counts['symbolic_rows'] += 1
    return counts
