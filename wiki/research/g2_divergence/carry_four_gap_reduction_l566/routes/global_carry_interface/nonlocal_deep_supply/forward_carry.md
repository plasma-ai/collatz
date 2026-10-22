---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/forward_carry
desc: |
  Actual forward carry gives qualitative smallness but not a power of the
  same bridge height. Guaranteed deep-run pairs admit a two-term estimate
  retaining their prime-to-six cores. A stronger value-tail rate is available,
  while the required cofactor and height coupling remains open.
tags: []
sources: []
created: 2026-10-21T07:21:33Z
updated: 2026-10-21T07:21:33Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/forward_carry

These are author derivations and attempted forcing links by Plasma AI for the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/_index|fixed-orbit
DEEP sketch]]. Neither argument supplies a DEEP exclusion. The first keeps
the actual bridge carry; the second uses events whose existence is already
proved, so that an absent mechanical inventory is not silently discarded.

## Actual carry as a forward-tail charge

Use the notation of
[[theory/g2_divergence/L925_large_power_bridge_separation/_index|L925]],
and let b be the value just after the actual old power u^r. For its actual
separator h, of length L, weight J and carry c_h, put

\[
 P_h=\prod_{\substack{0\le i<L\\T^i(b)\ { \rm odd}}}
       \left(1+\frac1{3T^i(b)}\right),
 \qquad \eta_h=P_h-1.
\]

Multiplying the actual one-step ratios and comparing with the affine
formula gives

\[
 T^L(b)=\frac{3^J}{2^L}bP_h,
 \qquad c_h=3^J b\eta_h.                            \tag{1}
\]

Thus the carry is not discarded or replaced by an independent random
variable. The bridge defect W and height H in L925 satisfy

\[
 \frac{|W|}{H}
 \le a_0+b_0+(1+a_0)\eta_h,
 \quad
 a_0=\frac{c_u}{3^{rK}|y|},
 \quad b_0=\frac{c_v}{2^{sB}|z|}.                    \tag{2}
\]

Indeed, H is at least each of
|y|3^{J+rK} max(2^B,3^N) and
|z|2^{L+sB} max(2^A,3^K). These bound the first and third
terms of W by a_0 H and b_0 H. For the middle term use (1)
and |delta_u|b<=c_u+3^{rK}|y|. No sign assumption beyond
the stated nonzero lifts is required.

In the near-critical mechanical bands, the carry bounds give

\[
 a_0\le4A3^{-(r-1)K},
 \qquad b_0\le4B2^{-(s-1)B}.                        \tag{3}
\]

The proposed forcing step was to make the right side of (2) smaller
than a fixed negative power of this same H. With L925(a), it would give

\[
 \kappa(C,\epsilon)H^{-\epsilon}
 \le a_0+b_0+(1+a_0)\eta_h.                         \tag{4}
\]

The available full-forward input is weaker. Provisionally use
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683's
finite reciprocal mass on a divergent orbit]], at tier 0 with its export
qualification. It implies, uniformly over every finite actual bridge
starting at time t,

\[
 0\le\eta_h\le
 \exp\left(\frac13\sum_{i\ge t}\frac1{x_i}\right)-1
 \longrightarrow0.                                \tag{5}
\]

For disjoint bridges it also gives a finite sum of log(1+eta_h).
This uses the full future of one fixed positive integer orbit. It gives
no rate relative to H, which includes the entire variable bridge length.

**Deciding result and post-mortem.** Qualitative convergence, even
summability, does not contradict (4). The exact scalar comparison

\[
 H_i=2^{i^2},\qquad e_i=2^{-i},\qquad
 \sum_{i\ge1}e_i=1,
 \qquad
 e_i\ge2^{-1/(4\epsilon)}H_i^{-\epsilon}
 \quad(\epsilon>0)                                  \tag{6}
\]

follows by completing the square in epsilon*i^2-i. It accommodates
every fixed-epsilon lower bound with its own constant. This is a
counterexample to an inference about scalar rates, not a positive
Collatz orbit or a counterexample to Div/H2/NT. Choosing epsilon anew
for each event would invalidate the source application.

The return route therefore needs a new estimate of carry smallness
relative to the same bridge height, or a proved family of lower charges
whose sum diverges. Finite reciprocal mass and cofinality alone do not
provide either. The bridge spacing theorem remains valid, but this
attempt to turn it into a return contradiction fails at a precise rate
comparison. Since it also presupposes a mechanical family, the next
operation starts with guaranteed odd-run events instead.

## Guaranteed deep runs and their actual core charge

Under H2_V and unbounded odd depths,
[[theory/g2_divergence/L882_pd_separated_deep_bridge_growth/_index|L882]]
supplies an actual cofinal sequence of maximal odd runs with increasing
depths. For two successive selected runs write their starts as

\[
 x=2^d m-1,\qquad x'=2^{d'}m'-1,
\]

where m,m' are positive odd integers. Their actual separator h starts
after the first run and ends at the second start. It begins and ends
with zero, has length L and weight J, and contains a shallow pd
checkpoint. Put

\[
 Q_h=c_h+2^L-3^J,
 \qquad H=2^{L+d'}m',\qquad D=3^{J+d}m.
\]

The exact actual identity and sign are

\[
 H-D=Q_h>0.                                         \tag{7}
\]

For a positive odd integer m define its prime-to-six part by
R(m)=m/3^{v_3(m)}. This definition does not assume it is bounded or
has finitely many possible primes. Apply Evertse's published Theorem 2
over the rationals with S consisting of the infinite, 2-adic and
3-adic places, T consisting of the infinite place, and the two terms
H,-D. They and their sum are nonzero by (7), and

\[
 \prod_{v\in S}|H|_v=R(m'),
 \qquad \prod_{v\in S}|D|_v=R(m).
\]

Consequently, for every fixed epsilon>0, a positive constant c_epsilon
independent of these event parameters satisfies

\[
 R(m)R(m')Q_h\ge c_\epsilon H^{1-\epsilon},
 \quad\text{or}\quad
 R(m)R(m')\chi_h\ge c_\epsilon H^{-\epsilon},
 \qquad \chi_h=Q_h/H.                               \tag{8}
\]

This application does not claim that the two terms are S-units. The
extra factors in (8) are exactly what the source requires for their
primes outside S. The source statement, proof reading and unread
Schlickewei input are as disclosed in
[[theory/g2_divergence/L925_large_power_bridge_separation/_proof|L925's
source boundary]]. No independent source audit is asserted.

Primitive normalization is allowed, but does not remove the core debt
for free. Let g=gcd(H,D)=gcd(Q_h,D), which is odd. Applying the same
theorem to H/g,-D/g instead gives

\[
 \frac{R(m)R(m')}{R(g)^2}\chi_h
 \ge c_\epsilon(H/g)^{-\epsilon}.                  \tag{8a}
\]

This is the exact benefit of a common divisor; a claim that both
coefficients become S-units would require R(m)R(m')=R(g)^2.

There is a full-forward interpretation of chi_h. In the coordinate
U=x+1, an odd step is U'=3U/2 and an even step is U'=(U+1)/2.
For the actual states U_i along h this gives

\[
 \frac H D=\prod_{\substack{i\in h\\x_i\ { \rm even}}}
           \left(1+\frac1{U_i}\right),
 \qquad
 0<\chi_h=1-\prod_{\substack{i\in h\\x_i\ { \rm even}}}
           \left(1-\frac1{U_i+1}\right)
 \le\sum_{\substack{i\in h\\x_i\ { \rm even}}}\frac1{x_i+1}.
                                                               \tag{9}
\]

L683 therefore makes these chi_h summable on the disjoint selected
bridges, conditionally on its stated standing. It does not bound their
core-weighted versions in (8). Indeed, since the first step of h is
even, its first state is U_0=3^d m, and

\[
 \chi_h\ge\frac1{3^d m+1}.                          \tag{10}
\]

Holding this old run fixed and choosing a much deeper later run cannot
by itself make chi_h arbitrarily small: the first carry charge has
already been incurred. This is why a diagonal choice of next depths
does not repair the missing rate.

## Exact alternative obligation and its discrimination

A sufficient exclusion, covering absence of mechanical inventory, would
be the following joint estimate on a cofinal subsequence of these
guaranteed actual run pairs: for some fixed delta>0,

\[
 R(m)R(m')\chi_h\le H^{-\delta}.                     \tag{11}
\]

Then H tends to infinity with d', and (8) with the single choice
epsilon=delta/2 is contradictory. The exponents, core factors and
carry in (11) must all belong to the same actual pairs. No claim that
(11) follows from the target hypotheses, or is equivalent to DEEP,
is made.

A more permissive sufficient link replaces the left side of (11) by
R(m)R(m')chi_h/R(g)^2 and its height by H/g. Under the provisional
reciprocal-mass input, chi_h tends to zero; since Q_h/g is a positive
integer, H/g>=1/chi_h tends to infinity too. Thus (8a) gives the
same contradiction at a fixed epsilon=delta/2. The normalized link
is also open.

The first test used the positive finite completions of
B_j=(1110)^(2j)1^(j+3)0. For prefix counts 2,4,8,12,16, all
37 successive exceptional-run pairs obey (7) and (9). Their selected
depth-3 checkpoints satisfy pd against the entire actual future, by
the finite profile and the universal-tail bound of
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|L829]].
Nevertheless every one has R(m)R(m')chi_h>1. The
same controls have gcd(H,D)=1 in all 37 pairs, so the primitive
normalization does not reduce a single coefficient factor. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/_index|exact
evidence]] retains their deterministic seeds and the full inequalities.
These different finite positive seeds do not satisfy a claimed common
Div/H2/global-NT hypothesis; they test only the proposed inference from
finite realizability and genuine pd checkpoints.

**Post-mortem and choice.** Replacing mechanical events by L882's actual
run pairs pays the absent-inventory debt at the level of event existence.
It loses the bounded-coefficient hypothesis and incurs the exact core
factors in (8). The available reciprocal mass cannot absorb them; even
primitive normalization requires new arithmetic on their common divisor,
which is absent in the tested positive pd controls. Even
removing both factors from (8) would leave the scalar rate obstruction
(6). Depth selection cannot repair that obstruction because of (10).
Thus neither this argument nor the mechanical-return argument forces a
contradiction. The next discriminating input would have to couple these
prime-to-six cores and the bridge charge using the same fixed integer
orbit and its full pd/NT conditions. A new word model, an upper Cesaro
bound, or finite compactness would not provide that coupling.

The hypothesis roles are explicit. H2 and unbounded depths supply the
actual run sequence and the lower separator bound
L>=ceil(3(d'-V)/2). Div makes tail minima and reciprocal-tail questions
meaningful and permits the provisional use of L683. Global NT is part
of the target but has supplied no rate, upper separator bound or core
estimate in either attempt. Full actual evolution supplies (1), (7)
and (9), and the full-forward pd certificates in the controls. No
unused hypothesis is counted as a proved forcing link.

In particular, put R_0(t)=3^(O_0(t))/2^t. For every fixed base b,
the actual tail product is R_b(N)=R_0(b+N)/R_0(b). Global NT is
therefore equivalent to R_0(t) tending to infinity. Its tail threshold
may depend on b. Applying it to the moving bases of the selected
bridges does not give a uniform threshold, a bound on L, or a power
rate for either carry charge. Such uniformity would be an additional
link, not a consequence of the words “every tail”.

## Quantitative source input and the unresolved comparison

The published spatial count used behind FLOOR is stronger than its
summability conclusion. [[theory/g2_divergence/L926_actual_bridge_core_escape/_index|L926]]
uses that count on the full divergent orbit to obtain chi_h<=K M^(-gamma),
where M is the minimum actual value along the same separator and gamma>0
is fixed. With B=R(m)R(m')/R(g)^2 and mathcal_H=H/g, (8a) becomes
B>=c_epsilon M^gamma mathcal_H^(-epsilon). This is a value-rate
comparison, not an upper bound on B or mathcal_H.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/core_recurrence|core-recurrence
attempt]] supplies the corresponding deciding tests and post-mortems.
Its positive whole-future pd family has chi_h=5/mathcal_H and
M comparable to mathcal_H, but B chi_h tends to infinity. Thus
even this stronger charge rate does not absorb the primitive core
factors. Actual nonlocal splicing sometimes lowers B, as the retained
orbit of 41 shows, while its charge increases. Recurrence of those
beneficial splices with a polynomial height bound remains open.

This sharpens the missing input in (11) without supplying it. All
source qualifications and the absent-inventory complement remain.
