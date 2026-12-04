"""Saturated integer cancellation kernels, with every evaluated price charged.

These are finite constructions, not claims to solve shortest-vector problems.
The existence bound uses elementary box counting, separately from LLL samples.
"""
from fractions import Fraction as F
from pathlib import Path
import contextlib
import io
import json
import math
import sys
import time
from flint import fmpz_mat

HERE = Path(__file__).parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
sys.set_int_max_str_digits(0)
sys.path.insert(0, str(ROOT / "wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/evidence/util"))
import pade_checks as pc
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)


def need(p, msg):
    if not p:
        raise ArithmeticError(msg)


def exponent(s):
    return s*s//4


def kernel(m, r, degree, q=3, weighted=True, normalize_columns=False):
    b = [exponent(m)-exponent(m-j) if weighted else 0 for j in range(degree+1)]
    rows = []
    for s in range(m, m+r):
        exps = [b[j]+exponent(s-j) for j in range(degree+1)]
        lo, hi = min(exps), max(exps)
        rows.append([2**(e-lo)*q**(hi-e) for e in exps])
    A = fmpz_mat(rows)
    H, T = A.transpose().hnf(transform=True)
    need(T*A.transpose() == H, "exact unimodular HNF")
    zero = [i for i in range(degree+1) if all(H[i,j] == 0 for j in range(r))]
    L = fmpz_mat([[T[i,j] for j in range(degree+1)] for i in zero])
    need(L.nrows() > 0 and L*A.transpose() == fmpz_mat(L.nrows(),r), "complete integer kernel")
    gs = [math.gcd(*(int(L[i,j]) for i in range(L.nrows()))) for j in range(degree+1)]
    if normalize_columns:
        scaled = fmpz_mat([[L[i,j]//(gs[j] or 1) for j in range(degree+1)] for i in range(L.nrows())])
        small = scaled.lll()
        red = fmpz_mat([[small[i,j]*(gs[j] or 1) for j in range(degree+1)] for i in range(L.nrows())])
    else:
        red = L.lll()
    need(red*A.transpose() == fmpz_mat(red.nrows(),r), "LLL stays in kernel")
    rank = degree+1-L.nrows()
    # A simple rigorous sufficient box size: (B+1)^(d+1) >
    # product_s(B*row_sum_s+1). Rank defects can only improve this bound.
    # The displayed real logarithm is diagnostic; the integer B is certified.
    gap = degree+1-r
    need(gap > 0, "positive counting dimension")
    prod = math.prod(sum(row)+1 for row in rows)
    bits = (prod.bit_length()+gap-1)//gap + 1
    B = 1 << bits
    need((B+1)**(degree+1) > math.prod(B*sum(row)+1 for row in rows), "certified box-counting bound")
    return b, red, dict(rank=rank, nullity=L.nrows(), box_bits=bits,
                        column_gcds=list(map(str,gs)), normalized_columns=normalize_columns,
                        gram_logdet=math.log2(int((L*L.transpose()).det()))/2)


def sample(m, r, degree, h=16, q=3, sign=1, weighted=True, normalize_columns=False):
    b, red, meta = kernel(m,r,degree,q,weighted,normalize_columns)
    N = m+r
    rows = pc.rows_for_depths([h+i//2 for i in range(N+1)], [1]*N, q=q, sign=sign)
    values = []
    for i in range(min(red.nrows(),8)):
        vv = [int(red[i,j]) for j in range(degree+1)]
        Q = [F(2,q)**bj*v for bj,v in zip(b,vv)]
        with contextlib.redirect_stdout(io.StringIO()):
            result = pc.case("stair_kernel", rows, m, r, q=q, sign=sign, prescribed_Q=Q)
        result["coefficient_max_bits"] = max(map(abs,vv)).bit_length()
        result["kernel_vector"] = list(map(str,vv))
        values.append(result)
    best = max(values,key=lambda x: x["paid_gain"] if x["paid_gain"] is not None else -float("inf"))
    return dict(m=m,r=r,degree=degree,h=h,q=q,sign=sign,weighted=weighted,**meta,best=best)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv)>1 else "small"
    data = []
    if mode == "controls":
        for q,sign in [(3,1),(3,-1),(5,1)]:
            for degree,r,m in [(12,8,12),(24,16,24)]:
                rec=sample(m,r,degree,q=q,sign=sign)
                data.append(rec)
                z=rec['best']
                print(q,sign,degree,r,m,z['V'],z['height_bits'],z['paid_gain'],flush=True)
        (OUTPUT/'stair_controls.json').write_text(json.dumps(data,indent=1)+'\n')
        raise SystemExit(0)
    if mode in ('small', 'scaled'):
        cases = [(degree,r,m) for degree in [4,8,12,16,20,24]
                 for r in sorted(set([max(1,degree//2),max(1,2*degree//3),degree]))
                 for m in sorted(set([degree,3*degree//2,2*degree]))]
    elif mode == 'medium':
        cases = [(32,r,m) for r in (16,21,32) for m in (32,48,64)]
        cases += [(48,24,m) for m in (48,72,96)] + [(48,32,m) for m in (48,72)]
    else:
        raise ValueError(mode)
    for degree,r,m in cases:
        rec=sample(m,r,degree,normalize_columns=(mode=='scaled'))
        data.append(rec)
        z=rec['best']
        print('kernel',degree,r,m,'dim',rec['nullity'],'V',z['V'],
              'height',z['height_bits'],'gain',round(z['paid_gain'],3),flush=True)
        (OUTPUT/f'stair_lattice_{mode}.json').write_text(json.dumps(data,indent=1)+'\n')
