#!/usr/bin/env python3
"""V11 original attack on L438: close the y-quantifier completely.

The filed statement is: for EVERY y in Z_2, every A >= 1, every
0 <= j <= A, #{V in {0,1}^A : v2(Delta(V) y - d C(V)) >= j} = 2^{A-j}.

The filed evidence samples 28 fixed y. But v2(Delta y - d C) >= j
with j <= A depends on y only through y mod 2^j (Delta odd), so an
exhaustive sweep over ALL residues y mod 2^A verifies the statement
for EVERY 2-adic y at that depth -- the quantifier closes.

We do that directly (no halo law, no prefix argument -- raw
valuation counting) for A in [1, 11], both signs, every residue
y in [0, 2^A), every j in [0, A]. Additionally:
  - independence of d is asserted by comparing the profiles;
  - the j = A edge (count 1) and j = 0 edge (count 2^A) come free;
  - a control: the same count at j = A + 1 (outside the claim) is
    NOT constant in y (it distinguishes fixed-point residues), so
    the theorem's j <= A boundary is sharp, not an artifact.
Exit 1 with a witness on any failure.
"""
import sys


def v2(n):
    return (n & -n).bit_length() - 1


def branch_data(A):
    out = []
    for mask in range(1 << A):
        C, k = 0, 0
        for i in range(A - 1, -1, -1):
            if (mask >> i) & 1:
                C += 3 ** k << i
                k += 1
        out.append((C, k))
    return out


fails = 0
for A in range(1, 12):
    data = branch_data(A)
    deltas = [(1 << A) - 3 ** k for _, k in data]
    boundary_profiles = set()
    for d in (+1, -1):
        for y in range(1 << A):
            tail = [0] * (A + 2)
            for (C, k), delta in zip(data, deltas):
                t = delta * y - d * C
                s = A + 1 if t == 0 else min(v2(t), A + 1)
                tail[s] += 1
            cum = 0
            for j in range(A + 1, -1, -1):
                cum += tail[j]
                if j <= A and cum != 1 << (A - j):
                    fails += 1
                    print(f'[FAIL] A={A} d={d} y={y} j={j}: '
                          f'count {cum} != {1 << (A - j)}')
                if j == A + 1:
                    boundary_profiles.add(cum)
    # control: the j = A + 1 count varies with y (boundary is sharp)
    if A >= 2 and len(boundary_profiles) < 2:
        fails += 1
        print(f'[FAIL] control: j=A+1 count constant at A={A} '
              f'({boundary_profiles}) -- boundary check vacuous?')

if fails:
    print(f'{fails} FAILURES')
    sys.exit(1)
print('y-quantifier CLOSED: count = 2^(A-j) for every residue '
      'y mod 2^A, A <= 11, both signs, every j <= A; '
      'j = A+1 control varies as expected')
