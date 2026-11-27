"""Spend extra degree to find a jointly integral small-coefficient family.

This reduces the saturated coefficient kernel, not individually cleared rows
of a rational minimal basis. All chosen polynomials, divisions by 9Y-8, and
specialized ranks are exact. The output separates a proved finite certificate
from the desired uniform degree/coefficient bound.
"""
import sys
import json
import math
import time
from flint import fmpz_mat, fmpz_poly, ctx
from polynomial_basis import word
from algebra import coefficient_matrix as system, integer_matrix
from coefficient_kernel import reduced_kernel
from canonical import ceiling

ctx.threads = 1


def run(n, name, D, witness_path=None):
    start = time.monotonic()
    w = word(name, n)
    N = 2*n+1
    A = system(w, n, D)
    print(json.dumps(dict(stage='coefficient_matrix', n=n, name=name, D=D,
                         rows=A.nrows(), cols=A.ncols())), file=sys.stderr, flush=True)
    ker, reduction = reduced_kernel(A, backend='lll')
    print(json.dumps(dict(stage='saturated', n=n, name=name, D=D,
                         dim=len(ker), sec=time.monotonic()-start, **reduction)), file=sys.stderr, flush=True)
    B = fmpz_mat(ker).lll()
    if A*B.transpose() != fmpz_mat(A.nrows(), B.nrows()):
        raise RuntimeError('Coefficient kernel check')
    print(json.dumps(dict(stage='coefficient_lll', n=n, name=name, D=D,
                         sec=time.monotonic()-start)), file=sys.stderr, flush=True)
    candidates = []
    divisor = fmpz_poly([-8, 9])
    for row in B.tolist():
        fs = [fmpz_poly(row[k*(D+1):(k+1)*(D+1)]) for k in range(N)]
        H = max(abs(int(c)) for f in fs for c in f)
        removed = 0
        while True:
            deg = max(f.degree() for f in fs)
            weights = [8**e*9**(deg-e) for e in range(deg+1)]
            r = [sum(int(c)*weights[e] for e, c in enumerate(f)) for f in fs]
            if any(r):
                break
            newfs = []
            for f in fs:
                g, rem = divmod(f, divisor)
                if rem:
                    raise RuntimeError('Integral primitive-factor division')
                newfs.append(g)
            fs = newfs
            removed += 1
        h2 = max(abs(int(c)) for f in fs for c in f)
        if h2 > H:
            raise RuntimeError('Division height bound')
        candidates.append((H, deg, r, removed, fs))
    candidates.sort(key=lambda x: (x[0], x[1], max(abs(y) for y in x[2])))
    chosen = []; records = []; maxH = 0
    for H, deg, r, removed, fs in candidates:
        if fmpz_mat(chosen+[r]).rank() > len(chosen):
            chosen.append(r)
            maxH = max(maxH, H)
            records.append(dict(H=H, degree=deg, removed=removed,
                                r=[str(x) for x in r],
                                polynomial_coefficients=[[int(c) for c in f] for f in fs]))
        if len(chosen) == n+1:
            break
    A0 = integer_matrix(w, n)
    if A0*fmpz_mat(chosen).transpose() != fmpz_mat(n, len(chosen)):
        raise RuntimeError('Original kernel check')
    maxdeg = max(a['degree'] for a in records)
    height = max(abs(x) for r in chosen for x in r)
    out = dict(n=n, name=name, D=D, coeff_dim=len(ker), eval_rank=len(chosen),
               max_coeff=maxH, max_degree=maxdeg, actual_bits=math.log2(height),
               simple_bound_bits=(maxdeg+1)*math.log2(9)+math.log2(maxH),
               margin=ceiling(n)-math.log2(height), sec=time.monotonic()-start)
    if witness_path is not None:
        with open(witness_path, 'w') as stream:
            json.dump(dict(summary=out, word=w, witnesses=records), stream)
    return out
