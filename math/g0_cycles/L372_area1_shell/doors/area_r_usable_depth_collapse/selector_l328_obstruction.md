---
name: g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_l328_obstruction
title: The L328 selector-inference obstruction
desc: |
  Candidate theorem (tier 0): no argument whose Diophantine input is the
  L328 measure together with a finite prefix of the continued fraction
  of log2 3 can prove that every sufficiently large Cond_3-failing level
  admits a depth satisfying (W). Walling brick: the 2-tail countermodel
  beta_n (any given certified prefix followed by the periodic tail
  2-bar) satisfies L328's inequality strictly more strongly than log2 3
  does, has all its W1-admissible depths inside the prefix, and fails
  (W) at every depth from an explicit level j*(n) on while Cond_3 also
  fails there — L328 cannot distinguish beta_n from log2 3. Exact data
  at prefixes n = 10..120; explicit killing level j*(10) = 950. The
  missing input is new continued-fraction arithmetic special to log2 3:
  a bound on the low-digit run following the last W1-admissible depth.
  Checker: evidence/depth_free/de_b_certificate.py.
tags: []
sources: []
created: 2026-07-30T17:33:52Z
updated: 2026-07-30T17:33:52Z
---

# The L328 selector-inference obstruction

**Standing: author-recorded, tier 0, audit open.** Candidate proof awaiting
adversarial audit. Consumes L328 at its live tier and the corpus's own
(H3-W)/(H3-G)/(H1) statements verbatim; mints nothing; promotes nothing.

## Statement

Let (W), (G), Cond_3 be as in `selector_theorem.md`. Then **no argument whose
Diophantine input is the L328 measure together with a finite prefix of the
continued fraction of log_2 3 can prove that every sufficiently large
Cond_3-failing level admits a depth satisfying (W)**.

Precisely, for every n whose prefix digits are all at most 358, let

    beta_n = [a_0; a_1, ..., a_{n-1}, 2, 2, 2, ...]

be that prefix of log_2 3 followed by the periodic tail 2-bar. Then:

1. beta_n satisfies L328's inequality strictly more strongly than log_2 3 does:
   all its partial quotients are at most A = max(prefix, 2), so
   |beta_n − p/q| > 1/((A+2) q^2) >= 1/(360 q^(14.3)) for all integers p and all
   q >= 1, and it satisfies L328's CF-denominator interface
   q_{k+1} < 360 q_k^(133/10) as well;
2. beta_n's W1-admissible depths all lie inside the prefix, because on the tail
   a_{r+1} = 2 forces N_r = 2(p_{r+1}−p_r) − b − 23 = −p_r + p_{r−1} − 21 < 0;
3. W2's right side q_j(q_j+q_{j+1})9^(m−2) increases strictly without bound in
   j while each admissible depth's left side 2^{N_r} q_{r+1}^4 is fixed, so
   there is an explicit finite j*(n) beyond which **no** depth satisfies (W);
4. Cond_3 fails on the tail by its first disjunct
   (q_j − 3q_{j−1} = q_{j−2} − q_{j−1} < 0), so the killed levels are exactly
   the levels bar item 4 needs.

Since beta_n agrees with log_2 3 on the first n digits and satisfies L328, any
proof using only those inputs would apply to beta_n and contradict (3).

## What remains, exactly

The missing input is **new continued-fraction arithmetic special to log_2 3**:
a bound on the length of the low-digit run following the last W1-admissible
depth. See the companion pages (`renewal_reach.md` and the door's frontier
note): the run must beat the (G) ceiling, and the sharp adversary is the
digit 1, not the pair {1,2}.

## Exact data (re-runnable, no floats)

Certified digits come from rational brackets for ln2 = 2·atanh(1/3) and
ln3 = ln2 + 2·atanh(1/5) with explicit tail bounds, log_2 3 = ln3/ln2 as an
interval, and the Euclidean algorithm run on both endpoints keeping only the
common prefix.

| prefix n | max digit | A+2 | L328 dominated | admissible depths | all inside prefix |
|---:|---:|---:|:--|---:|:--|
| 10 | 23 | 25 | yes | {6, 8} | yes |
| 15 | 55 | 57 | yes | {6, 8, 13} | yes |
| 30 | 55 | 57 | yes | 11 depths | yes |
| 60 | 55 | 57 | yes | 23 depths | yes |
| 120 | 55 | 57 | yes | 44 depths | yes |

Explicit killing level for n = 10: **j\*(10) = 950** (bisection; the r = 8
comparison at j = 950 is 21600 bits against 21609 bits, so the failure is real
but narrow, and permanent since the right side increases).

The kill is a (W) expiration, not a (G) failure: at j\* = 950 the last
active depth (r = 8) still satisfies (G) while (W) fails there — the
2-bar self-repairs the coefficient gap forever and expires every
window. Moreover Cond_3 fails at every level of the 2-bar tail
(q_j < 3q_{j-1} throughout), so DE(b)'s restriction to Cond_3-failing
levels gives the family no escape. (Clause attribution: 2.10,
[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/demand_set|demand_set]].)

    python3 evidence/depth_free/de_b_certificate.py > /tmp/de_b.json   # prints JSON to stdout; exit 0
    # read: generalised_obstruction, explicit_killing_levels

## Sign-site and fences

The +1 sign-site lies upstream in rho and L618's determinant. This obstruction
is deliberately *before* that transfer: no depth reaches the selector, so no
sign-bearing F_0/F_3 pinch is available. It is not a sign-blind exclusion; it
is a proof that the proposed sign-bearing instrument lacks its availability
input. It makes no descent, positivity, census, or universal-gcd claim, and does
not evade L5/L118/L167. It agrees with the live L328 card's own stated scope:
the measure tames large partial quotients and supplies no recurring
continued-fraction growth lower bound.

**Provenance.** The ten-digit witness is ATTACK 2.9's, independently
re-derived by CONVERGE 2.9 from the corpus hypotheses. The generalisation to
every finite prefix is CONVERGE 2.9's. Tier 0 throughout.
