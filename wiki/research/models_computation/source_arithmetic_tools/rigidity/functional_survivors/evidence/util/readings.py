"""Complete finite one-dimensional source-reading census; no eventual conclusion."""
from common import require
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import flint

def run(quick=False):
    records = []
    checked = 0
    positive = 0
    for k in range(2, 6 if quick else 9):
        R = k
        for mask in range(1, 1 << 2 * k):
            w = [mask >> i & 1 for i in range(2 * k)]
            mat = flint.fmpz_mat([[w[r + i] for r in range(R + 1)] for i in range(k)])
            null, dim = mat.nullspace()
            if dim != 1:
                continue
            row = [int(null[r, 0]) for r in range(R + 1)]
            g = gcd(*row)
            row = [x // g for x in row]
            require(all((sum((row[r] * w[r + i] for r in range(R + 1))) == 0 for i in range(k))), 'computed row has every contact')
            norm = sum(map(abs, row))
            for p, q in ((9, 8), (243, 128), (2187, 2048)):
                checked += 1
                alpha = sum((v * p ** j * q ** (R - j) for j, v in enumerate(row)))
                if not alpha:
                    continue
                gamma = (p - q) * sum((row[j] * sum((w[i] * p ** (j - 1 - i) * q ** (R - j + i) for i in range(j))) for j in range(R + 1)))
                s = Fraction(-gamma, alpha)
                if s <= 0:
                    continue
                positive += 1
                if s.denominator != 1:
                    continue
                s = int(s)
                modulus = q ** (R + k)
                carry = (p - q) * sum((e * p ** (R + k - 1 - i) * q ** i for i, e in enumerate(w)))
                residue = -carry * pow(p, -(R + k), modulus) % modulus
                cheap = norm * p ** R * (s + 1) <= modulus
                record = dict(p=p, q=q, R=R, k=k, word=''.join(map(str, w)), row=row, source_read=s, prefix_residue=residue, cheap=cheap, alpha=alpha, gamma=gamma, norm=norm)
                records.append(record)
                print(json.dumps(record), flush=True)
        print(json.dumps(dict(k=k, checked=checked, positive=positive, integer_reads=len(records))), flush=True)
    out = dict(checked=checked, positive=positive, records=records, complete_range='2<=k=R<=8, full kernel dimension one, all three ratios')
    return out
