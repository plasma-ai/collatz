"""L248 leg 3 — the reading-A'' corridor arithmetic and the card's text
fences, checked against pinned bytes.

Attacks (commissioning hints 4, 5, 6 and the audit checklist's
quantifier/coverage items):
 a. The two-budget residue: with C_R(x1) = sum_u [beta_u]+ nu2(u(x1)) +
    osc(gamma) and S = sum_u [-beta_u]+, the displayed implications
      S > 0:  max_{beta_u<0} nu2(u(x_{r+1})) >=
              (r*delta - C(x1) - C_R(x1)) / S
      S = 0:  r*delta <= C(x1) + C_R(x1)
    are verified mechanically, inequality link by inequality link, on a
    deterministic battery of mixed-sign beta vectors, read vectors, and
    gamma tables (exact Fractions).  Failing input: a battery member on
    which any link of the displayed chain fails (e.g. a formula that
    dropped the initial endpoint budget, or a division at S = 0).
 b. Band honesty by counter-family: b = 2^(4k), r = 2^(2k), C = 2^(3k)
    has r = omega(log b) yet r*delta - C -> -infinity, while C stays
    inside the band (omega(log log x) and o(log x)): "r faster than
    log bitlen" is NOT sufficient for the whole band — exactly as the
    card fences.  Failing input: the family leaving the band or the
    kill margin turning positive.
 c. The c < 1 power-chain scale on the committed instances:
    s1*(q-p)^r = 61*q^r exactly, and 2^(r+5) < s1 < 2^(r+6) at
    c = 1/2 resp. 3^r*61 at c = 2/3 with log2 s1 within explicit linear
    brackets of r — r = Theta(log s1) = Theta(log log x1) with explicit
    constants; no asymptotic law is taken from the seven c = 1
    envelope points (their per-stage ratio brackets are checked
    STRICTLY: open interval (7/5, 8/5)).
 d. The L200 transfer clause: for fixed c > 1, k(x) - log2 x >=
    (c - 1) log2 x - 1 diverges — exact on power grids for
    c in {3/2, 2, 5}.
 e. Text fences at the pin (read from byte-authenticated frozen
    inputs in ../assets/frozen_subject): the (A, c = 1) kill is
    CONDITIONAL with H_Fa's
    obligation inherited verbatim; c > 1 is a TRANSFER, not a kill; the
    corridor band is displayed as a limitation, "not an existence
    claim"; the sufficiency is "not asserted necessary"; no sentence
    asserts C_R uniformly bounded; the exact r = 16 ceiling constant
    9673040141129092653018155 is displayed; the map is T with the +1
    site (3x+1)/2 named and the nu2(0) domain edge stated.

Source paths, Git blob IDs, and SHA-256 values are recorded in
../assets/frozen_subject/provenance.json. The historical evidence/main.py
is read as text for constant anchors. No historical Git objects are needed.

Exact arithmetic only.  Rerun:  $PLASMA_PY l248_corridor_text.py
"""

import hashlib
import sys

from fractions import Fraction
from pathlib import Path

from l247lib import gamma_table, v2
from l248lib import Legs, k_sched, reads5

L = Legs()
PIN = "516e138917a80a8d9eecd321dd40236f87efafa1"
CARD = "math/wall/wallb/d2_d3/L248_growth_amortization"

# -- a. the two-budget residue, mechanically --------------------------------
BETAS = [
    (Fraction(1), Fraction(-2), Fraction(3), Fraction(-1, 2), Fraction(0)),
    (Fraction(-7, 3), Fraction(11, 2), Fraction(-13, 5), Fraction(1, 7),
     Fraction(-1)),
    (Fraction(2), Fraction(3), Fraction(1), Fraction(4), Fraction(5)),
    (Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)),
    (Fraction(-1), Fraction(-1), Fraction(-1), Fraction(-1), Fraction(-1)),
]
READS = [((1, 0, 0, 0, 0), (1, 0, 0, 0, 0)),
         ((3, 1, 0, 2, 7), (0, 5, 2, 0, 1)),
         ((60, 0, 1, 1, 0), (2, 2, 2, 2, 2))]
ok = True
for beta in BETAS:
    S = sum(-b for b in beta if b < 0)
    for nu1, nu2_ in READS:
        for gam, cls in ((gamma_table(4), (3, 14)), (gamma_table(0), (0, 0))):
            osc = max(gam) - min(gam)
            g1, g2 = gam[cls[0]], gam[cls[1]]
            rdiff = (sum(b * (a - c) for b, a, c in zip(beta, nu1, nu2_))
                     + g1 - g2)
            C_R = sum(b * a for b, a in zip(beta, nu1) if b > 0) + osc
            # link 1: R-difference <= C_R + S*maxdepth (the displayed split)
            maxdepth = max((c for b, c in zip(beta, nu2_) if b < 0),
                           default=0)
            ok = ok and rdiff <= C_R + S * maxdepth
            # link 2: the displayed conclusions from
            # r*delta - C(x1) <= rdiff (validity assumed with equality —
            # the worst case)
            for (r, delta, Cx) in ((16, Fraction(1, 3), Fraction(2)),
                                   (1000, Fraction(1, 10), Fraction(50))):
                lhs = r * delta - Cx
                if lhs <= rdiff:            # validity holds on this member
                    if S == 0:
                        ok = ok and lhs <= C_R
                    else:
                        ok = ok and maxdepth >= (lhs - C_R) / S
L.check("two-budget residue: R(x1) - R(x_{r+1}) <= C_R(x1) + S*maxdepth "
        "on every battery member, and the displayed S > 0 depth bound / "
        "S = 0 finite budget follow mechanically (no dropped initial "
        "budget, no division at S = 0)", ok)

# -- b. band-honesty counter-family -----------------------------------------
ok = True
prev_margin = None
for k in range(1, 9):
    b, r, Cv = 1 << (4 * k), 1 << (2 * k), 1 << (3 * k)
    # inside the band: C = o(log x): C * 2^k == b exactly (ratio -> 0);
    # C = omega(log log x): C >= (4k) * 2^k for k >= 1 (grows faster).
    ok = ok and Cv * (1 << k) == b and Cv >= 4 * k * (1 << k)
    # r beats log bitlen: r/(4k) strictly grows —
    # 2^(2k)*4(k+1) < 2^(2k+2)*4k iff k + 1 < 4k, true for k >= 1
    ok = ok and r * 4 * (k + 1) < (1 << (2 * (k + 1))) * 4 * k
    for delta in (Fraction(1), Fraction(1, 10)):
        margin = r * delta - Cv
        if k >= 4:
            ok = ok and margin < 0          # kill margin negative
    margin1 = r * Fraction(1) - Cv
    if prev_margin is not None and k >= 4:
        ok = ok and margin1 < prev_margin   # -> -infinity monotonically
    prev_margin = margin1
L.check("counter-family b = 2^(4k), r = 2^(2k), C = 2^(3k): stays inside "
        "the band (C = o(log x), omega(log log x)), r = omega(log "
        "bitlen), yet r*delta - C < 0 and decreasing from k = 4 — chain "
        "rate faster than log bitlen is NOT sufficient for the whole "
        "band, exactly the card's fence", ok)

# -- c. power-chain scale and STRICT envelope ratios ------------------------
POW2_STARTS = {(1, 2, 20): 63963136, (1, 2, 40): 67070209294336,
               (2, 3, 20): 212693848461, (2, 3, 40): 741617593002472656861}
ok = True
for (p, q, r), s1 in POW2_STARTS.items():
    ok = ok and s1 * (q - p) ** r == 61 * q ** r     # exact geometric law
    if (p, q) == (1, 2):
        ok = ok and (1 << (r + 5)) < s1 < (1 << (r + 6))   # 32 < 61 < 64
    else:
        lo, hi = 3 ** r * 32, 3 ** r * 64
        ok = ok and lo < s1 < hi
L.check("committed power-chain scale: s1*(q-p)^r = 61*q^r exactly; "
        "log2(s1) linearly bracketed in r with explicit constants — "
        "r = Theta(log s1) = Theta(log log x1) on the constructed "
        "family", ok)
ENVELOPE = [(1, 85), (2, 131), (3, 199), (5, 445), (8, 1372), (12, 6193),
            (16, 28836)]
ok = True
for (r1, b1), (r2, b2) in zip(ENVELOPE, ENVELOPE[1:]):
    d = r2 - r1
    ok = ok and b2 * 5 ** d > b1 * 7 ** d and b2 * 5 ** d < b1 * 8 ** d
L.check("c = 1 envelope: every adjacent per-stage ratio STRICTLY inside "
        "(7/5, 8/5) (the author's non-strict check is loose but true); "
        "seven points only — no asymptotic law available from them", ok)

# -- d. the c > 1 transfer clause -------------------------------------------
ok = True
for (p, q) in ((3, 2), (2, 1), (5, 1)):
    prev = None
    for s in (10, 100, 1000, 10 ** 6):
        excess = k_sched(1 << s, p, q) - s      # k(x) - log2 x at x = 2^s
        ok = ok and excess == (p * s) // q - s
        ok = ok and excess >= ((p - q) * s) // q - 1
        if prev is not None:
            ok = ok and excess > prev
        prev = excess
L.check("L200 transfer clause: fixed c > 1 gives k(x) - log2 x -> "
        "infinity on power grids (c in {3/2, 2, 5}, s up to 10^6), "
        "exactly the beyond-horizon excess L200's verdict is about", ok)

# -- e. text fences from pinned bytes ---------------------------------------
here = Path(__file__).resolve().parent
assets = here.parent / "assets" / "frozen_subject"
text = {}
for name, filename, expected_sha256 in (
    ("_index.md", "_index.md.txt",
     "8144b2b55617c9a6284ae76753bc7a19a5010b7ebb04981d65ed54e7886e65bc"),
    ("_proof.md", "_proof.md.txt",
     "80cd949161cd299334ad1e0d64fb49e23fd2893b417b00638f6975fecbd07b31"),
    ("evidence/main.py", "evidence_main.py.txt",
     "f2bffaf2347ebc5d64e81f9b4901bee7c0c717914f95d1b0103d04dc3297f66a"),
):
    raw = (assets / filename).read_bytes()
    actual_sha256 = hashlib.sha256(raw).hexdigest()
    if actual_sha256 != expected_sha256:
        raise ValueError(
            f"frozen input {PIN}:{CARD}/{name} has SHA-256 "
            f"{actual_sha256}, expected {expected_sha256}")
    text[f"{CARD}/{name}"] = raw.decode()
card = text[f"{CARD}/_index.md"]
proof = text[f"{CARD}/_proof.md"]
whole = card + proof

flat_card = " ".join(card.split())     # collapse wrapping/indentation
flat_proof = " ".join(proof.split())
MUST = [
    ("CONDITIONALLY DEAD", flat_card),
    ("H_Fa", flat_card),
    ("inherited verbatim", flat_card),
    ("TRANSFER, not a kill", flat_card),
    ("ONLY when n0 <= 9673040141129092653018155", flat_card),
    ("omega(log log x) AND o(log x)", flat_card),
    ("This is a limitation of the current supply, not an assertion that "
     "a candidate exists", flat_card),
    ("(3x+1)/2 for odd", flat_card),
    ("nu2(0)", flat_card),
    ("outside the MARF read domain", flat_card),
    ("sufficient, not asserted necessary", flat_proof),
    ("not an existence claim", flat_proof),
    ("Conditional on H_Fa", flat_proof),
]
ok = all(needle in hay for needle, hay in MUST)
L.check("pinned text fences present: conditional c = 1 kill with H_Fa "
        "inherited verbatim, c > 1 transfer-not-kill, the exact r = 16 "
        "n0 ceiling, the corridor band as a limitation (not existence), "
        "sufficiency not asserted necessary, T's +1 site and the nu2(0) "
        "domain edge", ok)
flat_whole = " ".join(whole.split())
L.check("no uniform-boundedness assertion for C_R anywhere on the card "
        "or proof ('uniformly bounded' absent); no 'if and only if' "
        "slope boundary asserted",
        "uniformly bounded" not in flat_whole
        and "if and only if" not in flat_whole)
# sanity anchors for constants other legs hardcode
ok = all(s in text[f"{CARD}/evidence/main.py"] for s in
         ("63963136", "67070209294336", "212693848461",
          "741617593002472656861", "1: 85", "16: 28836"))
L.check("hardcoded constants of legs 2 and 3 anchor to the pinned "
        "evidence bytes (power-of-2 starts, envelope)", ok)

# reads5/v2 smoke to keep imports honest (leg-internal consistency)
L.check("smoke: reads5(2^61) = (61, 0, 0, 0, 0), v2(3*2^10 + 1) = 0",
        reads5(1 << 61) == (61, 0, 0, 0, 0) and v2(3 * (1 << 10) + 1) == 0)

sys.exit(L.finish())
