# Spot checks at rung (84,53): dlog-free. Hover-origin anchor-cover
# membership, one-step unwinding identity, N5 anchor lift, pigeonhole
# counts. Exact stdlib arithmetic. Angle 02 survey probe.
from math import gcd

D7 = 3 ** 53 - 2 ** 84          # eps_7 = -1 (2^84 < 3^53)
assert D7 == 40432553845953101497907
F = [11, 467, 11979433, 657030219467]
p = 1
for f in F:
    p *= f
assert p == D7, "factorization"
phi = 1
for f in F:
    phi *= f - 1
P = 1146192361748037144810        # recorded ord_{D7}(2)
assert phi % P == 0 and phi // P == 32, phi // P
assert pow(2, P, D7) == 1
print("index [(Z/D7)*:<2>] = 32;  2^P == 1 verified;  gcd(K,index) = gcd(53,32) =", gcd(53, 32))
# gcd theorem consequence: ord([3]) | gcd(53,32) = 1  =>  3 in <2>.
# necessary consistency: 3^P == 1
assert pow(3, P, D7) == 1
# and 3^53 == 2^84 (mod D7) exactly (e_7 = -D7)
assert pow(3, 53, D7) == pow(2, 84, D7)
print("3 in <2> (theorem via gcd=1); 3^P==1 and 3^53==2^84 consistency: OK")

D6 = 2 ** 65 - 3 ** 41           # eps_6 = +1
assert D6 == 420491770248316829
RHO = (D7 * D6).bit_length()      # ceil(log2(D7*D6)) up to the exact-power case
print("rho_7 =", RHO)

Q = [1, 5, 13, 139, 7153, 5077565, 1738366812781, 420491770248316829]
K = 53
A6 = 65

# ---- one-step unwinding identity: D6^{-1} == 3^12 * 7153^{-1} * 2^{-65} (mod D7)
lhs = pow(D6, -1, D7)
rhs = (pow(3, 12, D7) * pow(7153, -1, D7) * pow(pow(2, 65, D7), -1, D7)) % D7
assert lhs == rhs
print("unwinding identity D6^-1 == 3^12 * 7153^-1 * 2^-65 (mod D7): OK")

# ---- anchor cover (forward): {eta * q * 3^gamma}, and membership scan
cover = {}
for q in Q:
    for eta in (1, -1):
        r0 = (eta * q) % D7
        for g in range(K):
            cover[r0] = (eta, q, g)
            r0 = (3 * r0) % D7
print("forward-cover residues:", len(cover))

inv2 = pow(2, -1, D7)

def scan(start, tag):
    hits = []
    x = start
    for d in range(0, RHO + 1):          # delta = -d (halvings)
        if x in cover:
            hits.append((-d, cover[x]))
        x = (x * inv2) % D7
    x = (start * 2) % D7
    for d in range(1, RHO + 1):          # delta = +d (doublings)
        if x in cover:
            hits.append((d, cover[x]))
        x = (x * 2) % D7
    print(f"{tag}: cover hits within |delta|<={RHO}:", hits if hits else "NONE (Zone II)")
    return hits

# hover origins sigma * 3^beta * D6^{-1}, beta = 0, both signs;
# also the mediant-translate reading (multiply by 2^{A6} first: step (19,12) IS a rung)
for sigma in (1, -1):
    b0 = (sigma * lhs) % D7
    scan(b0, f"hover origin sigma={sigma:+d}")
    bt = (b0 * pow(2, A6, D7)) % D7
    scan(bt, f"  same, mediant translate (+A6=65)")

# per the identity, b0 * 2^65 == 3^12 * 7153^{-1}: the translate lands on the
# INVERSE-anchor residue 3^12 * 7153^{-1}; check whether that is cover-form:
tI = (pow(3, 12, D7) * pow(7153, -1, D7)) % D7
print("3^12*7153^-1 in forward cover:", tI in cover)

# ---- N5 anchor at j=6 (convergent ladder): t* = 84 + 65 - 2 = 147, sigma = +1
tstar = 84 + 65 - 2
ystar = (pow(2, tstar, D7) * lhs) % D7
s = (ystar * D6 - 2 ** tstar) // D7
assert ystar * D6 - 2 ** tstar == s * D7
r = s % D6
lam = (s - r) // D6
print(f"N5 anchor: t* = {tstar} (rho_7 = {RHO}), y* = {ystar}")
print(f"  y* bits = {ystar.bit_length()} (D7 bits = {D7.bit_length()}), odd = {ystar % 2 == 1}, 2y*<D = {2*ystar < D7}")
print(f"  s bits = {s.bit_length()}, lift lambda = {lam} (|lambda| ~ 2^t*/(D7*D6) = {2**tstar // (D7*D6)})")
# joint-window/coefficient horizon: 3^b 2^t <= 2^c B D7 fails at the N5 anchor
# in its (b,t) = (K,A6-2) reading: 3^53 * 2^63 / D7 =
print("  coefficient excess 3^53*2^63/D7 =", (3**53 * 2**63) // D7, " ~ 2^", ((3**53 * 2**63) // D7).bit_length() - 1)

# ---- pigeonhole: anchored cosets <= 2*|Q| = 16 < 32 = index (with [3]=1)
print("anchored cosets <= 2*|Q_7| =", 2 * len(Q), "of index 32  =>  >= ", 32 - 2 * len(Q), "anchor-empty cosets")
print("Zone-I offset fraction <=", f"{(2*len(cover)*(2*RHO+1))/P:.3e}")
print("DONE 84_53")
