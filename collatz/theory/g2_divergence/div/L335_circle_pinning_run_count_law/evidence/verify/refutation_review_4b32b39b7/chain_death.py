from fractions import Fraction as Fr
def gamma(j): return Fr(2**(j+2)-1, 3)
def pre(j, y):
    lo, hi = Fr(2**j), Fr(2**(j+1)); g = gamma(j)
    x1 = Fr(2*y-1, 3)
    if lo <= x1 < g: return x1
    x2 = Fr(4*y-1, 3)
    if g <= x2 < hi: return x2
    return None
for j in (2, 3, 5, 4, 6, 7):
    p = gamma(j); k = 0; seen = {p}
    while True:
        q = pre(j, p)
        if q is None:
            gap = (3*2**(j-1) + Fr(1,4), 3*2**(j-1) + Fr(1,2))
            print(f"j={j}: chain dies at level {k} (point {p} has no preimage; in gap {gap[0]}<= p <{gap[1]}: {gap[0] <= p < gap[1]}); |S_m| = {k+2} for m >= {k+1}")
            break
        if q in seen:
            print(f"j={j}: chain becomes periodic at level {k+1}"); break
        seen.add(q); p = q; k += 1
        if k > 200: print(f"j={j}: chain alive past level 200"); break
