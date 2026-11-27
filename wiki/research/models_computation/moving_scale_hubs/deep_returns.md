---
name: research/models_computation/moving_scale_hubs/deep_returns
title: "Single-height pressure and complete deep returns"
desc: "A stronger boxed floor and single-height code isolate the boundedness gap as a signed first-dip occupation estimate."
created: "2026-10-27T01:20:00Z"
updated: 2026-10-27T04:00:45Z
---

# Single-height pressure and complete deep returns

***

The target remains boundedness of every ordinary positive integer Collatz
orbit. The useful change in the proof architecture is that short paths above
a growing lower cutoff admit a deterministic bound. The remaining complete
return can be supplied by a first moment of actual first-dip sources. That
first moment's upper estimate is open. All proved reductions here have
author-recorded standing, with no independent verification or strictly weaker
keystone classification.

## Objects and whole-target sketch

Use \(T(n)=n/2\) for even \(n\), \((3n+1)/2\) for odd \(n\),
dyadic \(A\), \(H=2A\), and \(K=32\log_2 A+7\). Selected starts
are \(n\in[A,2A)\), \(n=1\pmod4\), \(3n+1<4A\). Their first
lower exits from \([A/2,2A)\), with internal cycles resolved, give the
distinct support \(S_A^-\subset[A/4,A/2)\). Different supported values
have different odd parts. These are actual integers, not separate inverse
words or repeated visits.

The complete indicator \(f_H(v)\) is 1 exactly when the orbit reaches
\([H,\infty)\). The finite graph below \(H\) resolves it by an exit
integer or an internal cycle, with no prescribed time horizon. Retain the
[[theory/models_computation/moving_scale_hubs/L5429_finite_arm_fork_criterion/_index|finite-arm fork statistic]]
\(W(A)=\sum_{v<H,\ v\text{ odd}}\omega(v)f_H(v)B_K(v)\), where
\(\omega(v)=2^{-\lfloor\log_2v\rfloor}\). Here \(B_K\) counts
ordered distinct source prefixes first meeting at \(v\) through different
odd children, both nonempty arms of length at most \(K\).

1. **Proved reduction.** A hypothetical unbounded integer orbit is injective
   and eventually leaves every finite set. Choose one fixed fertile odd point
   \(w\) after an odd image and removal of powers of two. It reaches every
   height. All lower pressure is for this fixed integer.
2. **Proved lower input.** The
   [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|modulus-243 boxed certificate]]
   constructs at least \(2^{-46}(X/b)^{21/32}\) distinct fertile odd
   predecessors of any fertile odd \(b\), for \(X\ge64b\). Their
   whole paths stay below \(X\), with at most
   \(1+\lceil32\log_2X\rceil\) odd edges.
3. **Proved support interface.** The
   [[theory/models_computation/moving_scale_hubs/L5433_single_height_selected_code/_index|sibling code at one prescribed height]]
   has ceiling factor \(2^{52}\) and multiplicity at most 18660. Its two
   outputs have opposite ternary phases after doubling to the height, so one
   supplies a selected endpoint at that height. There is no two-height choice
   and no logarithmic compression loss.
4. **Proved fork alternative.** Two disjoint immediate inverse cones of
   \(w\) then give
   [[theory/models_computation/moving_scale_hubs/L5434_single_height_fork_floor/_index|single-height pressure]]
   \(W(A)\ge c_w A^{21/16}\) at every sufficiently large scale on an
   unbounded root. Thus \(\liminf W(A)/A^{21/16}=0\) would suffice.
   This upper assertion is **[GAP 1]**, not supplied by the lower bound.
5. **Proved upper reduction.** For \(4K\le R\le A/4\),
   [[theory/models_computation/moving_scale_hubs/L5436_finite_arm_integer_spacing/_index|integer spacing]]
   bounds the contribution whose arms stay above \(R\). Let \(p_u\)
   count sources whose first *ordinary* dip below \(R\) is at \(u\)
   before their odd clock exceeds \(K\), and set
   \(L=\sum p_u f_H(u)\), \(P=\sum up_u\). With \(N\le A/4\)
   exiting sources, the
   [[theory/models_computation/moving_scale_hubs/L5438_deep_return_first_moment/_index|complete first-moment reduction]]
   proves

   \[
   W\le\frac{6N}{R}(2K+1)(1+2AK/R)+L(L-1)+\frac{4NL}{R}.
   \]

6. **Proved direct consumer.** The same support code yields
   \(L\ge(2^{-46}/18660)(X/w)^{21/32}\) whenever \(w<R\) reaches
   \(H\) and \(X=(A/2-1)/2^{52}\ge64w\). This first-moment lower
   bound can prove boundedness directly; it need not pass through \(W\).
7. **Open joint input, [GAP 2].** Take
   \(R(A)=2^{\lceil5\log_2A/8\rceil}\), and
   \(\Gamma=HL/P\), defined as zero if \(P=0\). Since
   \(P\le RA/4\), \(L\le\Gamma R/8\). A cofinal
   \(\Gamma=o(A^{1/32})\) contradicts step 6. An eventual
   \(\Gamma=O(A^{1/64})\) gives \(L=O(A^{41/64})\),
   \(W=O(A^{41/32})\), and \(M(m)=O(m^{42})\). None of these
   upper assertions is established.
8. **Exact attempted supplier, [GAP 2a].** From the actual \(p_u\), follow
   every root to its first upper exit or first visit to its cycle minimum.
   Weighted occupation \(\mu\), initial potential \(P\), and terminal
   potential \(V\) satisfy \(HL\le V=P+\Delta/2\), with

   \[
   \Delta=\sum_{j\ge0}
     [2j(\mu(2j+1)-\mu(2j))+2\mu(2j+1)].
   \]

   The [[theory/models_computation/moving_scale_hubs/L5439_complete_return_defect_bound/_index|open positive-defect bound]]
   \(\max(\Delta,0)\le CPA^{1/64}\) would supply step 7. The exact
   identity provides no such cancellation estimate. The next mathematical
   task is to exploit first-dip origins in this signed occupation, allowing
   positive finite-excursion defects.

## Cycle-terminal qualification

The exact terminal potential is \(V=E+C_{\rm cyc}=P+\Delta/2\), where
\(E\) is the upper-exit potential and \(C_{\rm cyc}\) the weighted cycle
minimum. Only \(HL\le E\le(3/2)HL\), with the upper inequality strict
when \(L>0\), is available without a cycle-minimum bound. Thus
positive-defect control implies escape-ratio control, while the
reverse implication also needs control of \(C_{\rm cyc}/P\). Replacing it
by nonescaping mass would assume all contributing cycle minima equal 1.
The [[research/models_computation/moving_scale_hubs/complete_climbers|complete-climber account]]
retains this correction, reset-entrance counterexamples, and the direct
ordinary-source alternative. L5438's proof itself keeps cycle terminals.

## What the first tests rule out

The [[theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification/_index|packet refutation]]
rejects two shortcuts. Collapsing a first-low odd packet to one source loses
the incoming ports of a boundary fork: at \(A=16384,R=2048\), the unit
post-dip fork mass is zero while the original bad-path mass is \(1/16\).
At \(A=32768,R=2144\), even proper post-dip forks have weighted mass
\(9/128\), exceeding largest packet size 12 times unit mass \(1/256\).
The exact-age recursion preserves ports and remaining clocks, but does not
turn its weighted source population with outer height \(2A\) into
the canonical \(W(R)\) population. The naive quadratic-packet closing
calculation increases every proposed exponent below 2.

The first-moment repair avoids that quadratic recursion. It still cannot use
a zero signed defect or constant-one escape bound. At \(A=128,R=32\),
\(P=154,L=2,\Gamma=256/77\), and \(\Delta=1100>0\).
At \(A=2048,R=128\), \(\Gamma=35840/2383\). At
\(A=8192,R=512\), the net drift divided by \(P\) is
\(-11239/12912\), whereas the sum of positive increments divided by
\(P\) is \(2006539/154944\). Thus a triangle estimate loses real
cancellation. These examples refute sign and constant-one proposals, not
a sufficiently large eventual constant or a small power loss.

The complete canonical-cutoff counts are finite controls:

| \(A\) | \(R(A)\) | \(3x+1\) return count | \(3x-1\) return count | \(5x+1\) return count |
| --- | --- | --- | --- | --- |
| 128 | 32 | 2 | 0 | 2 |
| 512 | 64 | 4 | 0 | 4 |
| 2048 | 128 | 35 | 0 | 22 |
| 8192 | 512 | 1 | 23 | 98 |
| 32768 | 1024 | 17 | 32 | 244 |
| 131072 | 2048 | 32 | 13 | 754 |
| 262144 | 4096 | 81 | 0 | 1552 |

The \(3x-1\) cycles are compatible with the target and resolved as killed
future labels. The \(5x+1\) selected source rule is empty, so that column
uses all annular odd starts. A finite growth contrast is not a divergent
orbit or an asymptotic exponent refutation. Its literal signed drift is
\(\sum_j[2j(3\mu(2j+1)-\mu(2j))+4\mu(2j+1)]\), while the
ternary-minus form omits the ternary-plus positive odd-occupation term.
The multiplier 3, the fertile boxed certificate and the selected inverse
code are the specific ternary-plus inputs.

## Saturation, persistence and floor refinement

The [[theory/models_computation/moving_scale_hubs/L5435_saturated_escape_equivalence/_index|summably saturated statistic]]
preserves fixed-root pressure and has decay equivalent to boundedness.
It repairs the claim that every normalization necessarily destroys the
consumer or imposes polynomial record growth. Its finite dyadic escape-mass
majorant \(F(H)\) also decreases to zero exactly when every orbit is bounded.
No decay theorem for either expression is proved. A positive periodic-power
incoming contraction is false even on the explicit exiting chain
\(2591\to3887\to5831\), at \(H=4096\), with the first two roots
equal modulo 81. Fixed-length blocking leaves a same-residue inverse-one
counterfamily. This does not refute a signed estimate for actual first dips.

Finite persistence of a root through several masks says that its excursion
reaches the last boundary. It supplies no independent decay input. For example
47 carries fork mass through \(A=2^7,\ldots,2^{11}\), has complete maximum
4616, and disappears at the next scale. A bounded-time parity-word model
cannot substitute for a root-aware integer estimate. Nor is the heuristic
\(B_K(v)\approx(A/v)^2\) a proved uniform lower density. Thresholds or
impossibility claims inferred from that model are not barriers to the open
complete-mask estimates.

The adjacent-height lower bound alone implies a positive lower Cesaro average
on an unbounded root, but does not exclude zero individual liminf. The
single-height construction supplies the missing quantifier. The normalized
*proved lower contributions* of eligible roots are bounded by
\(Cv^{-1-41/32}\); under boundedness, each fixed root eventually leaves
their support. Summable domination therefore makes their Cesaro average
vanish. This is neutrality of those lower contributions, not an upper bound
for the full statistic and not a converse to an uncapped Cesaro criterion.

A deeper residue table does improve the short boxed exponent to \(21/32\).
The retained exact supersolutions show that the same finite kernel fails at
\(43/64\) modulo 243. More decisively, summing its class rows shows that
the same one-step minimum-of-lifts kernel cannot reach \(3/4\) at any
modulus, even with all inverse exponents. This ceiling does not exclude
different recursion budgets or other boxed floor constructions.

The family \(2^k-1\) only supplies its first \(k\) odd steps, with
prefix peak \(3^k-1\). It does not supply a global record bound: at 31,
the prefix peak is 242 and the complete maximum is 4616. The published
Krasikov–Lagarias fixed-root exponent 0.84 retains its root-dependent threshold
and claims-checked, proof-not-verified interface. No uniform box or short
clock is imported from it, and no unrefereed linear floor is used.

## Retained alternatives and the remaining gap

The [[theory/models_computation/moving_scale_hubs/L5430_joint_masked_fork_bound/_index|exponent 163/128 fork estimate]],
the [[theory/models_computation/moving_scale_hubs/L5420_masked_cut_bound/_index|full all-arm distance estimate]],
and the [[theory/models_computation/moving_scale_hubs/L5427_branch_only_distance/_index|all-arm branching estimate]]
remain open at their original scopes. No upper comparison from the first-moment
repair to the complete eventual hitting count is asserted. The original
first-dip cutoff problem is preserved in the
[[research/models_computation/moving_scale_hubs/definitions|eventual-hit partition]].

The [[research/models_computation/moving_scale_hubs/branching_repair|cell product plus positive covariance repair]]
is another open supplier; negative covariance is false. The signed first-moment
attempt avoids that unproved sign and the failed constant-one packet bound,
but still owes a uniform arithmetic estimate for complete future occupation.
There is no independent word law, fair-parity premise, or finite-horizon tail
estimate that pays this obligation here. The precise next test is a proposed
bound using the actual first-dip origins and preserving the positive
excursion witnesses above; a larger census alone cannot establish it.

The [[research/models_computation/moving_scale_hubs/evidence/_index|retained executable evidence]]
rebuilds all required class rows, finite boxes and named counterexamples.
Its finite panels leave no unresolved exit/cycle labels. They do not establish
the positive-defect estimate or boundedness.
