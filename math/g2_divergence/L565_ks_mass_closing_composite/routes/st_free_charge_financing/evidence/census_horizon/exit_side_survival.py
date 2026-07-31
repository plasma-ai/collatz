"""Price the EXIT-SIDE route that the graved-leg saturation finding opens.

Finding D says no words-times-exits census can give (DECAY).  The exit side has
no such obstruction, because there the object is a FRACTION of a set of size
2^(j-1), not a count of words:

  (EXIT-SIDE CENSUS)  bound the number of odd x in B_j whose forward Syracuse
  excursion below 2^j stays above 2^(j-K) for at least T steps before returning,
  K = ceil(4 log2 j), T > Theta_eps(j).

The Terras/Lemma-T correspondence makes this exact rather than heuristic: for
each odd residue class mod 2^E there is exactly one valuation word, so the
census counts W_j(g,E) PARTITION the 2^(j-1) odd exits of B_j -- which is
precisely the structure L341(iii) forgets when it multiplies a word count by a
per-word cap.

What is measured here: the per-step survival ratio of the confined excursion,
    S(T) = #{sampled exits whose excursion is still inside [2^(j-K), 2^j)
             after T steps},
against the PREDICTED per-step cost 2^(-0.07839) = 0.94714, where 0.07839 is
L341(v)'s own certified entropy-drift constant (log2 3 - 1.50658 >= 0.07838
bits per gap-step).  A match means the exit-side survival decays at exactly the
rate Finding C needs, i.e. (DECAY) with c = 0.07839.

Deterministic: a fixed LCG, no `random` module dependence on version.
"""
from fractions import Fraction

def ceil_log2_pos(n):
    return (n - 1).bit_length()

def v2(n):
    return (n & -n).bit_length() - 1

class LCG:                                  # deterministic, version-independent
    def __init__(self, seed):
        self.s = seed & ((1 << 64) - 1)
    def next(self, bits):
        out = 0
        while bits > 0:
            self.s = (self.s * 6364136223846793005 + 1442695040888963407) \
                     & ((1 << 64) - 1)
            take = min(bits, 32)
            out = (out << take) | ((self.s >> 32) & ((1 << take) - 1))
            bits -= take
        return out

def survival(j, samples, tmax, seed):
    """S[T] = # sampled odd exits still confined in [floor, 2^j) after T steps."""
    lo = 1 << j
    K = ceil_log2_pos(j**4)
    floor = 1 << max(j - K, 0)
    rng = LCG(seed)
    S = [0] * (tmax + 1)
    returned = dipped = 0
    for _ in range(samples):
        x = lo + 1 + 2 * (rng.next(j) % ((lo // 2) - 1))     # odd, in B_j
        t = 3 * x + 1
        y = t >> v2(t)
        if y >= lo:                       # never left B_j: not a down-window
            continue
        steps = 0
        while True:
            if y < floor:
                dipped += 1
                break
            if y >= lo:
                returned += 1
                break
            steps += 1
            if steps > tmax:
                break
            S[steps] += 1
            t = 3 * y + 1
            y = t >> v2(t)
    return S, K, floor, returned, dipped

PREDICTED = Fraction(94714, 100000)          # 2^-0.07839, to five places
print("predicted per-step survival cost 2^-0.07839 = 0.94714")
print("  (0.07839 = log2 3 - 1.50658, L341(v)'s certified entropy drift)")
print()
for j, samples, tmax in ((60, 40000, 60), (100, 40000, 100), (200, 20000, 120)):
    S, K, floor, ret, dip = survival(j, samples, tmax, seed=20260731 + j)
    print(f"j={j}  K=ceil(4 log2 j)={K}  dip floor=2^{max(j-K,0)}  "
          f"samples={samples}  returned={ret} dipped={dip}")
    # measured geometric rate over the usable range (S >= 200 for stability)
    usable = [T for T in range(1, tmax) if S[T] >= 200 and S[T + 1] > 0]
    if len(usable) >= 9:
        # drop the initial transient: fit the rate on the last third only
        cut = usable[len(usable) * 2 // 3]
        a, b = cut, usable[-1]
        rate = (Fraction(S[b], S[a])) ** Fraction(1, b - a)
        # Fraction**Fraction is not exact; do it in floats for the display only
        r = (S[b] / S[a]) ** (1.0 / (b - a))
        print(f"  survival S(T): T={a}:{S[a]}  ...  T={b}:{S[b]}")
        print(f"  measured per-step ratio over T in [{a},{b}]: {r:.5f}"
              f"   (predicted 0.94714)")
        print(f"  measured per-step cost -log2(ratio) = "
              f"{-(r and __import__('math').log2(r)):.5f} bits"
              f"   (predicted 0.07839)")
        theta = -((-j * 100000) // 150658)
        print(f"  extrapolated cost at Theta_eps(j)={theta} steps: "
              f"2^-{-__import__('math').log2(r)*theta:.1f}  "
              f"(needed for j^-4: 2^-{4*(j.bit_length()-1):.1f})")
    else:
        print(f"  survival exhausted too fast to fit: S[1..10]={S[1:11]}")
    print()
print("NOTE ON SCOPE: this is a sampled rate MEASUREMENT of the confined-")
print("excursion survival, not a proof and not an asymptotic.  Its value is")
print("that the measured per-step cost can be compared with L341(v)'s own")
print("certified drift constant, which is the constant (DECAY) needs.")
