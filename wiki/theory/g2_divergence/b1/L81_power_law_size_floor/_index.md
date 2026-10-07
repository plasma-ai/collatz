---
name: theory/g2_divergence/b1/L81_power_law_size_floor
desc: |
  L81 (power-law size floor): a nonempty bad set B forces power-law
  growth -- there is an odd m in S_V such that
  N_B(x) >= (1/4)(x/(3m+1))^(9/40) for all real x >= 3m+1. The
  mod-3 bridge (S_V oddness, fertility of 3m+1, Pred(3m+1) inside
  B) chains L9's bad-set structure into L40's root-uniform
  predecessor floor. The corpus's first "nonempty B forces
  power-law size" theorem; constants absolute. Proved; map: C.
tags: []
sources: []
id: L81
statement: |
  Charter map C on Z_{>=1}: C(n) = n/2 for even n, C(n) = 3n + 1
  for odd n; T the shortcut map (T(n) = n/2 for even n,
  (3n + 1)/2 for odd n). Let
  B = {n in Z_{>=1} : the C-orbit of n never contains 1}, V = 2^68
  (the verified convergence floor of L9(b)), sigma_T(n) the least
  k >= 1 with T^k(n) < n (infinity if none),
  S_V = {m > V : sigma_T(m) = infinity}, and
  N_B(x) = #(B cap [1, x]). For y in Z_{>=1} let
  Pred(y) = {n in Z_{>=1} : C^k(n) = y for some k >= 0} (k = 0
  allowed, so y in Pred(y)) and P_y(x) = #(Pred(y) cap [1, x]).
  If B is nonempty, then there exists an odd m in S_V (necessarily
  m > V) such that, with m' := 3m + 1:
  (i) 3 does not divide m', and m' in B with m' > 3V;
  (ii) Pred(m') is a subset of B;
  (iii) for every real x >= m':
  N_B(x) >= P_{m'}(x) >= (1/4) (x/(3m+1))^(9/40).
  The exponent 9/40 and constant 1/4 are absolute (independent of
  m); no averaging, no density input, no exceptional set. [map: C;
  sigma_T enters only through the definition of S_V]
status: proved
tier: 0
depends_on:
  - L9
  - L40
created: 2026-07-23T20:55:00Z
updated: 2026-10-07T22:39:40Z
---

# theory/g2_divergence/b1/L81_power_law_size_floor

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L81_power_law_size_floor/_proof|_proof]]: Proof of L81 (power-law size floor): the mod-3 bridge (S_V
witnesses are odd, the shifted root 3m+1 is fertile and in B,
predecessors of a B-element lie in B) followed by the two-line
consumption of L40's root-uniform predecessor floor at the root
3m+1. Four steps, each elementary given L9 and L40.

[[theory/g2_divergence/b1/L81_power_law_size_floor/evidence/_index|evidence/]]: Machine evidence for L81: exhaustive bridge arithmetic
(S_V-oddness forcing, mod-3 fertility of 3m+1, the trivial cycle
1 -> 4 -> 2 -> 1), the consumed L40 integer certificates, and the
end-to-end floor inequality at concrete shifted roots over all
real x by exact integer comparisons. Documents the
not-machine-checkable conditional B-side split.

***

**Significance.** The classical frontier bounds stopping times and
orbit minima almost everywhere or bounds the tree of 1 from below; no
upper density bound on the bad set B itself is known. This claim is
the first statement of another shape held by this corpus: a LOWER
structural floor forced on B itself by mere nonemptiness. If B is
nonempty at all, it is infinite with counting function bounded below by
a fixed positive power of x. The
proof converts the root-uniform predecessor pressure of
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]
(the counting engine consumed at the shifted root 3m + 1) into
unconditional B-structure via the forward closure and orbit-minimum
structure of
[[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]] (the source of the
witness m and of B's closure properties); no statistics are consumed.

**The mod-3 bridge.** L40's floor holds only at roots not divisible by
3, and nothing guarantees a hypothetical bad element avoids the
residue 0 mod 3. The bridge is the observation that S_V witnesses are
forced odd (an even m has T(m) = m/2 < m, so sigma_T(m) = 1), and one
forward C-step from an odd m lands on m' = 3m + 1 == 1 (mod 3) -- a
fertile root inside B by forward closure. Counting then happens at m',
which costs exactly the (3m + 1) in the denominator of the floor.

**Honesty: conditional shape, absolute constants.** The theorem is
conditional on B nonempty -- if the Collatz conjecture holds it is
vacuously true. Its value is as a rigidity constraint on the
hypothetical: any world with a bad element carries a power-law-sized
bad set, which is what a contradiction-seeking program gets to attack.
The 9/40 and 1/4 are L40's absolute constants, uniform in the root by
that claim's quantifiers -- NOT extrapolated from finitely many roots;
the witness parameter m enters only through the explicit
(x/(3m+1))^(9/40) scaling. No finite-instance input appears anywhere
in the chain.

**Honesty: no clash with any density statement -- and exactly why.** No
zero-density statement about B is known: the classical almost-everywhere results
(finite stopping time, orbits dipping below n^theta, Tao's almost-bounded values
in logarithmic density) bound stopping times and orbit minima, not B. Power
growth x^theta with theta = 9/40 < 1 would in any case be compatible with a
zero-density statement, which kills density, not power-law size. The residual
gap to a contradiction ("B nonempty => impossible") is therefore two things: the
exponent (a clash needs the uniform theta pushed to 1, positive lower density
somewhere) and a density ceiling on B, which is itself open. Two fences bound
the routes:
counting-grade inputs alone cannot force the complementary density ceiling (the
two-track witness behind [[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]],
consumed through the covariance lens of
[[theory/g2_divergence/b1/L53_relabeling_covariance/_index|L53]]), and the missing
input is +1-specific. The
[[research/g2_divergence/b1/power_law_size_floor_l81/doors/density_clash/_index|density_clash
door]] records this attack surface; the
[[research/g2_divergence/b1/power_law_size_floor_l81/doors/theta_ladder/_index|theta_ladder
door]] records the exponent-raising route, whose first materialized rung is
[[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|L104]] (the same bridge
consuming a sharper floor at 27/64).

**Witness bookkeeping.** Any m in S_V works; no minimality is used.
By L9(d) every B-orbit passes through a minimum which lies in S_V, so
the floor can be instantiated at (the successor of) any B-orbit
minimum; the constant only improves with smaller m.

**How to verify.** [_proof.md](_proof.md) is the complete argument --
four steps, each elementary given L9 and L40. `evidence/main.py`
machine-checks every load-bearing computation: the bridge arithmetic
(S_V-oddness forcing, the mod-3 congruence of 3m + 1, the trivial
cycle 1 -> 4 -> 2 -> 1), the consumed L40 certificates, and the
end-to-end floor inequality (iii) at concrete shifted roots over all
real x by exact integer comparisons. The B-side inequality
N_B(x) >= P_{m'}(x) is conditional on a hypothetical bad element and
is not machine-checkable; the evidence documents that split.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L81 as the first transport of its predecessor ladder to bad-set size:
the unconditional power-law floor a nonempty B must carry]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). The statement is faithful to what the argument
proves: every quantifier is as written, and the dependency chain (L9,
L40) is filed in this corpus. Recorded by its author (tier 0). This card
describes a fresh-context refutation review that matched the filed
statement to the registry row of record (the two derived clauses "m is
necessarily > V" and "m' > 3V" are editorial additions — immediate
consequences of S_V's definition, proved in Step 2, content-equivalent
to the row); re-derived all four proof steps hostilely (the oddness
forcing, the congruence-plus-membership bridge via L9(a)/(d), the
exhaustive two-case Pred-closure split against the trivial cycle, and
the L40 interface with no quantifier weakening, its Cert-1/Cert-2
reduction verified on its home page); confirmed both evidence modes
green with three mutation probes convicting red and fast; and mounted
original attacks — a sterile-root negative control (Pred(y) is exactly
the bare ray for 3 | y, and the floor shape genuinely fails there at
t = 2^40), a 201-root bridge battery, fertility swept to 10^7, and
random-point equivalence probes on the 40th-power integer encoding — all
of which failed to refute the claim. The review's one substantive
finding (the primary evidence has no negative control and its X = 2^18
sweep cannot discriminate a power floor from a sterile ray count) is
closed by the review's harness, retained verbatim under
[[theory/g2_divergence/b1/L81_power_law_size_floor/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier. No
record of that review (subject paths, date, scope, verdict, grade) is
retained. On 2026-10-07 the Significance, the density honesty paragraph and
the roadmap were corrected: they had spoken of known zero-density statements
about B, and none is known.

## Roadmap

The delivered bridge and the described scrutiny are folded into the
standing prose. The verification record and the doors:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  paths, the date they were frozen and its verdict, graded by a
  separate grader, with the dependencies L9 and L40 reading tier at
  least 1 at filing (L9 reads tier 1 in the live ledger; L40 reads
  tier 0). The review described in Standing has none; the retained
  harness is a leg, not a report.

- [ ] Raise the floor exponent through the floor-agnostic bridge --
  [[research/g2_divergence/b1/power_law_size_floor_l81/doors/theta_ladder/_index|theta_ladder]]
  (first rung materialized as L104 at 27/64).
- [ ] Push theta to 1 for the terminal clash with a density ceiling on B
  (itself open) --
  [[research/g2_divergence/b1/power_law_size_floor_l81/doors/density_clash/_index|density_clash]]
  (fenced twice: covariance and the two-track witness).

**Next:**

1. Land further predecessor-floor rungs over L40's tree machinery and
   consume each through the bridge (theta_ladder; every rung is a
   two-line consumption).
2. Attack the density_clash fences head-on: the missing input is
   +1-specific, and the named invariant candidate is excursion
   control.

## Research

Approaches and exploratory work concerning L81 are collected in
[[research/g2_divergence/b1/power_law_size_floor_l81/_index|its research collection]].
