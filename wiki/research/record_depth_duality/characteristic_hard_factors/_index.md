---
name: research/record_depth_duality/characteristic_hard_factors
desc: "Complete open boundedness sketch using characteristic hard factors, actual recurrence, an aggregate path charge and a matching record-kernel FAST estimate."
tags: []
sources: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-30T08:05:35Z
---

# research/record_depth_duality/characteristic_hard_factors

[[research/record_depth_duality/_index|..]]

[[research/record_depth_duality/characteristic_hard_factors/arithmetic|arithmetic]]: Finite counterexamples and repaired exact certificates for the still-open dyadic survivor-floor induction.

[[research/record_depth_duality/characteristic_hard_factors/coverage_and_fast|coverage_and_fast]]: Exact failures of constant-piece coverage and local FAST weights, with the remaining aggregate endpoint budget and global kernel estimate stated separately.

[[research/record_depth_duality/characteristic_hard_factors/source_strata/_index|source_strata/]]: Exact first and last correction strata retain absolute gap sources; finite counts and lattice boxes leave the uniform characteristic floor open.

***

The target is that every positive integer orbit of the shortcut map
$T(x)=x/2$ for even $x$, $(3x+1)/2$ for odd $x$, is bounded, as stated in
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]].
This is a complete conditional sketch, not a proof of that target.
The arithmetic floor, arbitrary-path coverage and matching FAST exclusion
remain open. No strict-weakness or keystone certification is claimed.

## Native arithmetic and the chosen factors

Put $L=\log_2(3)$ and $\alpha=L-1$. Retain every mechanical phase and both
boundary conventions. The native difference interface is
[[theory/models_computation/L7956_native_gap_duality/_index|L7956]]:

$$G_A(d)=2d/3\quad(3\mid d),\qquad
G_B(d)=\lfloor(4d+1)/3\rfloor.$$

Write $\mu(w)$ for the least positive surviving gap and $\phi(k)$ for its
minimum over all critical factors of length $k$. The explicit choice
$h_k=C_\alpha[0:k]$ has recurrence window at most $2k$, by
[[theory/models_computation/L9533_characteristic_factor_recurrence/_index|L9533]].
This bound is specific to the characteristic choice. It does not replace
the published all-factor recurrence cost by a linear cost.

Let $S_{-1}=B$, $S_0=A$, $S_1=A^{a_1-1}B$ and
$S_n=S_{n-1}^{a_n}S_{n-2}$ for the partial quotients of $\alpha$.
The initial lengths are $1,2,5,12,41,53,306,665,15601$. The original
anchored native word is $BC_\alpha$; its initial $B$ remains outside the
standard recursion and is never restarted at another endpoint.

## Complete conditional consumer

1. **Record bridge, proved.** Define $D(y)$ as the greatest length of a
   literal path $x_0,\ldots,x_m=y$ with $0<x_j<y$ for $j<m$.
   Repetition would force an earlier occurrence of $y$, so $D(y)\le y-1$.
   The past of every strict record $R_i$ at time $\tau_i$ is such a path,
   hence $\tau_i\le D(R_i)$. An unbounded integer orbit has no repeated
   value; it visits each finite set only finitely often and tends to infinity.
2. **Hard-factor supply [GAP H].** Prove the eventual dyadic-power floor
   [[theory/models_computation/L9536_dyadic_standard_power_floor/_index|L9536]]:
   $\mu(S_n^j)\ge2^{\eta(j-1)q_n}$ for the stated dyadic powers and every
   sufficiently large $n$. By
   [[theory/models_computation/L9537_dyadic_characteristic_floor_transfer/_index|L9537]],
   it gives $\mu(h_k)\ge2^{\eta k/24}$ eventually. Zero growth at an individual
   continued-fraction transition is allowed.
3. **Occurrence and restricted depth, proved conditionally.** Each $h_k$
   has start cover $N\le k+1$. Two groups of $N$ starts on one
   pairwise-distinct literal mechanical path below $y$ produce two actual
   entrances to it. Their positive difference is less than $y$ and obeys
   the guarded gap maps. Thus $\mu(h_k)\ge y$ implies block depth
   $q\le2N+k-2\le3k$, by
   [[theory/models_computation/L9535_priced_hard_factor_transfer/_index|L9535]].
   Each block has at most two shortcut steps. Taking
   $k=\lfloor24\log_2(y)/\eta\rfloor+1$ gives an eventual logarithmic
   bound $B_{\rm mech}(y)\le(144/\eta)\log_2y+O(1)$ for this
   restricted family. The bound uses the original endpoint.
4. **Arbitrary-path charge [GAP W].** Let $B_{\rm mech}(y)$ be the supremum
   of the shortcut lengths of pairwise-distinct literal mechanical pieces,
   using L7956's native maps and with all values at most $y$.
   Prove, for some constants $A,B$, an eventual bound
   $D(y)\le A\log_2(y+1)+B B_{\rm mech}(y)$ at divergent endpoints, or another
   endpoint-preserving coverage theorem with the same consequence.
   Together with the restricted estimate it would give
   $D(y)\le C\log_2 y$ eventually at those endpoints, for every
   $C>A+144B/\eta$ (with nonnegative charge constants). A constant number of
   mechanical or narrow pieces is false by
   [[theory/models_computation/L9538_unbounded_mechanical_piece_count/_index|L9538]].
5. **Matching FAST [GAP F].** Exclude divergent orbits with
   $\tau_i\le C\log_2R_i$ eventually. A sufficient route is uniform decay
   $K_{\beta,s}(y)\le C_\beta y^{-t}$ with
   $\log_2(1/\beta)/t<1/C$, by
   [[theory/models_computation/L9539_discounted_record_kernel_bridge/_index|L9539]].
   The kernel keeps one original start as a summand at every record.
   The elementary decay in
   [[theory/models_computation/L9543_elementary_record_rate/_index|L9543]]
   gives rate ratio exactly $\alpha$, insufficient when $C>1/\alpha$.
   An improvement meeting the displayed strict ratio remains unproved.
   Local residue and valuation weights encounter exact reset counterexamples.
6. **Conclusion, conditional.** The depth estimate forces every divergent
   orbit into the class excluded by FAST. Thus these inputs imply boundedness.
   Conversely boundedness makes the divergent-endpoint and divergent-orbit
   assertions vacuous. Their conjunction is not a claimed strict weakening.

The logarithmic route is conditional on the chosen characteristic floor.
If a different hard-factor family is available only with the published
all-factor window $R(k)=k+q_n+q_{n+1}-1$, $q_n\le k<q_{n+1}$, then the
qualified published estimate in
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] supplies only
$R(k)=O(k^{133/10})$ at that source standing. The restricted cutoff is then
polylogarithmic with exponent $133/10$. A positive exponential-record FAST
statement alone does not match that cutoff: a separate $\mathrm{FAST}_g$
exclusion is required for the actual $g$.

An alternative [[research/record_depth_duality/escaping_images/_index|complete
conditional route]] replaces the hard-factor coverage supplier by pressure
on maximal escaping images of the same interval. It proves the exact
image-depth and collision identities, and states the pressure and matching
distinct-source FAST floor as separate open inputs. This route bypasses
H if its own inputs are proved; no implication from H to that pressure is
known. Its finite unary interval certificates do not establish H or change
the all-factor recurrence price above.

For calibration, [[theory/models_computation/L7954_odd_window_depth_bound/_index|L7954]]
already gives pointwise sublinear depth at author standing. Logarithmic
depth and a matching FAST theorem remain the missing conclusions.

## Exact arithmetic frontier

[[theory/models_computation/L9541_exact_guarded_composition_certificates/_index|L9541]]
retains the source/image graph through ordered concatenation. It gives an
exact cyclic-interval exclusion condition and an equivalent signed lattice
box. Both interfaces pass finite first tests, including the separate initial
$B$; neither supplies the needed uniform exclusion at 306 or 665.
[[theory/models_computation/L9540_close_pairs_in_gap_domains/_index|L9540]]
shows why global spacing is the wrong invariant: every critical domain has
two points at distance at most three, far from its origin if necessary.
The hard floor concerns distance from the original source zero, not spacing
everywhere in the domain.

The next arithmetic attempt is a recursive exclusion of the specific cyclic
intervals for dyadic powers, with source and image paired throughout.
[[theory/models_computation/L9545_bounded_guarded_queries/_index|L9545]]
supplies terminating bounded source/image queries and exact periodic batching.
Its finite tests validate interval exclusion, including the separate initial
$B$, but inherit their 306/665 floors from a short common prefix.
An interval-cover induction must produce proportional new scale gain;
increasing a minimum census or a query cap does not supply it. Signed lattice
cuts remain usable only when their exclusions are proved exact.

For the independent FAST input,
[[theory/models_computation/L9542_record_power_cut/_index|L9542]]
gives exact record renewal and a sufficient contraction criterion at
$\lfloor y^\theta\rfloor$. In the useful rate range,
$\theta\ge1/\log_2(3)$ is impossible. For smaller $\theta$, positive
cut contraction is equivalent up to strict margins to a uniform slow-passage
bound on the actual cut edges, a stronger requirement than a statement about
one fixed starting orbit. That passage-time bound remains open.

## Controls and integrality

The rotation recurrence is combinatorial and applies independently of
Collatz. The native difference identity uses coefficient three and its signed
guards. The same gap system also describes the native $3x-1$ pairs, whose
cycles $[1]$, $[5,7,10]$ and
$[17,25,37,55,82,41,61,91,136,68,34]$ remain intact. They are not strict
record paths, so they do not refute boundedness or the literal consumer.
No step discards these cycles.

For $5x+1$, the native length-three block has inputs $2,3,4$ and outputs
$3,4,6$: equal input gaps give unequal output gaps. The coefficient-three
autonomous difference rule is unavailable. The cycle $[1,3,8,4,2]$ remains.
No assertion about divergence for that map is used.

Integrality enters in every exact cylinder guard, in actual distinct
entrances below the fixed endpoint, and in the fixed-start summand of the
record kernel. The CRT construction of large translated pairs is legitimate
for the domain counterexample; it cannot choose the endpoint of the orbit
being studied. Neither densities nor arbitrary 2-adic starts supply that step.
