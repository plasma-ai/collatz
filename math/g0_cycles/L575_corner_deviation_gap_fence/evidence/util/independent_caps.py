"""Independent verifier of the deviation-gap fence constants.

Uses a derivation and implementation independent of gap_bound.py.  Pure integer
arithmetic: no Fraction, no float, no log.

Derivation being checked (walked by hand first):
  - Syracuse odd-to-odd: x -> (3x+1)/2^a, a = v_2(3x+1).  Letters a_i.
  - a = 1 <=> x = 3 (mod 4);  v_2(x+1) = k => exactly k-1 leading 1-letters.
  - Deviation levels s_1 < s_2 < ... are the positions with a_i >= 2;
    s_1 = v_2(n+1) and s_{m+1} - s_m = v_2(x_{s_m + 1} + 1).
  - First-deviation carry is EXACT: x_{t+1} = (3^t (n+1) - 2^t)/2^{t+d}, d>=1.
  - After m deviations: rho <= 2^d (3^s - 2^s), d >= m, so
    x_{s+1} <= (3^s n + 2^m(3^s - 2^s))/2^{s+m} < 3^s (n + 2^m) / 2^{s+m}.
  - A gap of size k needs 2^k <= x+1, so caps follow by integer comparison.

Also produces the decisive witness that the drafts' stale gap_cap formula
(iterate all-ascent, divide by 2^m at the END) is NOT an upper bound on the
true orbit element: dividing late loses the undivided +1 carries.

Exits 0 iff every check passes.
"""

import sys

XSTAR = 17233559145553948757361          # L229's certified window ceiling

checks = []


def check(name, ok, detail=""):
    checks.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"   {detail}" if detail else ""))


def v2(x):
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k


def orbit_letters(n, steps):
    """Syracuse odd-to-odd letters and elements: x_1 = n, x_{i+1} = (3x_i+1)/2^{a_i}."""
    xs, letters = [n], []
    x = n
    for _ in range(steps):
        y = 3 * x + 1
        a = v2(y)
        x = y >> a
        letters.append(a)
        xs.append(x)
    return xs, letters


# ---------------------------------------------------------------- 1  the laws
bad = [x for x in range(3, 200000, 2) if (v2(3 * x + 1) == 1) != (x % 4 == 3)]
check("1a  a = 1 <=> x = 3 (mod 4), odd x < 2e5", not bad)

bad = []
for n in range(3, 60000, 2):
    k = v2(n + 1)
    xs, letters = orbit_letters(n, k + 1)
    lead = 0
    for a in letters:
        if a == 1:
            lead += 1
        else:
            break
    if lead != k - 1:
        bad.append(n)
check("1b  v_2(n+1) = k => exactly k-1 leading 1-letters (=> s_1 = v_2(n+1))",
      not bad, "odd n < 6e4, 0 exceptions" if not bad else f"exceptions {bad[:5]}")

bad = []
for n in range(3, 60000, 2):
    xs, letters = orbit_letters(n, 64)
    devs = [(i + 1, xs[i + 1]) for i, a in enumerate(letters) if a >= 2]
    for m in range(len(devs) - 1):
        s_m, x_after = devs[m]
        gap = devs[m + 1][0] - s_m
        if gap != v2(x_after + 1):
            bad.append((n, m))
check("1c  every gap s_{m+1} - s_m equals v_2(x_{s_m+1} + 1)", not bad,
      "odd n < 6e4, first 64 letters" if not bad else f"exceptions {bad[:5]}")

# ------------------------------------------------- 2  the caps, pure integers
def s2_cap(t, nmax=XSTAR):
    # largest k with 2^(k+t+1) <= 3^t (nmax+1) + 2^t;  s_2 cap = t + k
    rhs = 3 ** t * (nmax + 1) + 2 ** t
    k = 0
    while 2 ** (k + 1 + t + 1) <= rhs:
        k += 1
    return t + k


caps = {t: s2_cap(t) for t in range(1, 75)}
check("2a  max s_2 cap over t <= 26 is 114", max(caps[t] for t in range(2, 27)) == 114,
      f"attained at t = 26 -> {caps[26]}; t = 2 -> {caps[2]}")
check("2b  max s_2 cap over all t <= 74 is 190", max(caps.values()) == 190,
      f"t = 74 -> {caps[74]}")
check("2c  least t whose s_2 cap reaches 150 is 49",
      min(t for t in caps if caps[t] >= 150) == 49)
check("2d  tightness note: X* + 1 < 2^74 in fact forces s_1 <= 73; the fence's"
      " s_1 <= 74 is a sound over-cap", 2 ** 73 <= XSTAR + 1 < 2 ** 74)

# h cap: element after m = 2 deviations at level r <= 114, then 2^h <= x + 1
def gap_cap(s, m, nmax=XSTAR):
    # largest k with 2^(k+s+m) <= 3^s (nmax + 2^m) + 2^(s+m)
    rhs = 3 ** s * (nmax + 2 ** m) + 2 ** (s + m)
    k = 0
    while 2 ** (k + 1 + s + m) <= rhs:
        k += 1
    return k


hcap = max(gap_cap(r, 2) for r in range(16, 115))
check("3a  comb-spacing cap for r <= 114, m = 2 is h <= 138", hcap == 138,
      f"h <= {hcap}, attained at r = 114 -> {gap_cap(114, 2)}")

# the count: t in [2,26], r in [max(16,t+2),114], h in [2,138]
pairs = sum(114 - max(16, t + 2) + 1 for t in range(2, 27))
check("3b  candidate-relevant SC bound: 2397 (t,r)-pairs x 137 h-values = 328389",
      pairs == 2397 and pairs * 137 == 328389, f"pairs = {pairs}")
check("3c  the stale count is exactly one h-value short: 2397 x 136 = 325992",
      pairs * 136 == 325992)

# ------------------------------------- 3  the witness against the stale formula
def stale_bound_num_den(n, s, m):
    # iterate b -> (3b+1)/2, s-1 times, then divide by 2^m; exact rational as num/den
    num, den = n, 1
    for _ in range(s - 1):
        num, den = 3 * num + den, 2 * den
    return num, den * 2 ** m


witness = None
for n in range(3, 200000, 2):
    xs, letters = orbit_letters(n, 40)
    m = 0
    for i, a in enumerate(letters):
        if a >= 2:
            m += 1
            s = i + 1
            x_true = xs[i + 1]
            num, den = stale_bound_num_den(n, s, m)
            if x_true * den > num:          # true element exceeds the "bound"
                witness = (n, s, m, x_true, num, den)
                break
    if witness:
        break
check("4a  the stale iterated formula is NOT an element upper bound: witness found",
      witness is not None,
      f"n = {witness[0]}, s_m = {witness[1]}, m = {witness[2]}: true x = {witness[3]}"
      f" > claimed bound {witness[4]}/{witness[5]}" if witness else "no witness below 2e5")

# and the rigorous closed form is never violated on the same sweep
bad = []
for n in range(3, 200000, 2):
    xs, letters = orbit_letters(n, 40)
    m = 0
    for i, a in enumerate(letters):
        if a >= 2:
            m += 1
            s = i + 1
            x_true = xs[i + 1]
            if x_true * 2 ** (s + m) >= 3 ** s * (n + 2 ** m):
                bad.append((n, s, m))
check("4b  the rigorous closed form x_{s+1} < 3^s (n + 2^m)/2^{s+m} never fails"
      " on the same sweep", not bad, "odd n < 2e5, first 40 letters")

# A planted value which violates the displayed strict bound but passed the
# predecessor's denominator-shifted guard.
control_lhs = 9 * 2 ** (3 + 1)
control_rhs = 3 ** 3 * (3 + 2 ** 1)
check("4c  planted strict-bound violation flips the repaired predicate",
      control_lhs >= control_rhs
      and not (control_lhs >= control_rhs + 2 ** (3 + 1)),
      f"lhs={control_lhs}, exact_rhs={control_rhs}, stale_rhs={control_rhs + 16}")

print()
if all(checks):
    print("INDEPENDENT FENCE CONSTANTS: ALL CHECKS PASS")
    sys.exit(0)
print(f"FAILURES: {checks.count(False)} of {len(checks)}")
sys.exit(1)
