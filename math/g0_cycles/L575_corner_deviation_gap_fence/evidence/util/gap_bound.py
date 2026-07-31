"""The deviation-gap bound, and the vacuity it forces.

A corner-cell candidate's word is its own orbit's letter sequence, so the
POSITIONS of its deviations are constrained by the SIZES of its orbit elements.
That constraint is exact and it is not in the attack's dossier:

    a_i = 1  <=>  x_i = 3 (mod 4);   and if v_2(x+1) = k then exactly k-1
    consecutive letters equal 1 follow before the next letter >= 2.

Hence, writing s_1 < s_2 < ... for the deviation levels,

    s_1 = v_2(n+1),        s_{m+1} - s_m = v_2(x_{s_m + 1} + 1),

so every gap is bounded by the bit length of the orbit element at that point.
Since the corner candidate's minimum is at most X* < 2^74 and the orbit can only
grow by 3/2 per ascending step, the EARLY gaps are small -- small enough to make
the whole Archimedean engine (Theorem G, and M92+-SC's tail half) provably
vacuous on the candidate set.

Checks
  1  the letter law and the run law, brute-forced
     plus the repaired cell identity and predecessor regression witness
  2  the exact bound on s_2 given s_1 <= 26, and the general s_1 <= 74 bound
  3  vacuity: exact Theorem-G (G2) forces s_2 >= 139 > 114; the uniform
     sufficient staircase starts at P_2 = 150 (s_2 = 139 attains at J = 2;
     s_2 = 138 fails even at the bracket's lower endpoint) -- no candidate
     can satisfy it
  4  what survives: the candidate-relevant part of M92+-SC is r <= 114, killed
     by the conductor prime alone (the tail argument needs r >= 145)
Exits 0 iff every check passes.
"""

from fractions import Fraction

XSTAR = 17233559145553948757361
FLOOR_T = 11235001691093021257301
P2 = 150                      # Theorem G's staircase at the second level
TG_TMAX = 26                  # Theorem G's liveness cap on the first level
FAIL = []


def check(name, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'}  {name}" + (f"   {detail}" if detail else ""))
    if not cond:
        FAIL.append(name)


def syr(x):
    y = 3 * x + 1
    a = (y & -y).bit_length() - 1
    return y >> a, a


def v2(x):
    if x == 0:
        raise ValueError("v_2(0) is undefined")
    x = abs(x)
    return (x & -x).bit_length() - 1


# ------------------------------------------------------------------ 1  the laws
bad = [x for x in range(1, 200001, 2) if (syr(x)[1] == 1) != (x % 4 == 3)]
check("1a  a_i = 1  <=>  x_i = 3 (mod 4)", not bad, "odd x < 2e5")

bad = []
for x in range(1, 60001, 2):
    k = ((x + 1) & -(x + 1)).bit_length() - 1        # v_2(x+1)
    run, y = 0, x
    while True:
        y, a = syr(y)
        if a == 1:
            run += 1
        else:
            break
    if run != k - 1:
        bad.append((x, k, run))
check("1b  v_2(x+1) = k  =>  exactly k-1 leading letters equal 1", not bad,
      f"odd x < 6e4, {len(bad)} exceptions")

# so the first deviation LEVEL is s_1 = v_2(n+1) (position of the first a >= 2)
bad = []
for x in range(1, 60001, 2):
    k = ((x + 1) & -(x + 1)).bit_length() - 1
    lvl, y = 0, x
    while True:
        lvl += 1
        y, a = syr(y)
        if a >= 2:
            break
    if lvl != k:
        bad.append((x, k, lvl))
check("1c  the first deviation level equals v_2(n+1) exactly", not bad,
      f"{len(bad)} exceptions")

# The predecessor statement confused this orbit identity with an
# unconditional cell translation.  The translation is valid exactly on the
# stated valuation side t=v_2(n+1)<A.  Sweep ordinary and boundary inputs,
# including n+1>2^A with t<A, so the evidence checks the valuation fence rather
# than silently replacing it by the stronger size fence.
K0, A0, N0 = 1, 3, 7
delta0 = 2**A0 - 3**K0
witness_lhs = v2(N0 * delta0 - 3**K0)
witness_rhs = v2(N0 + 1)
witness_ok = (
    v2(N0 + 1) == A0
    and witness_lhs == 5
    and witness_rhs == 3
    and witness_lhs != witness_rhs
)
cell_bad = []
large_boundary_probes = 0
for Kc in range(1, 9):
    for Ac in range(2, 18):
        Deltac = 2**Ac - 3**Kc
        if Deltac <= 0:
            continue
        probes = list(range(1, 2000, 2))
        if Ac >= 2:
            # v_2(n+1)=A-1 on both; the second has n+1>2^A.
            probes.extend((2 ** (Ac - 1) - 1, 3 * 2 ** (Ac - 1) - 1))
        for nc in probes:
            tc = v2(nc + 1)
            if tc >= Ac:
                continue
            if nc + 1 > 2**Ac:
                large_boundary_probes += 1
            lhs = v2(nc * Deltac - 3**Kc)
            if lhs != tc:
                cell_bad.append((Kc, Ac, nc, tc, lhs))
check(
    "1d  repaired cell identity under v_2(n+1)<A; predecessor witness "
    "(K,A,n)=(1,3,7) is fenced out",
    witness_ok and not cell_bad and large_boundary_probes > 0,
    f"witness lhs={witness_lhs}, rhs={witness_rhs}, v_2(n+1)=A; "
    f"fenced failures={len(cell_bad)}, size-non-equivalent probes={large_boundary_probes}",
)


# ------------------------------------------------------- 2  the size-gap bound
def s2_cap(t, n=XSTAR):
    """Largest s_2 compatible with v_2(x_{t+1}+1) = s_2 - t.

    Rigorous, not estimated: with no deviation before t, the carry is EXACTLY
    rho = 3^t - 2^t, so x_{t+1} = (3^t n + 3^t - 2^t)/2^{t + d_t} with
    d_t = a_t - 1 >= 1; d_t = 1 is the weakest case.
    """
    ub = Fraction(3 ** t * (n + 1) - 2 ** t, 2 ** (t + 1))
    k = 0
    while 2 ** (k + 1) <= ub + 1:
        k += 1
    return t + k


caps = {t: s2_cap(t) for t in range(2, 75)}
check("2a  given s_1 = t <= 26, every candidate has s_2 <= 114",
      max(caps[t] for t in range(2, TG_TMAX + 1)) == 114,
      f"max over t<=26 is {max(caps[t] for t in range(2, TG_TMAX+1))}"
      f" (attained at t = {TG_TMAX}); t=2 gives {caps[2]}")
check("2b  and for ANY first level (s_1 <= 74, since n < 2^74), s_2 <= 190",
      max(caps.values()) == 190, f"max over all t is {max(caps.values())}"
      f" at t = {max(caps, key=lambda t: caps[t])}")
check("2c  s_1 = v_2(n+1) <= 74 because n <= X* < 2^74",
      XSTAR < 2 ** 74 and (XSTAR + 1).bit_length() <= 74)

# ------------------------------------------------------------------ 3  vacuity
# Exact G2 first-term threshold: 2 q^s < 1/(100T) iff 200 T 2^s < 3^s.
# The certified floor brackets show that the threshold is exactly 139; P2=150
# is the stronger uniform 90-term staircase threshold, not a necessity.
EXACT_G2_S2_MIN = 139
exact_g2_threshold = (
    200 * FLOOR_T * 2**138 >= 3**138
    and 200 * (FLOOR_T + 1) * 2**139 < 3**139
)
check("3a  exact Theorem-G (G2) forces s_2 >= 139 but a candidate with"
      " s_1 <= 26 has s_2 <= 114: VACUOUS on the candidate set",
      exact_g2_threshold and EXACT_G2_S2_MIN > 114,
      f"exact margin = {EXACT_G2_S2_MIN - 114} levels;"
      f" uniform staircase P_2 = {P2}")
check("3b  the vacuity persists at the tested edge: caps[26] < 139, and"
      " t = 27 already sinks the single-level base below F + 2^58",
      caps[TG_TMAX] < EXACT_G2_S2_MIN
      and Fraction(2, 3) ** 27 * (FLOOR_T + 1) < 2 ** 58,
      "raising t past 26 puts the single-level base below F + 2^58")
check("3c  even the exact band s_2 >= 139 needs s_1 >= 42 under the general"
      " cap, which Theorem G's t <= 26 liveness hypothesis forbids",
      min(t for t in caps if caps[t] >= EXACT_G2_S2_MIN) == 42,
      f"least t with s_2 cap >= 139 is "
      f"{min(t for t in caps if caps[t] >= EXACT_G2_S2_MIN)}")

# --------------------------------------------------- 4  what actually survives
rel = 0
for t in range(2, 27):
    lo = max(16, t + 2)
    if lo <= 114:
        rel += 114 - lo + 1
rel *= 13506
check("4a  M92+-SC's candidate-relevant part is r <= 114: 32373882 words",
      rel == 32373882, f"{rel} words")
# L573's uniform one-cent tail argument needs 18*2^74*(2/3)^r < 1/100, i.e.
# 1800*2^(74+r) < 3^r; it first holds at TAIL_MIN_R and fails one step below,
# so 145 is the exact threshold rather than a safe rounding (L573's own leg
# gates the same two inequalities).
TAIL_MIN_R = 145
tail_guard_exact = (
    1800 * 2 ** (74 + TAIL_MIN_R) < 3**TAIL_MIN_R
    and 1800 * 2 ** (73 + TAIL_MIN_R) >= 3 ** (TAIL_MIN_R - 1)
)
candidate_rel_max_r = max(caps[t] for t in range(2, TG_TMAX + 1))
check("4b  every one of them is killed by the conductor prime alone -- the tail"
      " argument needs r >= 145 > 114",
      tail_guard_exact and TAIL_MIN_R > candidate_rel_max_r,
      f"exact tail threshold r >= {TAIL_MIN_R} (the guard fails at"
      f" {TAIL_MIN_R - 1}); candidate-relevant r <= {candidate_rel_max_r},"
      " so the prime carries 100% of the candidate-relevant content")
tail_only = 0
for t in range(2, 27):
    lo = max(16, t + 2)
    tail_only += max(0, TAIL_MIN_R - 1 - max(lo, candidate_rel_max_r + 1) + 1)
print(f"      for the record: r in [{candidate_rel_max_r + 1},{TAIL_MIN_R - 1}]"
      f" (neither candidate-relevant nor tail-covered)"
      f" = {tail_only * 13506} words")

# ------------------------- 5  the design fence, and what it does to SC's ranges
# After m deviations (each of excess 1) the element at position s_m + 1 is
# ~ n (3/2)^{s_m} 2^{-m}, so the next gap obeys
#     s_{m+1} - s_m  <=  log2(n) + s_m log2(3/2) - m.
def gap_cap(s_m, m, n=XSTAR):
    """Certified cap on the next deviation gap.

    rho = sum_i 3^{s-i} 2^{c_{i-1}} <= 2^d (3^s - 2^s) with total excess d >= m,
    so x_{s+1} = (3^s n + rho)/2^{s+d} < (3/2)^s (n/2^m + 1).
    """
    ub = Fraction(3 ** s_m, 2 ** s_m) * (Fraction(n, 2 ** m) + 1)
    k = 0
    while 2 ** (k + 1) <= ub + 1:
        k += 1
    return k


hcap = gap_cap(114, 2)
check("5a  a candidate SC word (first comb tooth at r <= 114, m = 2) has comb"
      " spacing h <= 138", hcap == 138, f"h <= {hcap}")
check("5b  so SC's declared range h <= 13507 is 99.0% vacuous on candidates",
      Fraction(hcap - 1, 13506) < Fraction(1, 97),
      f"candidate-relevant h values: {hcap - 1} of 13506")
sc_rel = 0
for t in range(2, 27):
    lo = max(16, t + 2)
    if lo <= 114:
        sc_rel += 114 - lo + 1
sc_rel *= (hcap - 1)
check("5c  the candidate-relevant part of the whole SC family is 328389 words",
      sc_rel == 328389,
      f"{sc_rel} of 69431718702602833040578557 = "
      f"{float(sc_rel / 69431718702602833040578557):.3e}")
print("      DESIGN FENCE for any future corner word family:")
print("        s_1 <= 74 and, exactly,")
print("        2^(s_{m+1}+m) < 3^s_m (X*+2^m) + 2^(s_m+m).")
print("      A family violating it is provably vacuous on the candidate set,")
print("      however many words it contains.")

print()
print("GAP BOUND: " + ("ALL CHECKS PASS" if not FAIL else f"FAILURES: {FAIL}"))
raise SystemExit(1 if FAIL else 0)
