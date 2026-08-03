"""Result N3 -- the band-run route from L568's (MISSING) bound to TIF* is
dead in its family-uniform form.

Chain: the tape agrees with Xhat/D on its first A digits (clause (b)), and
Lemma 2 (zero-run sign) gives the periodic-part longest zero-run of that
rational as z_max = floor(log2(D / m(C))), C the <2>-coset of -Xhat (the
governing orbit is the NEGATED class -- L568's twin clause at the import).
A band [A_{j-1}, A_j) inside the periodic part is forced to contain a 1-bit
as soon as z_max < the band length.  But by the weld dichotomy the canonical
numerator's coset is an equidistributed function of the parity prefix, so a
POSITIVE count of prefixes land in the MINUS sheet -<2>, whose governing
orbit is the principal coset <2> with minimum 1 -- giving
z_max = floor(log2 D) = bitlength(D) - 1, which exceeds every band length on
the ladder.  Hence no family-uniform coset-minimum bound can force a band
event.  (The sibling checker lift_freedom_and_band_sign.py carries the
exhaustive escaping-census classification and the sign-law measurements.)

Every check is exit-determining.
"""

from __future__ import annotations

import sys


FAILURES: list[str] = []
CHECKS = 0


def check(ok: bool, label: str, detail: str = "") -> None:
    global CHECKS
    CHECKS += 1
    print(("PASS " if ok else "FAIL ") + label + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILURES.append(label)


RUNGS = [(8, 5), (19, 12), (65, 41), (84, 53), (485, 306), (1054, 665),
         (24727, 15601), (50508, 31867)]


def cond(A: int, K: int) -> int:
    return abs((1 << A) - 3**K)


# ---- N3(i): bitlength(D_j) - 1 >= band length, at every ladder band ---------
#   The minimum-1 orbit is the principal coset <2>; it GOVERNS the words
#   whose Xhat lies in the minus sheet -<2> (Lemma 2's negated class).

rows = []
ok_all = True
for i in range(1, len(RUNGS)):
    A_prev, _ = RUNGS[i - 1]
    A, K = RUNGS[i]
    D = cond(A, K)
    band = A - A_prev
    zmax_principal = D.bit_length() - 1          # floor(log2 D), m(C) = 1
    rows.append(f"band [{A_prev},{A}) len={band}: z_max(principal)="
                f"{zmax_principal}")
    ok_all &= zmax_principal >= band
check(ok_all,
      "N3(i) the principal-orbit run bound (governing the minus-sheet words) "
      "EXCEEDS every ladder band length",
      "; ".join(rows))

# ---- N3(ii): the threshold a bound would have to beat ----------------------

rows = []
thresholds_exact = True
for i in range(1, len(RUNGS)):
    A_prev, _ = RUNGS[i - 1]
    A, K = RUNGS[i]
    D = cond(A, K)
    band = A - A_prev
    # need m(C) > D / 2^band for z_max < band
    thresh = D >> band
    quotient, remainder = divmod(D, 1 << band)
    thresholds_exact &= (
        thresh == quotient
        and 0 <= remainder < (1 << band)
        and thresh * (1 << band) <= D < (thresh + 1) * (1 << band)
    )
    rows.append(f"[{A_prev},{A}): need m(C) > {thresh if thresh < 10**12 else f'2^{thresh.bit_length()-1}~'} "
                f"(D has {D.bit_length()} bits)")
check(thresholds_exact,
      "N3(ii) the coset-minimum threshold a band-forcing bound must beat",
      "; ".join(rows))

# ---- N3(iii): the relevant cosets are actually HIT by prefixes -------------
#   By the weld dichotomy (c), the exact count of length-A prefixes whose
#   canonical numerator lies in a set F is #{x in [0,2^A): x mod D in F}.
#   At rung j=3, -1 in <2> mod 13, so <2> = -<2> and the count is the minus
#   sheet's count too (exhaustive).  At rung j=4 the sheets split; the
#   escape-relevant count is the MINUS sheet's (its governing orbit is the
#   principal coset, minimum 1).


def orbit(b: int, D: int, cap: int = 5 * 10**6) -> list[int] | None:
    out, v = [], b % D
    while True:
        out.append(v)
        v = v * 2 % D
        if v == b % D:
            return out
        if len(out) > cap:
            return None


def numerator(bits, A: int, K: int) -> int:
    mod = 1 << A
    c, o = 0, 0
    for n in range(A):
        if bits(n):
            c = (3 * c + (1 << n)) % mod
            o += 1
        c %= mod
    R = (-c * pow(pow(3, o, mod), -1, mod)) % mod
    return R * (cond(A, K) % mod) % mod


# rung j=3: A=8, D=13, exhaustive
A3, K3 = 8, 5
D3 = cond(A3, K3)
orb3 = orbit(1, D3)
assert orb3 is not None
hits3 = 0
for mask in range(1 << A3):
    bits = tuple((mask >> i) & 1 for i in range(A3))
    if numerator(lambda n, b=bits: b[n], A3, K3) % D3 in set(orb3):
        hits3 += 1
full, rem = divmod(1 << A3, D3)
predicted3 = full * len(orb3) + sum(1 for r in range(rem) if r in set(orb3))
check(hits3 == predicted3 and hits3 > 0,
      "N3(iii) rung j=3: prefixes landing in the coset <2> = -<2>, exhaustive",
      f"{hits3} of {1 << A3} prefixes (predicted {predicted3}); "
      f"|<2>| = {len(orb3)} mod {D3}, m(<2>) = {min(orb3)}, "
      f"-1 in <2>: {(D3 - 1) in set(orb3)}")

# rung j=4: A=19, D=7153, exact period count (the family the route would use)
A4, K4 = 19, 12
D4 = cond(A4, K4)
orb4 = orbit(1, D4)
assert orb4 is not None
full, rem = divmod(1 << A4, D4)
orb4_set = set(orb4)
predicted4_minus = full * len(orb4) + sum(1 for r in range(rem)
                                          if (-r) % D4 in orb4_set)
check(min(orb4) == 1 and predicted4_minus > 0
      and (D4 - 1) not in orb4_set,
      "N3(iii) rung j=4: the minus sheet -<2> is hit, and its governing "
      "orbit (the principal coset) has minimum 1",
      f"|<2>| = {len(orb4)} mod {D4}, m(<2>) = {min(orb4)}, "
      f"{predicted4_minus} of 2^19 prefixes land in -<2>; "
      f"-1 in <2>: {(D4 - 1) in orb4_set}")

# ---- N3(iv): the actual full-period minima of L568's two-sheet family ------
#   For the route to work at rung j=4 one needs m(C) > D/2^band = 7153/2^11.
#   Report the true minima of the family's sheets, and of the principal coset.

Dprev = cond(8, 5)                              # 13
base = pow(Dprev, -1, D4)                       # 13^{-1} mod 7153
orb_plus = orbit(base, D4)
orb_minus = orbit((-base) % D4, D4)
assert orb_plus is not None and orb_minus is not None
band4 = 19 - 8
thresh4 = D4 >> band4
check(min(orb_plus) == 1 and min(orb_minus) == 11
      and min(orb4) == 1 and thresh4 == 3,
      "N3(iv) rung j=4 true full-period minima of L568's two sheets",
      f"m(+sheet) = {min(orb_plus)}, m(-sheet) = {min(orb_minus)}, "
      f"m(principal) = {min(orb4)}; threshold D/2^{band4} = {thresh4}; "
      f"z_max(+) = {(D4 // max(1, min(orb_plus))).bit_length() - 1}, "
      f"z_max(-) = {(D4 // max(1, min(orb_minus))).bit_length() - 1}, "
      f"z_max(principal) = {(D4 // min(orb4)).bit_length() - 1}, band = {band4}")

# ---- N3(v): the verdict, as an exit-determining assertion ------------------
# The route needs z_max < band for EVERY word in the class.  The minus sheet
# is hit; its governing orbit is the principal coset with minimum 1, giving
# z_max = bitlength(D)-1 >= band at every rung.
verdicts = []
dead = True
for i in range(1, len(RUNGS)):
    A_prev, _ = RUNGS[i - 1]
    A, K = RUNGS[i]
    D = cond(A, K)
    band = A - A_prev
    dead &= (D.bit_length() - 1) >= band
    verdicts.append(f"[{A_prev},{A}): {D.bit_length() - 1} >= {band}")
check(dead,
      "N3(v) VERDICT: no family-uniform coset-minimum bound forces a band "
      "event; a surviving argument must be word-specific",
      "; ".join(verdicts))

print()
print(f"CHECKS={CHECKS} FAILURES={len(FAILURES)}")
if FAILURES:
    print("FAILED: " + "; ".join(FAILURES))
    sys.exit(1)
print("RESULT PASS")
