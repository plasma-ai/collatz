"""Exact finite-width indexing tests for the all-width window proof.

Compute multiplication-graph ranks modulo the prime 1000003 for binary
widths 1..7 and ternary widths 1..5. The explicit coboundary family in the
proof supplies the matching rational-rank upper bound. These finite checks
do not prove the all-width statement. Integer arithmetic; no inputs or
outputs on disk; full and --quick have identical coverage. A few seconds.
"""
from tools import Checker, evidence_parser

PRIME=1000003

def rank(rows):
    basis={}
    for row in rows:
        row={j:x%PRIME for j,x in row.items() if x%PRIME}
        while row:
            pivot=min(row)
            if pivot not in basis:
                scale=pow(row[pivot],-1,PRIME)
                basis[pivot]={j:x*scale%PRIME for j,x in row.items()}
                break
            scale=row[pivot]
            for j,x in basis[pivot].items():
                y=(row.get(j,0)-scale*x)%PRIME
                if y: row[j]=y
                else: row.pop(j,None)
    return len(basis)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    checker.check('modulus is prime', all(PRIME % d for d in range(2, 1001)))
    for b, a, last in ((2, 3, 7), (3, 2, 5)):
        for k in range(1, last + 1):
            B, N = b**k, a*b**(k-1)
            rows = []
            for ell in range(a * B):
                row = {}
                for j, c in ((ell % B, 1), (ell // a, -1),
                             (B + ell // b, -1), (B + ell % N, 1)):
                    row[j] = row.get(j, 0) + c
                rows.append(row)
            observed = rank(rows)
            expected = B + N - b**(k-1) - 1
            checker.check(f'base {b}, width {k}, exact finite nullity {b**(k-1)}',
                          observed == expected,
                          f'modular rank {observed}, required {expected}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
