"""L247 leg 5 — the STRUCTURALLY DISJOINT reproduction leg.

Disjointness from the author's route, stated: the author's exhibits are
produced by a BACKWARD constructor (mod-9 steered inverse steps, stage
deficit bookkeeping, X4 bumps, a z-ladder).  This leg never runs a
backward step: it enumerates FORWARD hop trajectories from fresh
deterministic 2-mod-4 starts and evaluates each hop by the one-shot
affine-window primitive (exact (3^o x + c)/2^k evaluation with invariant
checks), so the two routes share no bug class — different enumeration
direction, different generation method, different algorithmic primitive.

Attacks:
 a. Displayed-constant reproduction WITHOUT the constructor: L559
    displays M'_1 = 19346080282258185306036310 (the r = 1 chain start)
    and terminal z = 1351079888211148762.  Check bitlen(M'_1) = 85 (the
    card's r = 1 envelope), M'_1 == 2 mod 4, z == 2 mod 4, both reads
    (1, 0, 0, 0, 0), and hop(M'_1) = z by one-shot affine evaluation.
    Failing input: any mismatch — the committed r = 1 exhibit would not
    be a hop link.
 b. Forward chain supply at the card's scales: fresh deterministic
    2-mod-4 starts of 200/2001/20011 bits.  The claim's shape is
    existential over starts, so at the short 200-bit scale (only ~7
    hops above 2^60) a small deterministic family 2^199 + 2 + 4j,
    j < 16, is scanned and at least one member must yield an on-class
    chain with r >= 2; at 2001/20011 bits a single fresh start must.
    Failing input: no member of the family (resp. the single start)
    yielding an on-class chain — would gut the card's forward
    cross-validation clause.
 c. The 2-mod-4 => reads (1, 0, 0, 0, 0) implication (used silently by
    the shallow form) on every on-class trajectory point.  Failing
    input: an x == 2 mod 4 whose read vector differs.
 d. Beta cancellation on a FORWARD-found chain (mixed-sign betas), and
    the committed m = 4 gamma budget on it.  Failing input: a surviving
    beta term on 2-mod-4 endpoints.

Exact arithmetic only.  Runtime ~2-3 min (20011-bit trajectory).  Rerun:
  $PLASMA_PY l247_disjoint_forward.py
"""

import sys

from fractions import Fraction

from l247lib import Legs, N0, gamma_table, hop_affine, reads

L = Legs()

# -- a. committed r = 1 exhibit from displayed constants only ----------------
M1 = 19346080282258185306036310
Z_STAR = 1351079888211148762
L.check("displayed r = 1 exhibit: bitlen 85, both ends == 2 mod 4 with "
        "reads (1,0,0,0,0), and hop(M'_1) = z by ONE-SHOT affine "
        "evaluation (no constructor involved)",
        M1.bit_length() == 85 and M1 % 4 == 2 and Z_STAR % 4 == 2
        and reads(M1) == (1, 0, 0, 0, 0)
        and reads(Z_STAR) == (1, 0, 0, 0, 0)
        and hop_affine(M1) == Z_STAR)

# -- b + c. forward trajectories from fresh deterministic starts -------------
gam = gamma_table(4)
found = {}
ok_reads = True


def scan(x):
    """Forward hop trajectory above 2^60; returns (traj, on_class, r_max)."""
    global ok_reads
    traj = [x]
    while traj[-1] >= N0:
        traj.append(hop_affine(traj[-1]))
    traj.pop()                               # keep elements >= 2^60 only
    on_class = [i for i, v in enumerate(traj) if v % 4 == 2]
    for i in on_class:
        if reads(traj[i]) != (1, 0, 0, 0, 0):
            ok_reads = False
    r_max = on_class[-1] - on_class[0] if len(on_class) >= 2 else 0
    return traj, on_class, r_max


best_j, best = None, (None, None, 0)
for j in range(16):
    x = (1 << 199) + 2 + 4 * j
    assert x % 4 == 2 and x.bit_length() == 200
    res = scan(x)
    if res[2] > best[2]:
        best_j, best = j, res
found[200] = best
L.check(f"200-bit fresh family (2^199 + 2 + 4j, j < 16): best member "
        f"j = {best_j} yields an on-class chain r = {best[2]} >= 2 "
        "(existence over starts, matching the claim's quantifier)",
        best[2] >= 2)
for bits in (2001, 20011):
    x = (1 << (bits - 1)) + 2
    assert x % 4 == 2 and x.bit_length() == bits
    traj, on_class, r_max = scan(x)
    found[bits] = (traj, on_class, r_max)
    L.check(f"{bits}-bit fresh start: trajectory has {len(traj)} hops "
            f">= 2^60, {len(on_class)} points == 2 mod 4, longest "
            f"both-ends-on-class chain r = {r_max} >= 2", r_max >= 2)
L.check("every on-class trajectory point has read vector (1,0,0,0,0) "
        "(the shallow form's silent implication)", ok_reads)

# -- d. beta cancellation + committed gamma budget on a forward-found chain --
traj, on_class, r_max = found[2001]
i0, i1 = on_class[0], on_class[-1]
seg = traj[i0:i1 + 1]
r = len(seg) - 1
BETAS = [
    (Fraction(2), Fraction(-3), Fraction(5, 7), Fraction(-1, 3),
     Fraction(9)),
    (Fraction(-1), Fraction(1), Fraction(-1), Fraction(1), Fraction(-1)),
]
ok_tel = True
for beta in BETAS:
    total = Fraction(0)
    for i in range(r):
        rx, ry = reads(seg[i]), reads(seg[i + 1])
        total += (sum(b * (yv - xv) for b, xv, yv in zip(beta, rx, ry))
                  + gam[seg[i + 1] % 16] - gam[seg[i] % 16])
    if total != gam[seg[-1] % 16] - gam[seg[0] % 16]:
        ok_tel = False
budget = gam[seg[0] % 16] - gam[seg[-1] % 16]
osc = max(gam) - min(gam)
L.check(f"forward-found chain (r = {r}) telescopes to the gamma "
        "difference exactly under mixed-sign betas; budget "
        f"{budget} within [-osc, osc] = [-5, 5], so r*delta <= osc "
        f"forces delta <= {osc}/{r} for any valid candidate",
        ok_tel and -osc <= budget <= osc and r >= 2)

sys.exit(L.finish())
