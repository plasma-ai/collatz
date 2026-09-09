#!/usr/bin/env python3
"""Evidence for L568: identity clauses and the maintained convention pin.

Source registry id L404 now exists separately as the tier-0 filing
L545; this script does not re-prove or enlarge it. The elementary
identity layer checked here remains exactly: the zero-run law, the z_max formula, the
run census, the twin/negation sign law, the split criterion, and
the sieve property. The identity checks verify exactly those, over
randomized conductors and at the first ladder rungs. The nine-rung
minima table, the windowed (offset) constants, the transport law,
and every composed clause stay at recorded standing -- see the
claim's doors.

The entry point also runs windowed_table_convention/main.py. That maintained
leg checks two live card fragments and the SHA-256 digest of the retained
windowed table. The frozen independent reconstruction has its own separate
rerun recipe; it is not invoked by this aggregate.

What this checks
----------------
1. Zero-run law: in the purely periodic 2-adic expansion of -b/D
   (odd D, gcd(b, D) = 1; digit recurrence d_i = b_i mod 2,
   b_{i+1} = (b_i + d_i D)/2, states = the coset b<2> mod D), every
   maximal zero-run opening at state b_t has length exactly
   v_2(b_t).
2. z_max formula: the full-period longest zero-run equals
   floor(log2(D/m(C))), m(C) the least element of the state coset
   (verified least element is always odd).
3. Census bijection: maximal zero-runs per period biject with the
   run-closing odd coset elements -- the odd elements y of the
   coset with 2y < D.
4. Sign law: the expansion of +b/D is the expansion of -(D-b)/D
   (twin geometry = negated coset), and the negated coset -b<2>
   equals b<2> iff -1 is in <2> mod D (the split criterion) --
   verified both as group facts and on the digit streams.
5. Sieve property: for nontrivial cosets (C != <2>), no divisor
   d > 1 of m(C) lies in <2> mod D.
6. Ladder rungs: checks 1-3 and 5 at the S-unit conductors
   D = |2^A - 3^K| of the first CF rungs -- D = 5, 13, 7153
   (--quick) and 5077565 (full) -- on the cosets
   +-(D_prev)^{-1}<2> the transport law names (the transport law
   itself is NOT verified here; recorded standing).

Deterministic (seeded); exact integer arithmetic in every verdict.
Exit 0 iff every recorded check passes: the L404 -> L545 relocation-target
check, the identity checks, and the maintained convention pin.

Expected runtime: a few seconds for the full aggregate; the full-period
orbit walk at D = 5077565 dominates.
"""

import math
import random
import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    "Verify L568's identity clauses: zero-run law, z_max formula, "
    "run census, twin negation / split criterion, and the sieve "
    "property, over randomized conductors and the first ladder "
    "rungs, plus the maintained windowed-table convention pin. "
    "Composed clauses stay at recorded standing."
).parse_args()
checker = Checker()


# ---- relocated registry targets -------------------------------------------------
MATH_ROOT = Path(__file__).resolve().parents[3]
RELOCATED_TARGETS = [
    ("g2_divergence/L545_kernel_exact_aggregate_and_pricing/_index.md", "L545", "L404", "[map: charter family"),
]


def relocated_target_ok(relative_path, live_id, source_id, map_fragment):
    target = MATH_ROOT / relative_path
    if not target.is_file():
        return False
    text = target.read_text()
    return (
        f"id: {live_id}\n" in text
        and "status: proved\n" in text
        and "tier: 0\n" in text
        and source_id in text
        and map_fragment in text
    )


checker.check(
    "live relocation target L404 -> L545 exists at its own tier and map",
    all(relocated_target_ok(*target) for target in RELOCATED_TARGETS),
)
rng = random.Random(419)


def orbit(b, d_mod):
    """The state cycle of the digit recurrence: the coset b<2> mod d_mod."""
    states = [b]
    x = (b + (b % 2) * d_mod) // 2
    while x != b:
        states.append(x)
        x = (x + (x % 2) * d_mod) // 2
    return states


def digit_stream(states):
    return [s % 2 for s in states]


def maximal_runs(states):
    """Maximal zero-runs of the cyclic digit stream, as (open_state, length)."""
    n = len(states)
    digits = digit_stream(states)
    if all(d == 0 for d in digits):  # impossible for gcd(b, D) = 1, D > 1
        return []
    runs = []
    for t in range(n):
        if digits[t] == 0 and digits[(t - 1) % n] == 1:
            k, i = 0, t
            while digits[i % n] == 0:
                k, i = k + 1, i + 1
            runs.append((states[t], k))
    return runs


def sample_conductors(count, span):
    pairs = []
    while len(pairs) < count:
        d_mod = rng.randrange(3, span, 2)
        b = rng.randrange(1, d_mod)
        if math.gcd(b, d_mod) == 1 and math.gcd(d_mod, 2) == 1:
            pairs.append((d_mod, b))
    return pairs


def identity_checks(d_mod, b):
    """Return (zero_run_ok, zmax_ok, census_ok, sieve_ok) at one conductor."""
    states = orbit(b, d_mod)
    runs = maximal_runs(states)
    zero_run_ok = all(k == v2(s) for s, k in runs)
    m_c = min(states)
    zmax = max((k for _, k in runs), default=0)
    zmax_ok = (m_c % 2 == 1) and zmax == int(math.log2(d_mod / m_c)) and (
        m_c * 2**zmax < d_mod <= m_c * 2 ** (zmax + 1)
    )
    closers = [y for y in states if y % 2 == 1 and 2 * y < d_mod]
    census_ok = len(runs) == len(closers)
    two_orbit = orbit(1, d_mod)  # the subgroup <2> as the coset of 1
    sieve_ok = True
    if set(states) != set(two_orbit):  # nontrivial coset only
        sieve_ok = all(
            not (m_c % d == 0 and d in set(two_orbit)) for d in range(2, m_c + 1)
        )
    return zero_run_ok, zmax_ok, census_ok, sieve_ok


# ---- 1-3, 5: randomized conductors ----------------------------------------------
n_pairs, span = (300, 2000) if arguments.quick else (1500, 6000)
results = [identity_checks(d_mod, b) for d_mod, b in sample_conductors(n_pairs, span)]
checker.check(
    f"zero-run law: run length = v_2(opening state) at {n_pairs} conductors",
    all(r[0] for r in results),
)
checker.check(
    "z_max = floor(log2(D/m(C))) with m(C) odd, bracketed exactly",
    all(r[1] for r in results),
)
checker.check(
    "census: maximal runs <-> run-closing odd coset elements (2y < D)",
    all(r[2] for r in results),
)
checker.check(
    "sieve: nontrivial coset minima have no divisor > 1 in <2>",
    all(r[3] for r in results),
)

# ---- 4: sign law ------------------------------------------------------------------
sign_pairs = sample_conductors(60 if arguments.quick else 200, 1200)


def twin_ok(d_mod, b):
    # digits of +b/D: x = b/D has d_i = b_i mod 2, b_{i+1} = (b_i - d_i D)/2
    # on states in (-D, 0]; substituting c_i = -b_i maps it exactly onto the
    # -c/D recurrence with c = D - b -- verify stream equality directly.
    plus_states = [-(d_mod - b)]
    x = plus_states[0]
    x2 = (x - (x % 2) * d_mod) // 2  # x % 2 in {0,1} for negative x in python
    while x2 != plus_states[0]:
        plus_states.append(x2)
        x2 = (x2 - (x2 % 2) * d_mod) // 2
    minus_states = orbit(d_mod - b, d_mod)
    stream_eq = [(-s) % 2 for s in plus_states] == [s % 2 for s in minus_states]
    # split criterion: -b<2> = b<2> iff -1 in <2>
    coset = set(orbit(b, d_mod))
    neg_coset = {(-s) % d_mod for s in coset}
    minus_one_in_two = (d_mod - 1) in set(orbit(1, d_mod))
    split_eq = (coset == neg_coset) == minus_one_in_two
    return stream_eq and split_eq


checker.check(
    "twin geometry = negated coset (digit-stream identity)",
    all(twin_ok(d_mod, b) for d_mod, b in sign_pairs),
)

# ---- 6: ladder rungs ---------------------------------------------------------------
RUNGS = [(5, 3, 1), (8, 5, 5), (19, 12, 13)]  # (A, K, D_prev)
if not arguments.quick:
    RUNGS.append((27, 17, 7153))
rung_ok, rung_split = True, []
for a_exp, k_exp, d_prev in RUNGS:
    d_mod = abs(2**a_exp - 3**k_exp)
    inv_prev = pow(d_prev, -1, d_mod)
    for signed in (inv_prev, d_mod - inv_prev):
        if math.gcd(signed, d_mod) != 1:
            rung_ok = False
            continue
        zr, zm, ce, sv = identity_checks(d_mod, signed)
        rung_ok = rung_ok and zr and zm and ce and sv
    rung_split.append((d_mod, (d_mod - 1) in set(orbit(1, d_mod))))
checker.check(
    "identity clauses at ladder rungs D = |2^A - 3^K| on +-(D_prev)^{-1}<2>",
    rung_ok,
)
checker.check(
    "split criterion evaluated at every tested rung (twin data priced)",
    len(rung_split) == len(RUNGS),
)

convention_script = (
    Path(__file__).resolve().parent / "windowed_table_convention" / "main.py"
)
print("==== running windowed_table_convention/main.py", flush=True)
convention_result = subprocess.run([sys.executable, str(convention_script)])
checker.check(
    "maintained windowed-table convention pin "
    f"(child exit {convention_result.returncode})",
    convention_result.returncode == 0,
)

sys.exit(checker.finish())
