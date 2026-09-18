"""Grader spot-check for L12: brute-force preimage sets by an
independent route (direct enumeration over candidate n in a window
that provably contains every preimage), then re-derive the two
load-bearing steps symbolically over residue classes."""
import sys

def C(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1

def brute_preimages(m):
    # Any preimage n satisfies n = 2m (even) or n = (m-1)/3 < m (odd),
    # so n <= 2m; scan [1, 2m] directly.
    return {n for n in range(1, 2 * m + 1) if C(n) == m}

def closed_form(m):
    s = {2 * m}
    if m % 6 == 4:
        s.add((m - 1) // 3)
    return s

N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
bad = [m for m in range(1, N + 1) if brute_preimages(m) != closed_form(m)]
print(f'step 1+2 (set formula, brute vs closed form, m<=N={N}): mismatches={bad[:5]}')
assert not bad

# Consequence (A) on brute sets
for m in range(1, N + 1):
    P = brute_preimages(m)
    assert len(P) in (1, 2)
    assert (len(P) == 2) == (m % 6 == 4)
    if len(P) == 2:
        assert m % 2 == 0 and m % 3 == 1
        odd = (m - 1) // 3
        assert odd in P and odd % 2 == 1 and odd >= 1 and odd != 2 * m
    if m % 2 == 1 or m % 3 == 0:
        assert len(P) == 1
print('consequence (A) on brute sets: ok')

# Consequence (B) on brute sets
table = {4: 1, 10: 3, 16: 5}
for m in range(1, N + 1):
    if m % 6 == 4:
        odd = (m - 1) // 3
        assert m % 18 in table
        assert odd % 6 == table[m % 18]
print('consequence (B) on brute sets: ok')

# Symbolic re-derivation over residue classes (covers ALL m):
# Odd branch: n odd, 3n+1 = m. Over n mod 2 and m mod 6:
#   n = 2t+1  ->  m = 6t+4, so m ≡ 4 (mod 6). Conversely m = 6t+4, t>=0
#   -> (m-1)/3 = 2t+1 odd >= 1.  Check residues exhaustively:
for r in range(6):
    # does some odd n give m ≡ r mod 6?  3n+1 mod 6 for odd n: n ≡ 1,3,5 mod 6 -> 4,10,16 mod 18 -> all ≡ 4 mod 6
    realized = any((3 * n + 1) % 6 == r for n in (1, 3, 5))
    assert realized == (r == 4), r
    # the trap m ≡ 1 mod 6: (m-1)/3 is an integer but even
    if r == 1:
        for t in range(0, 50):
            m = 6 * t + 1
            n = (m - 1) // 3
            assert n == 2 * t and (n == 0 or C(n) != m)
print('symbolic odd-branch residue argument: ok (only r=4 realized; r=1 trap confirmed)')

# Corollary B symbolically: m = 18s + r, r in {4,10,16}; n = 6s + (r-1)/3
for r in (4, 10, 16):
    assert (r - 1) % 3 == 0
    n_res = ((r - 1) // 3) % 6
    assert n_res == table[r]
# completeness of residue list: residues mod 18 that are 4 mod 6
assert sorted(r for r in range(18) if r % 6 == 4) == [4, 10, 16]
# modulus 18 not vacuous: m=4 -> n=1, m=10 -> n=3
assert (4 - 1) // 3 % 6 == 1 and (10 - 1) // 3 % 6 == 3
print('Corollary B symbolic: ok')
# edge cases
assert brute_preimages(1) == {2}
assert brute_preimages(4) == {8, 1}
assert brute_preimages(7) == {14}
print('edge cases m=1,4,7: ok')
print('ALL GRADER CHECKS PASS')
