#!/usr/bin/env python3
"""The x-free identity of fixed-conductor closure demands.

Claim.  For every parity word eps (A steps, K odd), b_A(eps) - S(eps) = 2^A-3^K
identically; and if eps is the parity word of ANY integer x (either sign) with
T^A(x) = x, then S = x*Delta and b_A = (x+1)*Delta.  Hence for every d | Delta,
both S = 0 and b_A = 0 mod d hold for every closing word, with NO dependence on
x -- so a fixed congruence mod d|Delta consumes no sign information and is
satisfied by the 3n-1 (negative-x) completions verbatim.
"""
from __future__ import annotations

ok = True
cases = 0
plus_hits, minus_hits = [], []

def word_of(x0: int, A: int) -> tuple[int, ...]:
    """Parity word of the shortcut orbit of x0 (works for negative x too)."""
    bits, x = [], x0
    for _ in range(A):
        bits.append(x & 1)
        x = (3 * x + 1) // 2 if x % 2 != 0 else x // 2
    return tuple(bits), x

for A in range(1, 15):
    for raw in range(1 << A):
        bits = tuple((raw >> i) & 1 for i in range(A))
        K = sum(bits)
        b = S = 0
        for i, odd in enumerate(bits):
            if odd:
                b, S = 3 * b, 3 * S + (1 << i)
            else:
                b += 1 << i
        D = (1 << A) - 3**K
        ok &= (b - S == D)
        cases += 1
        if D != 0 and S % D == 0:
            x = S // D
            ok &= (b == (x + 1) * D)
            # confirm x really closes with this word (x may be negative)
            w, back = word_of(x, A)
            if back == x and w == bits and x not in (0,):
                (plus_hits if x > 0 else minus_hits).append((A, K, D, x))

print(f"identity b_A - S = 2^A - 3^K on all {cases} words: {'PASS' if ok else 'FAIL'}")
print(f"closing words with x > 0 (3n+1 side):  {len(plus_hits)}")
print(f"closing words with x < 0 (3n-1 twin): {len(minus_hits)}")
print("sample positive:", sorted(set(plus_hits))[:6])
print("sample negative:", sorted(set(minus_hits))[:6])

# The demand is satisfied on BOTH sides for every divisor of Delta.
bad = 0
shown = []
for (A, K, D, x) in sorted(set(plus_hits + minus_hits)):
    b = (x + 1) * D
    for d in range(2, abs(D) + 1):
        if abs(D) % d == 0 and b % d != 0:
            bad += 1
    divs = [d for d in range(2, abs(D) + 1) if abs(D) % d == 0]
    if divs:
        shown.append((A, K, D, x, divs[:4]))
print(f"closing words violating 'b_A = 0 mod d' for some d | Delta: {bad}  (must be 0)")
print("cells with a non-unit determinant and a known closing orbit:")
for row in shown[:10]:
    print("   A=%d K=%d Delta=%d x=%d divisors=%s" % row)
