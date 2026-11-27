"""Exact retained finite checks; output is diagnostic, never a premise."""
from common import ASSETS, OUTPUT, require, load_basis
from pathlib import Path
import sys, json
from math import log2
from common import M
from flint import fmpz_mat, nmod_mat
r = 8
T = (1 << r) - 1
c = (T - 1) // 2
clean = M.signs(r, False)
for e in (1, 7, 11, 13):
    eps = [clean[e * i % T] for i in range(T)]
    eps[c] *= -1
    C = fmpz_mat([[eps[c + i - j] for j in range(c + 1)] for i in range(c + 1)])
    d = int(C.det())
    v2 = (abs(d) & -abs(d)).bit_length() - 1 if d else None
    print({'e': e, 'det_zero': not d, 'det_bits': log2(abs(d)) if d else None, 'v2': v2}, flush=True)
