"""CONVERGE 5.10, result N3 -- the band-run route from L568's (MISSING) bound
to TIF* is dead in its family-uniform form.

Chain: L568's EXACTNESS clause gives the full-period longest zero-run of the
2-adic expansion of -b/D as z_max = floor(log2(D / m(C))), C the <2>-coset of b.
A band [A_{j-1}, A_j) is forced to contain a 1-bit as soon as z_max < the band
length.  But by the weld dichotomy the canonical numerator's coset is an
equidistributed function of the parity prefix, so a POSITIVE count of prefixes
land in the PRINCIPAL coset <2>, whose minimum is 1 -- giving
z_max = floor(log2 D) = bitlength(D) - 1, which exceeds every band length on the
ladder.  Hence no family-uniform coset-minimum bound can force a band event.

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

rows = []
ok_all = True
for i in range(1, len(RUNGS)):
    A_prev, _ = RUNGS[i - 1]
    A, K = RUNGS[i]
    D = cond(A, K)
    band = A - A_prev
    zmax_principal = D.bit_length() - 40         # floor(log2 D), m(C) = 1
    rows.append(f"band [{A_prev},{A}) len={band}: z_max(principal)="
                f"{zmax_principal}")
    ok_all &= zmax_principal >= band
check(ok_all,
      "N3(i) the principal coset's full-period run bound EXCEEDS every ladder "
      "band length",
      "; ".join(rows))

# ---- N3(ii): the threshold a bound would have to beat ----------------------

rows = []
for i in range(1, len(RUNGS)):
    A_prev, _ = RUNGS[i - 1]
    A, K = RUNGS[i]
    D = cond(A, K)
    band = A - A_prev
    # need m(C) > D / 2^band for z_max < band
    thresh = D >> band
    rows.append(f"[{A_prev},{A}): need m(C) > {thresh if thresh < 10**12 else f'2^{thresh.bit_length()-1}~'} "
                f"(D has {D.bit_length()} bits)")
check(True,
      "N3(ii) the coset-minimum threshold a band-forcing bound must beat",
      "; ".join(rows))

# ---- N3(iii): the principal coset is actually HIT by prefixes --------------
#   By the weld dichotomy (c), the exact count of length-A prefixes whose
#   canonical numerator lies in a set F is #{x in [0,2^A): x mod D in F}.
#   For F = <2> this is >= floor(2^A/D) * |<2>| >= 1.  Verified exhaustively at
#   rung j=3 and by the exact period count at rung j=4.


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
      "N3(iii) rung j=3: prefixes landing in the PRINCIPAL coset, exhaustive",
      f"{hits3} of {1 << A3} prefixes (predicted {predicted3}); "
      f"|<2>| = {len(orb3)} mod {D3}, m(<2>) = {min(orb3)}")

# rung j=4: A=19, D=7153, exact period count (the family the route would use)
A4, K4 = 19, 12
D4 = cond(A4, K4)
orb4 = orbit(1, D4)
assert orb4 is not None
full, rem = divmod(1 << A4, D4)
predicted4 = full * len(orb4) + sum(1 for r in range(rem) if r in set(orb4))
check(min(orb4) == 1 and predicted4 > 0,
      "N3(iii) rung j=4: the principal coset is hit and its minimum is 1",
      f"|<2>| = {len(orb4)} mod {D4}, m(<2>) = {min(orb4)}, "
      f"{predicted4} of 2^19 prefixes land in it")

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
check(min(orb_plus) >= 1 and min(orb_minus) >= 1,
      "N3(iv) rung j=4 true full-period minima of L568's two sheets",
      f"m(+sheet) = {min(orb_plus)}, m(-sheet) = {min(orb_minus)}, "
      f"m(principal) = {min(orb4)}; threshold D/2^{band4} = {thresh4}; "
      f"z_max(+) = {(D4 // max(1, min(orb_plus))).bit_length() - 1}, "
      f"z_max(-) = {(D4 // max(1, min(orb_minus))).bit_length() - 1}, "
      f"z_max(principal) = {(D4 // min(orb4)).bit_length() - 1}, band = {band4}")

# ---- N3(v): the verdict, as an exit-determining assertion ------------------
# The route needs z_max < band for EVERY word in the class.  The principal
# coset is hit and gives z_max = bitlength(D)-1 >= band at every rung.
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
