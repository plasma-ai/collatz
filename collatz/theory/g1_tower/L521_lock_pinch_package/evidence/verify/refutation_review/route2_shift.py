"""Route 2 anchor-shift illustration: a window that is an eps-dip from
the original anchor s but NOT an eps-dip from the shifted anchor s'
(prefix [s, s') all even steps).  Shows the proof's 'finitely many
windows crossing the shift' sentence does not describe the transfer;
the honest transfer needs an eps shift or a prefix constant."""
from math import log2
L3 = log2(3)
def T(x): return (3*x+1)//2 if x & 1 else x//2
def orbit(x, H):
    xs=[x]
    for _ in range(H): xs.append(T(xs[-1]))
    return xs
def is_dip(O, N, p, q): return 3 ** (N*p + O*q) <= 1 << (N*q)
m = 10
xs = orbit((1 << m) * 27, 120)      # s = 0, s' = m (x = 27), prefix all even
assert xs[m] == 27
p, q = 1, 10
both = only_s = only_sp = 0
first = None
for Np in range(1, 111):
    O = sum(1 for x in xs[m:m+Np] if x & 1)
    d_s = is_dip(O, m + Np, p, q)   # window [s, s+m+Np] (prefix adds 0 odd steps)
    d_sp = is_dip(O, Np, p, q)      # window [s', s'+Np]
    if d_s and not d_sp:
        only_s += 1
        if first is None: first = (Np, O)
    elif d_s and d_sp: both += 1
    elif d_sp and not d_s: only_sp += 1
print("x_s = 2^10 * 27, s' = 10 (x=27), eps = 1/10:")
print("  windows that are dips from s but not from s':", only_s, "first (N', O) =", first)
print("  dips from both:", both, "; dips from s' only:", only_sp)
