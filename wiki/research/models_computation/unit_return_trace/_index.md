---
name: research/models_computation/unit_return_trace
title: "Integer-height literal unit-return traces"
desc: "Literal height and phase constructions, exact mechanical-word exclusions, and open signed arithmetic boundary estimates."
created: 2026-10-27T16:48:27Z
updated: 2026-12-09T06:46:49Z
---

# Integer-height literal unit-return traces

[[research/models_computation/_index|..]]

[[research/models_computation/unit_return_trace/arithmetic_boundary/_index|arithmetic_boundary/]]: A literal height refinement, exact correction barriers and an open subcritical inverse-word moment.

[[research/models_computation/unit_return_trace/evidence/_index|evidence/]]: Complete finite construction clauses, rational certificates and explicit limits.

[[research/models_computation/unit_return_trace/height_carry/_index|height_carry/]]: Restricted cycle exclusions, exact wide rational witnesses, and the unresolved signed boundary separator.

[[research/models_computation/unit_return_trace/height_depth/_index|height_depth/]]: A contracting source-height tail, an open finite-source limit, and exact word and first-visit boundary tests.

[[research/models_computation/unit_return_trace/word_boundaries/_index|word_boundaries/]]: Phase separation, commuting radix chains, and exact rotation divisors, with the remaining cycle-exclusion gaps.

***

The literal firing constructions retain their stated author-recorded scope;
they do not exclude every nonterminal positive integer Collatz cycle. The
remaining input is a uniform arithmetic control of the ordinary-height
boundary. An independently derived formal trace is insufficient, because
height truncation changes that trace on every genuine return control.

[[research/models_computation/unit_return_trace/word_boundaries/_index|The word-boundary argument supplies exact mechanical-word exclusions and a tested sparse signed-divisor repair]].
It also constructs commuting radix chains, exposes the rank-one unit-map
obstruction and retains its phase-quotient repair with the missing ordinary
height compatibility. The open density route remains a separate sufficient
approach with its own scope.

## Target and end-to-end argument

Use cyclic indices and \((Lv)_i=Q_iv_i-mv_{i-1}\). Put \(b=Q-\mathbf1\), \(D=\prod Q_i-m^r\), and \(x=L^{-1}\mathbf1\). The target is the absence of a nonterminal positive integer cycle for the odd Collatz map.

1. A hypothetical primitive cycle gives \(m=3\), full dyadic thresholds \(Q_i=2^{a_i}\), \(a_i\ge1\), \(D>0\), and a positive integral vector \(x\) with \(Lx=\mathbf1\). Conversely those equations give an odd integer cycle. The all-one vector corresponds to the terminal profile \(Q=(4,\ldots,4)\), whose repetitions must not be mistaken for nonterminal cycles.
2. The source \(Q=b+\mathbf1\) legally returns to \(b\) with actual odometer \(x\). Rational fixed points return only after the least denominator-clearing number of inputs. This literal integrality condition is proved by least action in [[theory/models_computation/unit_return_trace/L8120_native_height_complex/_index|L8120]].
3. Build the native weighted path complex. Its literal unit map commutes with boundary, and monic integral elimination derives its formal trace \(Dt^x\). The legal-prefix cubical maps, stabilization augmentation and whole-height quotient are constructed in [[theory/models_computation/unit_return_trace/L8121_relative_prefix_maps/_index|L8121]]. No phase is reset. Every finite ordinary-height trace is zero, with the exact nonzero face-exit terms in [[theory/models_computation/unit_return_trace/L8120_native_height_complex/_index|L8120]].
4. Retain the raw binary dynamics before stabilization. Its anchored orbit has actual odometers \(\lfloor x/2^n\rfloor\), and its first boundary hit occurs at the bit length of the ordinary maximum coordinate. The independent recurrent-core classification in [[theory/models_computation/unit_return_trace/L8122_raw_binary_core/_index|L8122]] proves that unweighted raw traces lose this transient height. An anchored insertion retains it, but reproduces the integrality condition itself.
5. **[GAP 1]** Construct a dyadic coefficient-three boundary evaluation with a sign or vanishing rule that forbids the anchored nonterminal return, while retaining both production-five cycles, both minus-sign cycles, and the nondyadic threshold-10 return. No such uniform rule is established. The explicit candidate [[theory/models_computation/unit_return_trace/L8126_uniform_height_correction/_index|L8126]] is an integer Dirichlet correction on each bounded odd-state graph; its uniform existence is target-equivalent.
6. Conditional on GAP 1, apply the boundary rule to the hypothetical cycle at its own maximum height, obtaining a contradiction. This would prove [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]. The implication is complete; its premise is open.

The passage to L526 is explicit: a cycle of the map that sends even \(n\) to \(n/2\) and odd \(n\) to \((3n+1)/2\) contains an odd entry. Keeping just odd entries gives the odd-successor cycle. The only one containing 1 is the fixed odd state 1, which expands to \(1\to2\to1\); every other one lies in \(V_H\) at its finite maximum odd height. This is the consumer proved in the discussion of the uniform correction.

## Calibration and ordinary integrality

| Fixture | Full thresholds \(Q\) | Production | \(L^{-1}\mathbf1\) | Least return input | Literal unit fixed states |
| --- | --- | ---: | --- | ---: | ---: |
| Terminal | \((4)\) | 3 | \((1)\) | 1 | 1 |
| Rational \(19/5\) | \((8,2,2)\) | 3 | \((19,31,49)/5\) | 5 | 0 |
| Rational \(5/7\) | \((8,2)\) | 3 | \((5,11)/7\) | 7 | 0 |
| Positive cycle through 13 | \((32,2,2)\) | 5 | \((13,33,83)\) | 1 | 3 |
| Positive cycle through 17 | \((8,2,8)\) | 5 | \((17,43,27)\) | 1 | 3 |
| Threshold-10 return | \((10,2,2,2,2,4,4,2,4)\) | 3 | \((31,47,71,107,161,121,91,137,103)\) | 1 | 797 |

For the two \(3n-1\) controls the forward determinant is negative. They are retained by the reverse network, which consumes three chips at site \(i+1\) and emits \(Q_i\) at site \(i\). The profiles \((4,2)\) and \((16,2,2,2,4,2,2)\) have reverse unit odometers \((5,7)\) and \((17,25,37,55,41,61,91)\), and reverse fixed-state counts 1 and 139. Their raw maps are also included directly in the recurrent-core test.

The finite-height lattice is \([0,H]^r\cap\mathbb Z^r\), with whole odometer counts as coordinates. It is distinct from a residue family, a rational solution, a density, or the longest-path height of a firing DAG. At a rational fixture the original unit input is never silently replaced by five or seven inputs.

## What fails, and the repair it requires

| Attempted link | Exact obstruction | Consequence and scope |
| --- | --- | --- |
| Identify formal trace with ordinary height trace | At each actual unit return the former is \(Dt^x\), the latter zero; every exiting face is explicit | A new boundary evaluation is needed; setting \(t=1\) cannot commute with truncation |
| Add contractible prefix geometry through an augmentation | The mapping cylinder retracts to the native complex; added chains cancel | This gluing supplies no additional separator |
| Extract parity without phase correction | On terminal edge \(3\to2\), projected boundary has augmentation \(-1\) | Phase-aware halving repairs the chain map, but requires its actual source term |
| Stabilized integral Cartier power traces | [[theory/models_computation/unit_return_trace/L8123_integral_cartier_adjoint/_index|The constructed adjoint]] has trace \(1+\gcd(2^j-1,D)\) | This particular operator family does not supply a height separator; no universal impossibility is claimed |
| Use unweighted raw power traces | [[theory/models_computation/unit_return_trace/L8122_raw_binary_core/_index|The entire recurrent core]] has \(|D|+1\) states, with the same power-trace formula | An anchored insertion retains transient height, but its value restates integrality |
| Forbid all local last-height states | \(Q=(8,2,2),s=(4,3,0)\) legally reaches \(b=(7,1,1)\), and raw halving sends it to \(b\) | The source is not on the trajectory beginning at \(Q\); anchoring is essential |
| Keep only the two execution endpoints under unit inclusion | Terminal endpoint 1 becomes interior in \([0,2]\) | Return checkpoints repair the pair; relative homology remains control-compatible |
| Immediate halving using only even thresholds | [[theory/models_computation/unit_return_trace/L8124_even_threshold_halving/_index|The exact 26-site witness]] has threshold 74 and \(\operatorname{stab}(2\mathbf1)_0=49\ne37\) | The even-threshold lemma is false; its dyadic restriction remains unproved here |
| A globally monotone fixed binary-window potential | [[theory/models_computation/unit_return_trace/L8125_binary_potential_obstructions/_index|Exact ranks for widths 1 through 10]] force every such potential to vanish | This rules out only the specified finite-width classes |
| Add four ordinary bit-height moments to width four | The exact positive dependence and rank 12 in [[theory/models_computation/unit_return_trace/L8125_binary_potential_obstructions/_index|L8125]] again force the potential to vanish | Nonlinear or height-dependent corrections are outside this obstruction |

No finite computation or symbolic trace in this account is promoted to a whole-cycle result. A stronger assertion omitting nonterminality would already fail on the repeated terminal profile \(Q=(4,4)\), which has seven unit fixed states. Similarly, finite prefix-count data do not prove an eventual quasipolynomial law or a minimal denominator period. Those extrapolations are not premises.

## A tested continuation at the broken link

Let \(V_H=\{3,5,\ldots,H\}\). With zero boundary data at 1 and above \(H\), seek an integer function satisfying

\[
 w_H(n)-w_H(\operatorname{oddpart}(3n+1))=1\qquad(n\in V_H).
\]

A nonterminal cycle contained in \(V_H\) makes this impossible by telescoping. Conversely an acyclic finite graph gives the solution as the integer time to its first boundary hit. Therefore a uniform construction for every \(H\), using arithmetic rather than an assumed absence of cycles, would settle the target. This is an equivalent reformulation, not an independently confirmed weaker keystone.

The first test at heights 255, 1023, 4095 and 16383 succeeds for production three and keeps upper exits separate from edges to 1. The maximum corrections are 17, 33, 61 and 68. All required cycle controls make the corresponding equation inconsistent. The value \(w_H(25)=7\), \(w_H(19)=6\) also shows why the correction is outside the failed width-four class, whose feature vectors coincide there.

The test uses finite graph elimination. The missing input is a uniform identity or construction for arbitrary height; larger scans do not supply it. A continuation should attempt to construct that identity, keeping its upper boundary, then test it first against these same cycles and the equal-feature pair \(25,19\).

## Evidence and standing

The [[research/models_computation/unit_return_trace/evidence/_index|exact executable evidence]] defines all finite ranges, certificates and ordinary-clone dependencies. The native and raw traces are derived independently of the fixed-state enumerations used for calibration. All new results are author-recorded at tier 0; the uniform correction is open. The work supplies constructions, refutations of named repairs, and an explicit remaining arithmetic gap, not a proof of the Collatz conjecture.

[[research/models_computation/unit_return_trace/arithmetic_boundary/_index|The arithmetic boundary argument retains the density construction and exact failed repairs]].

[[research/models_computation/unit_return_trace/height_depth/_index|The height-and-depth continuation supplies a contracting source remainder and records the still-open finite-source return bound]].
