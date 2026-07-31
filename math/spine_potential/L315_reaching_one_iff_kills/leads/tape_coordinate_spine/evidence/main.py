"""CONVERGE 61.2 -- numeric corroboration for the TAPE FORMS of the three
shells (sections 5 and 6 of `Minimal.lean`).

The theorems are kernel-checked; these checks guard the rendered-vs-intended
statement, which no build can check.

The cycle side is the classical cylinder equation read on a periodic word:
for a p-periodic word w, a realizing seed satisfies
    n (2^p - 3^{O_p}) = C_p,          C_0 = 0, C_{N+1} = 3^{w_N} C_N + w_N 2^N
so the word admits a NATURAL seed exactly when 2^p > 3^{O_p} and
(2^p - 3^{O_p}) divides C_p.  `L526TapeForm` says the only such words with a
POSITIVE seed are those of 1 and 2.
"""

FAIL = []


def check(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  {detail}" if detail else ""))
    if not ok:
        FAIL.append(name)


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def carry_and_ones(bits):
    C, O = 0, 0
    for N, b in enumerate(bits):
        C = 3 ** b * C + b * 2 ** N
        O += b
    return C, O


# ---------------------------------------------------------------- check 1
# The words of 1 and 2 are 2-periodic and solve the cycle equation with
# seeds 1 and 2.
def word_of(n, length):
    bits, x = [], n
    for _ in range(length):
        bits.append(x % 2)
        x = T(x)
    return bits


w1, w2 = word_of(1, 8), word_of(2, 8)
ok = (w1 == [1, 0] * 4 and w2 == [0, 1] * 4)
C1, O1 = carry_and_ones(w1[:2])
C2, O2 = carry_and_ones(w2[:2])
n1 = C1 / (2 ** 2 - 3 ** O1)
n2 = C2 / (2 ** 2 - 3 ** O2)
check("L526 tape boundary: wordOf 1 = (10)*, wordOf 2 = (01)*, 2-periodic",
      ok, f"w1 = {w1[:4]}, w2 = {w2[:4]}")
check("L526 tape boundary: the cycle equation returns seeds 1 and 2",
      (n1, n2) == (1.0, 2.0), f"C_2/(2^2-3^O_2) = {n1} and {n2}")


# ---------------------------------------------------------------- check 2
# Census: over every binary word of period p <= 16, the only ones admitting a
# POSITIVE natural seed are the rotations/repetitions of (10).  (This is the
# classical short-period cycle census, read entirely on the word side.)
def periodic_census(PMAX):
    found = {}
    for p in range(1, PMAX + 1):
        for mask in range(2 ** p):
            bits = [(mask >> i) & 1 for i in range(p)]
            C, O = carry_and_ones(bits)
            den = 2 ** p - 3 ** O
            if den <= 0:
                continue
            if C % den:
                continue
            n = C // den
            if n >= 1:
                found.setdefault(n, []).append((p, tuple(bits)))
    return found


found = periodic_census(16)
check("L526 tape form census: periods 1..16 admit only the seeds 1 and 2",
      set(found) == {1, 2},
      f"positive integral seeds found = {sorted(found)}; "
      f"witness periods for 1 = {sorted({p for p, _ in found.get(1, [])})[:4]}, "
      f"for 2 = {sorted({p for p, _ in found.get(2, [])})[:4]}")

# and each found word really is the parity word of its seed
bad = 0
for n, ws in found.items():
    for p, bits in ws:
        if list(bits) != word_of(n, p):
            bad += 1
check("L526 tape form census: every admitting word IS the parity word of its seed",
      bad == 0, f"{sum(len(v) for v in found.values())} words checked, {bad} mismatches")


# ---------------------------------------------------------------- check 3
# The seed recurrence that transports periodicity: nu(tail w) = T(nu w).
# Finite face: residues of tail w equal the residues of T(n).
def residues(bits):
    C, O, out = 0, 0, []
    for N, b in enumerate(bits):
        C = 3 ** b * C + b * 2 ** N
        O += b
        mod = 2 ** (N + 1)
        out.append((-C * pow(pow(3, -1, mod), O, mod)) % mod)
    return out


bad = 0
for n in (1, 2, 3, 6, 7, 27, 703, 12345):
    bits = word_of(n, 50)
    rt = residues(bits[1:])
    tn = T(n)
    for N, r in enumerate(rt):
        if r != tn % 2 ** (N + 1):
            bad += 1
check("seed recurrence nu(tail w) = T(nu w) (residue face)",
      bad == 0, f"8 seeds x 49 prefixes, {bad} mismatches")


# ---------------------------------------------------------------- check 4
# DivStarTapeForm's boundary: the all-even word fails DIV* (so it is outside
# the hypothesis class even though its seed 0 is integral), and the all-ones
# word satisfies DIV* with a non-integral seed.
from fractions import Fraction

allev = [Fraction(3 ** 0 + 0, 2 ** N) for N in range(1, 40)]
check("DivStarTapeForm boundary: all-even word's scale is 2^-N (DIV* fails)",
      all(allev[i] > allev[i + 1] for i in range(len(allev) - 1)) and allev[-1] < 1,
      f"scale_39 = {float(allev[-1]):.3e}")

ones_scale = []
C = 0
for N in range(1, 40):
    C = 3 * C + 2 ** (N - 1)
    ones_scale.append(Fraction(3 ** N + C, 2 ** N))
check("DivStarTapeForm boundary: all-ones word satisfies DIV* (scale -> infinity)",
      ones_scale[-1] > 10 ** 6, f"scale_39 = {float(ones_scale[-1]):.3e}")

print()
print("SUMMARY:", "ALL CHECKS PASS" if not FAIL else f"{len(FAIL)} FAILURES: {FAIL}")
