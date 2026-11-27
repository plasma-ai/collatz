"""Try to make the positive cone empty via a low-degree negative rational fit."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import mixed

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
q = F(2**63, 3**40)


def check(ok, why):
    mixed.require(ok, why)


def bm(seq):
    c, old, degree, delay, discrepancy = [F(1)], [F(1)], 0, 1, F(1)
    for n, sn in enumerate(seq):
        delta = sn + sum((c[i]*seq[n-i] for i in range(1, degree+1)), F(0))
        if delta == 0:
            delay += 1
            continue
        before = c[:]
        factor = delta/discrepancy
        c += [F(0)]*max(0, len(old)+delay-len(c))
        for i, x in enumerate(old):
            c[i+delay] -= factor*x
        if 2*degree <= n:
            degree, old, discrepancy, delay = n+1-degree, before, delta, 1
        else:
            delay += 1
    return c, degree


def evaluate(coeffs):
    acc = F(0)
    for x in reversed(coeffs):
        acc = acc*q+x
    return acc


def main():
    records, negatives, zeros = [], [], []
    for r in (5, 6, 7, 8):
        row = dict(r=r, prefixes=0, low_degree=0, binary_extensions=0, negative=0, zero_denominator=0)
        for tail in product((0,1), repeat=2*r):
            seq = [1, *tail]
            c, deg = bm(seq)
            row['prefixes'] += 1
            if deg > r:
                continue
            row['low_degree'] += 1
            check(all(sum((c[i]*seq[n-i] for i in range(deg+1)), F(0)) == 0
                      for n in range(deg, len(seq))), "fitted recurrence is exact")
            while len(seq) < 3*r+1:
                nxt = -sum((c[i]*seq[-i] for i in range(1, deg+1)), F(0))
                if nxt not in (0,1):
                    break
                seq.append(int(nxt))
            if len(seq) != 3*r+1:
                continue
            row['binary_extensions'] += 1
            p = [sum((c[i]*seq[n-i] for i in range(n+1)), F(0)) for n in range(deg)]
            den, num = evaluate(c), evaluate(p)
            if den == 0:
                row['zero_denominator'] += 1
                zeros.append(dict(r=r, bits=seq, Q=list(map(str,c)), P=list(map(str,p))))
            elif den*num <= 0:
                row['negative'] += 1
                negatives.append(dict(r=r, bits=seq, Q=list(map(str,c)), P=list(map(str,p)), value=str(num/den)))
        records.append(row)
        (OUTPUT / "rational_prefix.json").write_text(json.dumps(dict(records=records, negatives=negatives,
                                                               zero_denominators=zeros), indent=2)+'\n')
        print(row, flush=True)


if __name__ == '__main__':
    main()
