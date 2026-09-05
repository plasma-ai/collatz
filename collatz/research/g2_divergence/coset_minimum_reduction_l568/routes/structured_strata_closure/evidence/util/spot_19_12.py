# Spot checks at rung (19,12): anchor inventory, hover-origin zone,
# anchor-origin exponent lemma, N5 anchor location and lift.
# Exact stdlib arithmetic throughout. Angle 02 survey probe.

D = 7153            # |2^19 - 3^12|
A, K = 19, 12
Dprev, Aprev, Kprev = 13, 8, 5
P = 1705            # recorded ord_D(2)
RHO = 17            # recorded rho_3 = ceil(log2(D*Dprev)): log2(92989)=16.5 -> 17
Q = [1, 5, 13, 139] # Q_3 = {1} u {D_1=5, D_2=13} u {e_3=139}; steps (2,1),(3,2) have e=1

assert pow(2, P, D) == 1
for r in [5, 11, 31, 155, 341]:  # maximal proper divisors of 1705 = 5*11*31
    if P % r == 0:
        assert pow(2, P // r, D) != 1, r
print("ord_D(2) = 1705 certified")

# full dlog table for <2> mod D (P = 1705, trivial)
dlog = {}
x = 1
for t in range(P):
    dlog[x] = t
    x = (2 * x) % D
assert x == 1

def in2(u):
    return (u % D) in dlog

# ---- basic pins
assert in2(3), "3 in <2>?"
print("dlog(3) =", dlog[3 % D])
assert in2(13)
print("dlog(13) =", dlog[13])
inv13 = pow(13, -1, D)
print("13^-1 =", inv13, " dlog =", dlog.get(inv13))
print("139 in <2>:", in2(139), " dlog:", dlog.get(139 % D))

# gcd theorem: ord([3]) | gcd(K, index); index = phi/P
phi = (23 - 1) * (311 - 1)   # 7153 = 23 * 311
assert 23 * 311 == D
index = phi // P
assert phi % P == 0
print("index =", index, " gcd(K,index) =", __import__('math').gcd(K, index))

# ---- coset keys and anchor inventory per coset
# units partitioned by <2>-coset; keys = least representative
seen = set()
cosets = {}
for b in range(1, D):
    if b in seen or __import__('math').gcd(b, D) != 1:
        continue
    orb = set()
    x = b
    for _ in range(P):
        orb.add(x)
        x = (2 * x) % D
    key = min(orb)
    cosets[key] = orb
    seen |= orb
print("coset keys:", sorted(cosets))

# anchors: eta*q*3^gamma (eta=+-1, q in Q, 0<=gamma<K) sorted into cosets
anchors = {k: [] for k in cosets}
for q in Q:
    for eta in (1, -1):
        for g in range(K):
            r = (eta * q * pow(3, g, D)) % D
            for k, orb in cosets.items():
                if r in orb:
                    anchors[k].append(((eta, q, g), r))
for k in sorted(cosets):
    print(f"key {k}: {len(anchors[k])} anchors")

# dlogs of anchors per coset (relative dlog within coset: dlog of r*key^-1)
def coset_dlog(r, key):
    return dlog[(r * pow(key, -1, D)) % D]

lam = {k: sorted({coset_dlog(r, k) for _, r in anchors[k]}) for k in cosets}

def cyc_dist(a, b):
    d = abs(a - b) % P
    return min(d, P - d)

def zone_dist(r, key):
    t = coset_dlog(r, key)
    return min(cyc_dist(t, l) for l in lam[key]) if lam[key] else None

# ---- hover origins: sigma*3^beta*Dprev^-1, beta=0
for sigma in (1, -1):
    b0 = (sigma * inv13) % D
    key = [k for k, orb in cosets.items() if b0 in orb][0]
    print(f"hover origin sigma={sigma:+d}: residue {b0}, key {key}, "
          f"zone distance {zone_dist(b0, key)} (rho={RHO})")

# supplemental origins are the keys themselves
for k in sorted(cosets):
    print(f"key {k} origin zone distance: {zone_dist(k, k)}")

# ---- recorded plus-hover census below D/64 (zone_ii_statement, key-1 offsets)
census = {1:370, 3:1082, 9:89, 13:740, 25:261, 27:801, 35:963, 39:1452,
          47:1690, 49:1665, 73:779, 75:973, 81:1513, 105:1675}
b0 = inv13  # plus-hover origin, key 1
for y, t_rec in census.items():
    t = (dlog[y] - dlog[b0]) % P
    assert t == t_rec, (y, t, t_rec)
print("census offsets reproduced exactly (14/14) from dlog table")
zII = {y: zone_dist(y, 1) for y in census}
print("zone distances of census heads:", zII)

# ---- anchor-origin exponent lemma spot check on Zone-II heads (key 1)
# for each Zone-II head y and anchor a in key 1: minimal presentation
# exponent i = (dlog y - dlog a) mod P must be >= zone distance; and
# every SMOOTH presentation y = a*2^i - 3^beta*D found in range obeys i >= rho+1.
zone2 = [y for y, d in zII.items() if d > RHO]
print("Zone-II heads:", zone2)
viol = []
smooth_found = []
for y in zone2:
    dzy = zone_dist(y, 1)
    for (_, r) in anchors[1]:
        i0 = (dlog[y] - dlog[r]) % P
        if i0 < dzy:
            viol.append((y, r, i0, dzy))
        # smooth presentations with beta <= 40, i <= 2P (exact scan)
        for beta in range(0, 41):
            z = y + (3 ** beta) * D
            if z % r == 0:
                w = z // r
                if w & (w - 1) == 0:  # power of two
                    i = w.bit_length() - 1
                    smooth_found.append((y, r, i, beta, i >= RHO + 1))
print("lemma violations (must be empty):", viol)
print("smooth presentations from anchors (y, a, i, beta, i>=rho+1):")
for row in smooth_found:
    print("  ", row)

# a NON-anchor origin with a small-exponent presentation of a Zone-II head
# (shows the anchor hypothesis is load-bearing): take y Zone II, use origin
# a = y*2^-3 (three halvings back), then y = a*2^3 - 0*D unless wrap; look for
# a wrap case: y = a*2^i - m*D with small i and a NOT an anchor.
demo = []
for y in zone2:
    for i in range(1, RHO + 1):
        # a*2^i = y + m*D, choose m = 1
        z = y + D
        if z % (2 ** i) == 0:
            a = z // (2 ** i)
            if 0 < a < D and __import__('math').gcd(a, D) == 1 and a % 2 == 1:
                d_a = zone_dist(a, 1) if a in cosets.get(1, set()) else None
                demo.append((y, a, i, 1, d_a))
print("small-exponent presentations from NON-anchor origins (y, a, i, m, zonedist(a)):")
for row in demo[:8]:
    print("  ", row)

# ---- N5 anchor: rho_j == (-1)^j 2^(p_j+p_{j-1}-2) Dprev^-1 (mod D), j=4
tstar = A + Aprev - 2
yN5 = (pow(2, tstar, D) * inv13) % D
print(f"N5 anchor offset t* = {tstar}, value y* = {yN5}")
s = (yN5 * Dprev - 2 ** tstar) // D
assert yN5 * Dprev - 2 ** tstar == s * D
r = s % Dprev
lamb = (s - r) // Dprev
print(f"  s = {s} (predicted -rho_3), r = {r}, lift lambda = {lamb}")
# rho_3, rho_4 from standard words: s_0=(1), s_1=(2), s_2=s_1 s_0, s_3=s_2^2 s_1, s_4=s_3^2 s_2
# rho(uv) = 3^|v| rho(u) + 2^{E_u} rho(v); rho((e)) = 1 for single letter? use recursion base:
# For a single-letter word (e), the orbit x -> (3x+1)/2^e: rho = 1 (BS numerator), D = 2^e - 3.
def rho_concat(u, v):
    (ru, Eu, lu), (rv, Ev, lv) = u, v
    return (3 ** lv * ru + 2 ** Eu * rv, Eu + Ev, lu + lv)
s0 = (1, 1, 1)          # word (1)
s1 = (1, 2, 1)          # word (2)
s2 = rho_concat(s1, s0)             # a_2 = 1: s_2 = s_1 s_0
s3 = rho_concat(rho_concat(s2, s2), s1)   # a_3 = 2: s_3 = s_2^2 s_1
s4 = rho_concat(rho_concat(s3, s3), s2)   # a_4 = 2: s_4 = s_3^2 s_2
print("  rho_3 =", s3[0], "(E,q)=", s3[1:], " rho_4 =", s4[0], "(E,q)=", s4[1:])
assert s3[1:] == (8, 5) and s4[1:] == (19, 12)
assert s4[0] % D == yN5, (s4[0] % D, yN5)
q4 = (s4[0] - yN5) // D   # reduction quotient of rho_4 at D
assert s == -(s3[0] + Dprev * q4), (s, s3[0], q4)
print(f"  exact coefficient law: s = -(rho_3 + Dprev*floor(rho_4/D)) = -({s3[0]} + 13*{q4})")
print("  N2 Wronskian check:", s4[0] * 13 - s3[0] * (2**19 - 3**12) == 2 ** tstar)
# affine decomposition 2^25 == 3^12 * 2^6 (mod D)
assert pow(2, tstar, D) == (pow(3, K, D) * pow(2, Aprev - 2, D)) % D
print("  affine decomposition 2^t* == 3^K * 2^(Aprev-2) (mod D): OK")
# N5 anchor's zone distance and chain-head status
print("  y* odd:", yN5 % 2 == 1, " 2y*<D:", 2 * yN5 < D,
      " zone distance:", zone_dist(yN5, 1))
print("DONE 19_12")
