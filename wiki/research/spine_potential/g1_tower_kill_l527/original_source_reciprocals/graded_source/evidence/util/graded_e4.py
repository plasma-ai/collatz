"""Whole-source degree-four contact and its exact graded specialization image."""
import json
import sys
import time
from pathlib import Path
from math import gcd, log2
from math import prod
from functools import lru_cache

from flint import fmpz_mat, fmpz_poly, nmod_mat

HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(exist_ok=True)
ROOT = next(p for p in HERE.parents if (p/'pyproject.toml').exists())
sys.path.insert(0, str(ROOT/'wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/util'))
from guarded_pair_lattice import guarded

CHECKS = 0


def need(ok, why):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise ArithmeticError(why)


def source(length, label='unit'):
    """A complete literal word, starting with its even block at odd count 0."""
    cs = [dict() for _ in range(length)]
    pos = even = idx = 0
    while pos < length:
        depth = 4+idx+1+((idx+1).bit_count() % 2)
        run = 1 if label == 'unit' else (3 if label == 'three' else max(1, depth//2))
        for e in range(even, even+run):
            cs[pos][e] = 1
        even += run
        pos += depth
        idx += 1
    return cs


def convolution(a, b, length):
    out = [dict() for _ in range(length)]
    for i, aa in enumerate(a):
        if not aa:
            continue
        for j, bb in enumerate(b[:length-i]):
            for x, av in aa.items():
                for y, bv in bb.items():
                    out[i+j][x+y] = out[i+j].get(x+y, 0)+av*bv
    return out


def powers(cs, D=4):
    out = [[{0:1}]+[{} for _ in cs[1:]], cs]
    for _ in range(2, D+1):
        out.append(convolution(out[-1], cs, len(cs)))
    return out


def ev(poly):
    return sum(v*(1 << a) for a, v in poly.items())


def integral_kernel(rows, cols):
    if not rows:
        identity = [[int(i == j) for j in range(cols)] for i in range(cols)]
        return identity, 0, fmpz_mat(identity)
    at = fmpz_mat(rows).transpose()
    h, u = at.hnf(transform=True)
    need(u*at == h, 'unimodular HNF transform')
    rank = sum(any(h[i,j] for j in range(h.ncols())) for i in range(h.nrows()))
    kr = [[int(u[i,j]) for j in range(cols)] for i in range(rank, cols)]
    for q in kr:
        need(all(not sum(x*y for x,y in zip(row,q)) for row in rows), 'full integral kernel')
    return kr, rank, u


def original(q, scalar, n):
    D = len(scalar)-1
    q0 = [-sum(q[(j-1)*(n-1)+a]*scalar[j][k-a]
               for j in range(1,D+1) for a in range(min(n-2,k)+1))
          for k in range(n)]
    image = [sum(q0[k]*2**k*3**(n-1-k) for k in range(n))]
    for j in range(1,D+1):
        image.append((-1)**j*sum(q[(j-1)*(n-1)+a]*2**a*3**(n-1-a)
                                for a in range(n-1)))
    need(all(v % 3 == 0 for v in image[1:]), 'degree defect in original coefficients')
    need((image[0]+2**(n-1)*(-q0[-1])) % 3 == 0, 'exact head congruence')
    return image, -q0[-1]


def image_basis(images):
    if not images:
        return [], 0, None
    h = fmpz_mat(images).hnf()
    rows = [[int(h[i,j]) for j in range(h.ncols())]
            for i in range(h.nrows()) if any(h[i,j] for j in range(h.ncols()))]
    return rows, len(rows), abs(int(fmpz_mat(rows).det())) if len(rows) == h.ncols() else None


def coefficient_index(coords):
    """Keep every invariant factor; do not replace the image by its saturation."""
    smith = fmpz_mat(coords).snf()
    need(all(smith[i,j] == 0 for i in range(smith.nrows())
             for j in range(smith.ncols()) if i != j), 'exact Smith form is diagonal')
    entries = [abs(int(smith[i,i])) for i in range(min(smith.nrows(),smith.ncols())) if smith[i,i]]
    need(all(b % a == 0 for a,b in zip(entries,entries[1:])), 'all Smith invariant factors retained')
    return len(entries), prod(entries) if len(entries)==smith.ncols() else None


@lru_cache(maxsize=None)
def source_residue(precision, label):
    cs = source(precision, label)
    mod = 1 << precision
    value = -sum(ev(c)*pow(2,k,mod)*pow(3,-k,mod) for k,c in enumerate(cs)) % mod
    return value


def price(image, label):
    g = gcd(*image)
    if not g:
        return None
    pp = [x//g for x in image]
    while not pp[-1]:
        pp.pop()
    if pp[-1] < 0:
        pp = [-x for x in pp]
    norm = sum(map(abs,pp))
    prec = max(256, norm.bit_length()+100)
    C = source_residue(prec, label)
    value = int(fmpz_poly(pp)(C)) % (1 << prec)
    need(value != 0, 'source precision decides primitive value')
    V = (value & -value).bit_length()-1
    guard, roots = guarded(pp)
    return dict(coefficients=list(map(str,pp)), degree=len(pp)-1, V=V,
                norm=str(norm), gain=(V-log2(norm))/max(1,len(pp)-1),
                guarded=guard, positive_roots=roots, full_gcd=str(g))


def run(n, cap, label='unit', degree=4, price_rows=True):
    start = time.monotonic()
    N = 7*n//3
    cs = source(N, label)
    fp = powers(cs, degree)
    scalar = [[ev(x) for x in p] for p in fp]
    scol = [(j,a) for j in range(1,degree+1) for a in range(n-1)]
    sr = [[scalar[j][k-a] if k >= a else 0 for j,a in scol] for k in range(n,N)]
    sk, srank, su = integral_kernel(sr, len(scol))
    simages = [original(q,scalar,n)[0] for q in sk]
    sbasis, sirank, sdet = image_basis(simages)
    columns = [(j,a,b) for j,a in scol for b in range(cap+1)]
    rows_by_key = {}
    for ci, (j,a,b) in enumerate(columns):
        for k in range(n,N):
            for e, val in fp[j][k-a].items():
                key = k, e+b
                if key not in rows_by_key:
                    rows_by_key[key] = [0]*len(columns)
                rows_by_key[key][ci] += val
    rows = list(rows_by_key.values())
    rank3 = nmod_mat(rows,3).rank()
    kr, rank, _ = integral_kernel(rows, len(columns))
    rec = dict(n=n, N=N, cap=cap, label=label, degree=degree,
               formal_rows=len(rows), columns=len(columns), rank_mod3=rank3,
               formal_rank=rank, kernel_rank=len(kr), scalar_rank=srank,
               scalar_image_rank=sirank, scalar_image_det=str(sdet))
    if not kr:
        rec['seconds'] = time.monotonic()-start
        print(json.dumps(rec), flush=True)
        return rec
    weights = [1 << b for j,a,b in columns]
    wk = [[x*w for x,w in zip(q,weights)] for q in kr]
    red = fmpz_mat(wk).lll(delta=0.99) if price_rows else fmpz_mat(wk)
    images = []
    scalar_images = []
    candidates = []
    for i in range(red.nrows()):
        weighted = [int(red[i,j]) for j in range(red.ncols())]
        need(all(v % w == 0 for v,w in zip(weighted,weights)), 'specialization weights exact')
        formal = [v//w for v,w in zip(weighted,weights)]
        need(all(not sum(x*y for x,y in zip(row,formal)) for row in rows), 'all formal contact equations')
        q = [sum(weighted[k*(cap+1):(k+1)*(cap+1)]) for k in range(len(scol))]
        scalar_images.append(q)
        need(all(not sum(x*y for x,y in zip(row,q)) for row in sr), 'all specialized contact equations')
        image, head = original(q, scalar, n)
        images.append(image)
        value = price(image,label) if price_rows else None
        if value:
            value.update(norm_q=str(sum(map(abs,q))), norm_formal_weighted=str(sum(map(abs,weighted))), head_unit=bool(head%3))
            candidates.append(value)
    gbasis, girank, gdet = image_basis(images)
    scalar_coordinates = fmpz_mat(scalar_images)*su.inv()
    coords = []
    for i in range(scalar_coordinates.nrows()):
        need(all(scalar_coordinates[i,j] == 0 for j in range(srank)), 'scalar-kernel coordinates have no image part')
        row = []
        for j in range(srank,len(scol)):
            x = scalar_coordinates[i,j]
            need(x.denominator == 1, 'unimodular scalar-kernel coordinates are integral')
            row.append(int(x))
        coords.append(row)
    full_s_rank, full_s_index = coefficient_index(coords)
    if sdet and gdet:
        need(gdet % sdet == 0, 'complete specialization image has integer index')
    poly_gcd = None
    for im in images:
        p = fmpz_poly(im)
        if p:
            poly_gcd = p if poly_gcd is None else poly_gcd.gcd(p)
    good = [r for r in candidates if r['guarded']]
    rec.update(graded_image_rank=girank, graded_image_det=str(gdet),
               specialized_coefficient_rank=full_s_rank,
               scalar_kernel_rank=len(sk),
               specialized_coefficient_index=str(full_s_index),
               exact_image_index=str(gdet//sdet) if gdet and sdet else None,
               image_common_factor=list(map(str,poly_gcd.coeffs())) if poly_gcd else None,
               nonzero_images=len(candidates), head_units=sum(r['head_unit'] for r in candidates),
               best_guarded=max(good,key=lambda r:r['gain']) if good else None,
               best_row=max(candidates,key=lambda r:r['gain']) if candidates else None,
               candidates=candidates, seconds=time.monotonic()-start)
    print(json.dumps({k:v for k,v in rec.items() if k != 'candidates'}),flush=True)
    return rec


if __name__ == '__main__':
    args = sys.argv[1:]
    if args and args[0] == 'nonunit':
        menu = [(12,2,'three'),(12,4,'three'),(12,8,'three'),(12,4,'half'),(12,8,'half')]
        target = HERE/'graded_e4_nonunit.json'
    elif args and args[0] == 'indices':
        menu = [(16,2,'unit'),(12,4,'three'),(12,4,'half')]
        target = HERE/'graded_e4_indices.json'
    elif args and args[0] == 'indices_only':
        menu = [(16,4,'unit'),(24,4,'unit'),(12,8,'three'),(12,8,'half')]
        target = HERE/'graded_e4_indices_only.json'
    elif args and args[0] == 'index_repair':
        menu = [(12,4,'three'),(12,8,'three'),(12,8,'half')]
        target = HERE/'graded_e4_index_repair.json'
    elif args:
        menu = [(int(args[0]),int(args[1]),args[2] if len(args)>2 else 'unit')]
        target = HERE/('graded_e4_'+'_'.join(args)+'.json')
    else:
        menu = [(12,0,'unit'),(12,2,'unit'),(16,2,'unit'),(16,4,'unit'),(24,4,'unit')]
        target = HERE/'graded_e4.json'
    out = []
    for n,cap,label in menu:
        out.append(run(n,cap,label,price_rows=not (args and args[0] in ('indices_only','index_repair'))))
        target.write_text(json.dumps(dict(checks=CHECKS,rows=out),indent=2)+'\n')
    print('PASS',CHECKS,flush=True)
