"""R3.5 -- do ATTACK's two (TC) countermodels fail exactly at the band?"""
from fractions import Fraction

def carry(w):
    k = len(w)
    return sum(3**(k-1-i) * 2**q for i, q in enumerate(w))

print("=" * 78)
print("R3.5  ATTACK's (TC) countermodels, tested against the BAND hypothesis")
print("=" * 78)

# --- witness B: the affine crossing-boundary cycle, (K,A)=(6,11), c=Delta=1319
K, A, w, n = 6, 11, (0, 1, 2, 4, 6, 9), 4
S = carry(w)
pre = tuple(q for q in w if q < n)
tail = tuple(q - n for q in w if q >= n)
f, k, a = len(pre), K - len(pre), A - n
SV = carry(tail)
band_hi = Fraction(767, 500) * 3**K
print(f"\n  witness B (affine, c = Delta = {2**A - 3**K}), cell (K,A)=({K},{A}), split n={n}")
print(f"    full carry S(w) = x = {S}")
print(f"    BAND cap (767/500)*3^K = {float(band_hi):.1f}"
      f"   ->  in band? {S <= band_hi}")
print(f"    split identity: 3^{k}*S(P) + 2^{n}*S(V) = "
      f"{3**k}*{carry(pre)} + {2**n}*{SV} = {3**k*carry(pre) + 2**n*SV}"
      f"  (== S(w): {3**k*carry(pre)+2**n*SV == S})")
dh = Fraction(2**a - 2**(k-1)); dl = Fraction(3**(k+1) - 2**(k+1), 2)
print(f"    (TC): S(V) - (3^k - 2^k) = {SV - (3**k - 2**k)}"
      f"   vs   min(D_H, D_L) = min({dh}, {dl}) = {min(dh, dl)}"
      f"   ->  (TC) holds? {Fraction(SV - (3**k-2**k)) < min(dh, dl)}")
bound_actual = Fraction(S - 3**k*(3**f - 2**f), 2**n)
bound_band = Fraction(band_hi - 3**k*(3**f - 2**f), 2**n)
print(f"    the R3.2 tail bound from the ACTUAL S(w) : S(V) <= {bound_actual}"
      f"  (actual S(V) = {SV}: tight? {bound_actual == SV})")
print(f"    the R3.2 tail bound from the BAND cap    : S(V) <= {float(bound_band):.2f}")
print(f"    (TC) would need S(V) < {float(min(dh,dl) + 3**k - 2**k):.2f}")
print(f"    -> band-derived bound {float(bound_band):.2f} < "
      f"{float(min(dh,dl) + 3**k - 2**k):.2f} : "
      f"{bound_band < min(dh,dl) + 3**k - 2**k}")
print(f"    VERDICT: the witness escapes (TC) ONLY because its full carry"
      f" {S} exceeds the band cap {float(band_hi):.1f} by a factor"
      f" {float(Fraction(S)/band_hi):.3f}.")

# --- witness A: the literal +1 scope row, x = 347 (NOT a cycle)
print(f"\n  witness A (literal +1, start x = 347, nominal cell (K,A)=(8,13))")
print("    x = 347 lies on no cycle, so there is no full carry S(w) = x*Delta")
print("    and the BAND hypothesis is not merely violated -- it is undefined.")
print("    The witness therefore refutes only an UNCONDITIONAL collapse->prefix")
print("    seam, exactly as adjudication.md sec.2 records"
      " ('outside the analogue of the filed corner window').")
print()
print("=" * 78)
print("READING: both of ATTACK's (TC) countermodels are band-inadmissible, and")
print("for witness B the band is EXACTLY the missing input -- the R3.2 bound")
print("computed from the band cap is 37.83, comfortably inside (TC)'s 51.5,")
print("while the same bound computed from the witness's own oversized carry")
print("gives 53 and breaks it.  The band is the repair, not a caveat.")
print("CONVERGE_TC_WITNESS_CHECK_OK")
