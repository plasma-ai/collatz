# Probe 3: the reach functional C(w) on a random {P,Q} fence word, exactly.
# C-hat(w, Kmax) = max over K <= Kmax of [K - log2(seed-1 envelope at collision end)],
# using the word's exact clock: envelope log2 Phi_1(n) ~ log2(1+Sbar) + (O_n*log2(3) - n).
# All decisions by exact integer comparisons on 3^O vs 2^: we report the exact
# integer floor of the exponent margin: K such that 2^K + 2 > (M+1)*3^{O_j}/2^{j}*(1+Sbar)
# is guaranteed when K >= 1 + O_j*log2(3) - j + log2(M+1) + log2(1+Sbar).
# We compute the exact largest M-bit reach per K: reach(K) = K - 1 - ceil_log2_margin(j).
import random

B3 = [1,0] + [1,1,0]*3
B4 = [1,0] + [1,1,0]*4
P = B3 + B4
Q = B4 + B3

def word_from_macros(bits):
    w = []
    for b in bits:
        w += (Q if b else P)
    return w

def first_collision_end(w, K):
    seen = {}
    for i in range(0, len(w)-K+1):
        f = tuple(w[i:i+K])
        if f in seen:
            return i  # second-occurrence start position j
        seen[f] = i
    return None

rng = random.Random(7)
macros = [rng.getrandbits(1) for _ in range(20000)]  # 500k letters
w = word_from_macros(macros)
# prefix odd counts
O = [0]
for c in w:
    O.append(O[-1] + c)

# exact exponent margin at position j: need K >= log2(3^{O_j}) - j + log2(M+1) + const
# log2(3^{O_j}) exactly bracketed by integer comparisons: use bit_length of 3^{O_j}.
import math
print("K | collision end j | 3-exponent O_j | exact bits(3^O_j)-1-j | reach(K) = K - that - 3")
best = -10**9
for K in (40, 60, 80, 100, 120, 150, 200, 260, 320, 400, 500):
    j = first_collision_end(w, K)
    if j is None:
        print(K, "no collision within 500k letters")
        continue
    val = 3**O[j]
    excess = val.bit_length() - 1 - j   # floor(log2 3^{O_j}) - j
    reach = K - excess - 3              # bits of seed M killable at this K (conservative)
    best = max(best, reach)
    print(K, j, O[j], excess, reach)
print("best reach over probed K (bits of seed):", best)
