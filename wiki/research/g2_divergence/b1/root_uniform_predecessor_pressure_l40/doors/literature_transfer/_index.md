---
name: research/g2_divergence/b1/root_uniform_predecessor_pressure_l40/doors/literature_transfer
desc: |
  Dormant door: derive a C-native predecessor floor by transferring
  Krasikov-Lagarias 2003 (map T, every target a with 3 nmid a,
  pi_a(x) >= x^0.84 for x >= x_0(a)) through Pred_T subset Pred_C.
  Gives a far higher exponent but an ineffective threshold and, at
  the effective internal level (Thm 2.2), a T-cycle target
  exclusion and only the classes == 2 (mod 3); not taken because
  L40's value is explicit constants with K = 1 and no cycle exclusion.
tags: []
sources: []
status: dormant
created: 2026-07-23T20:05:00Z
updated: 2026-10-07T21:02:08Z
---

# research/g2_divergence/b1/root_uniform_predecessor_pressure_l40/doors/literature_transfer

[[research/g2_divergence/b1/root_uniform_predecessor_pressure_l40/doors/_index|..]]

***

**Status: dormant** (viable for what it gives; it cannot give what
this claim is for).

**The approach.** Krasikov-Lagarias 2003 (Bounds for the 3x+1 problem
using difference inequalities, Acta Arith. 109; arXiv:math/0205002)
prove, for the shortcut map T(n) = n/2 (n even), (3n + 1)/2 (n odd):

- **Theorem 6.1:** for each positive target a with 3 nmid a,
  pi_a(x) = #{n <= x : T^j(n) = a, some j} satisfies
  pi_a(x) >= x^0.84 for all sufficiently large x >= x_0(a). The
  threshold x_0(a) is unspecified -- ineffective as stated -- and the
  k = 11 feasible point behind the exponent was computed numerically,
  without a stated exact-arithmetic feasibility verification.
- **Theorem 2.2 (the effective internal form; printed page 5):** with
  phi_k^m(y) = inf{pi*_a(2^y a) : a == m (mod 3^k), a not in a
  T-cycle} (the printed display has 3^j, the surrounding sentences
  3^k; printed page 3), if 1 <= lambda <= 2 and their linear
  program LNT_k(lambda) has a feasible solution with principals
  1 <= c_k^m <= C_k^max, then for every m in [3^k] -- the classes
  m mod 3^k with m == 2 (mod 3) -- and every real y >= 0,
  phi_k^m(y) >= (c_k^m / (4 max c_k^m)) lambda^y: scale-free,
  K = 1, but quantified only over NON-CYCLE targets in those
  classes. For k = 11: lambda = 1.7922310 (gamma about 0.84175),
  C_max = 98.4009647, so c about 1/394 (Table 2's numerical data;
  see [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|the Theorem 2.2 extraction]]).

T-orbit values are a subsequence of C-orbit values, so
Pred_T(m) subset Pred_C(m) and either bound transfers to P_m in the
>= direction (Theorem 2.2's only for roots m == 2 (mod 3) off T-cycles).
The transfer route thus yields a C-statement at exponent 0.84 -- far
above anything the ladder in this area certifies. A C-native linear
statement now has a claimed source:
[[../library/mazur_2026_positive_lower_density_predecessors/theorem_1_1|Mazur's
predecessor-density theorem]] (claims checked; an unrefereed preprint
whose Lean development is not built here) gives P_m(x) >= c_m x for
all large x, positive lower natural density of Pred(m), for every
root m with 3 nmid m, cycle members included, with c_m and the
threshold depending on m and not effective. Loss (1) below applies to
it unchanged; losses (2) and (3) do not, but its own standing is
weaker than the refereed import's.

**Why it was not taken.** Three losses, each fatal to the intended
use. (1) Effectivity: Theorem 6.1's threshold is ineffective, and a
floor consumed by downstream counting arguments needs K = 1 --
"all real x >= m", not "x large depending on the root". (2) Cycle
exclusion: the effective form (Thm 2.2) excludes targets lying in
T-cycles, and covers only the classes == 2 (mod 3) as stated; a
corpus that must not assume "no nontrivial cycles" cannot afford the
exclusion; L40 includes cycle members (the evidence
exercises the trivial-cycle roots 1 and 4 explicitly). (3) Provenance:
the k = 11 point is numerical; this area's discipline is
exact-rational certificates. The door stays dormant rather than
walled: transferring Thm 6.1 verbatim is sound for what it states,
and any future claim needing only an ineffective high-exponent floor
could open it. The C-native ladder (L52, L148, L149) is the
effective-constants route to closing the exponent gap.
