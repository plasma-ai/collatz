---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/full_phase_carries
desc: "A legal half target must avoid both source tracks everywhere; equal-state cuts and integral return centers fail as shortcuts to the open arbitrary-cut supplier."
tags: []
sources: []
created: 2026-10-27T23:50:10Z
updated: 2026-10-28T01:26:11Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/full_phase_carries

***

The ordinary-unit half-target implication remains open. The useful
restriction on a direct carry is now phasewise: a legal periodic target
cannot equal either normalized source track at even one phase. The
alternative source-exclusion route still permits arbitrary cyclic cuts;
restricting them to repeated signed states or to small real gaps is false.

## Argument and its remaining links

1. Retain one globally least primitive nonfixed positive ordinary unit
   source of totals (2t,2a), with 3^t<2^a<4^t and changing H. Use the
   same source's S,U,P,Q,alpha,D,M and N from the
   [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/_index|source and target seams]].
   Both conductor conditions and every physical phase remain required.
2. The periodic minimum B=min(P,Q) has forcing L in [1,2^H]. Any target
   R=B+k must solve 2^alpha*k_next-3k=2^q-L with k periodic.
   [[theory/g0_cycles/L2703_literal_target_full_phase_displacement/_index|L2703 proves k_i is neither zero nor abs(U_i) at every phase]].
   This corrects the local-carry plan but supplies no q. **GAP 1:** select
   a legal q with D|N(q), or prove acceptance of the direct literal
   transport, using the entire admitted source.
3. Such a q yields the shorter positive ordinary literal target with
   all inverse phases. Its nonfixedness follows from a<2t, so global
   primitive-period leastness is contradicted. This consumer is held;
   its source-conditioned input is GAP 1.
4. Independently, use any two complete source arcs to form J_ij and
   z_ij=J_ij/M. Full U makes z_ij integral. Exact forward agreement
   followed by the first mismatch computes d=v_2(z_ij).
   [[theory/g0_cycles/L2699_cyclic_cut_valuation_certificates/_index|L2699 proves the ordinary-source spacing consumer]]:
   z_ij/(D*2^d), and its further ternary reduction, must be nonzero
   integers. **GAP 2:** force a strict absolute quotient below one for
   some arbitrary pair. **GAP 3:** supply this for every admitted source,
   with no fixed alphabet, graph size, cut location or connector bound.
5. Either successful supply excludes the admitted source. There is no
   proved dichotomy that failure of every cut produces a target.
   **GAP 4:** the original cyclic reset compensation, with its unknown
   target term, also remains open.

On this least-source domain the target implication and source exclusion
have the same endpoint. No strictly weaker keystone status is asserted.

## The seam and the fixed-point distance

For c_i=3^(t-1-i)*2^(sum_(j<i)alpha_j), internal backward transfer gives
3c_j=2^alpha_(j-1)c_(j-1) for j>=1, but the cyclic seam is

```text
3c_0-2^alpha_(t-1)c_(t-1)=-D.
```

At a sole U sign switch, rotate that edge to zero. Replacing
L_0 by L_0-3k and L_(t-1) by L_(t-1)+2^alpha_(t-1)k changes the
numerator by Dk. It changes only B_0 among the periodic solution's
phases. L2703 therefore excludes every legal result of this repair,
even if k is integral and the first modified forcing is a power of two.
Moving the old endpoint is necessary but insufficient: all source-relative
phases must move. The retained cyclic corrections with z_0=0 remain
valid because their z is measured from a different folded path, not B.

The explicit seam test on the required near-sources gives the following
unit switch magnitudes:

| Source | abs(U) at the rotated switch | Missing premise |
| --- | ---: | --- |
| denominator 11 | 3/11 | Entire integer U |
| denominator 24917 | 9047/24917 | Entire integer U |
| denominator 1753, all abs(U)>1 | 6235/1753 | Entire integer U |
| forcing 59 | 47/59 | Entire integer U |
| forcing 2741 | 9105/2741 | Entire integer U |
| L1077 | 425755/439291 | Entire integer U and ordinary unit S |
| W1016, W2337 | 1 | Ordinary unit S |

Thus the complete-U premise controls the actual seam displacement, not
just a separately computed product. L1078 supplies local paths and has
no closed source seam to which this operation applies.

The ell half map sends P_0 to Q_0, not back to P_0. Its affine fixed
point R*(ell)=N(ell)/D obeys

```text
D*P_0=N(ell)+2^a*U_0,
abs(P_0-R*(ell))=(2^a/D)*abs(U_0)>1     when U_0 is integral.
```

The last inequality uses nonzero U and 0<D<2^a. It holds at every
rotation. An absolute integer-nearness argument for this fixed point is
therefore unavailable. A relative estimate would require a new bound.
The ell forcing itself has the twisted source seam, so its fixed point
need not even be a legal periodic strip target.

## Failed cut restrictions and the surviving repair

[[theory/g0_cycles/L2704_full_u_local_spacing_supplier/_index|L2704 refutes the real-gap or equal-state-cut disjunction]].
Its denominator-499 source has minimum 4189/499>1 and complete integer U.
Its minimum real gap is 1114/499>2; its only two repeated-state cuts
both have mixed core 1853/499>1. The unrelated pair (4,7) gives 17/499<1.
The denominator-233 companion has only fixed-center returns, both with
core 313/233>1; its unrelated pair (1,4) gives 1/233<1. Both have explicit
shorter cycles at their actual forcings, so neither meets global leastness.

A proposed return-based repair extracts the two physical fixed centers
at a repeated signed state and tries to invoke leastness. Equal signed
endpoints imply only

```text
2^ell*c_A-2^r*c_B=U,
c_A=rho(A)/(2^c-3^l), c_B=rho(B)/(2^c-3^l).
```

[[theory/g0_cycles/L2705_integral_u_return_centers/_index|L2705 refutes automatic center integrality]]
with c_A=31/5, c_B=19/5, ell=2, r=0 and U=21 inside a full-U source
of minimum above one. Its centers remain nonintegral at actual forcing.
Return word (2) supplies a second issue: even integral centers can be the
allowed fixed point. A leastness argument needs both divisibility and
nonfixedness, and many retained sources have no proper signed-state return.

The best tested repair removes the repeated-state requirement and keeps
the entire ordered arcs. Its first tests include the exact counterexamples
above and the large sources below. The missing theorem must use ordinary
unit S and global leastness to supply an arbitrary strict cut or a target;
full U alone has not supplied that theorem.

## Exact finite samples

Every row below is reconstructed from retained forcing, starting phase,
primitive period and exponent total. The selected cut is verified from
both complete arcs. These are finite input sets, not an exhaustive
classification of their discovery domains. Sets may overlap.

| Retained set | Distinct rotation classes | Minimum above one | Verified selected cuts |
| --- | ---: | ---: | --- |
| Conductor sources | 13230 | 2525 | Dyadic and mixed for every source |
| Trajectory sources | 2174 | 3 | Mixed for every source |
| Near-critical sources | 82 | 82 | Mixed for every source |

All have full U and nonordinary unit S. Among the first set, 8155 have a
repeated signed state and 7952 have a successful mixed cut within such a
state class. The corresponding counts among the 2525 size-qualified
sources are 1958 and 1772. There are 247 sources in the first set with
no real phase gap below two. These failures are compatible with the
successful unrestricted selected cuts.

Five balanced F/E completions of the ordered reset construction have
half totals (10481,16612), (9151,14504), (7821,12396), (6491,10288),
and (5161,8180). They have full U and minimum above one. The crossing
adjacent cut fails, while the retained arbitrary cut succeeds in each.
The exact F/E words and cut pairs are inputs to the maintained evidence.

A separate retained set has 2538 one-U-switch sources with nontrivial
actual-forcing gate G=D/f and at most 20000 legal words per strip.
Complete enumeration checks 23781604 legal height words and finds
2407751 target words. Four strips are empty; all four have minimum below
one. This does not make the one-switch supplier true: the larger retained
forcing-2483 and forcing-6511 empty strips have minimum above one and
explicit shorter cycles at their own forcings. The earlier full-U/size
counterexamples therefore still require the same-source ordinary condition
and leastness, rather than another extrapolation from successful samples.

For leastness bookkeeping, a bounded census must count every period-one
cycle as fixed. At forcing 61 the fixed cycles have phases 1 and 61;
at forcing 107 the only fixed cycle has phase 107. The exact maintained
census excludes all other cycles of primitive period at most 28 at those
forcings. Its finite minimum bound follows from the cyclic product: for
a length k cycle with minimum m,

```text
2^A=product_i(3+f/x_i)<=(3+f/m)^k, A>=ceil(k*log_2(3)).
```

The checker chooses an integer bound B with
(3B+f)^k<2^ceil(k*log_2(3))*B^k for every 1<=k<=28, then enumerates
every odd minimum below B. All comparisons are exact integer comparisons.
No broader experimental leastness count is a premise of this argument.

## Controls and continuation

A full-U crossing has 3abs(U)+1<2^H, so H>=3. The larger incoming
normalized track has forcing one, giving two physical phases with ratio
strictly greater than 2^H>=8. This explains the amplitude check on the
retained sources but does not give a small smooth core. The same crossing
bound also permits H>=3 for multiplier five; it is not a separation result.

Size and amplitude alone do not repair the cut supplier. The retained word
of [[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_index|L1057's rational-cycle counterexample]]
has totals (306,485), minimum greater than 3390 and maximum/minimum
greater than 779521. A separate elementary scan of all unweighted phase
pairs finds every dyadic and mixed core at least one. This scan uses
only the retained word and exact arithmetic, not the weighted theorem's
logarithmic bounds. The word lacks the even-even antecedent and does
not refute the full-U arbitrary-cut continuation.

The full-phase deterministic lemma and the cut valuation laws are generic.
The retained 3x-1 and 5x+1 cycles satisfy those laws. None has the required
primitive even-even antecedent; doubling them gives nonprimitive sources
with U=0. This absence cannot be used as evidence of sign or multiplier
separation. The unresolved supplier must consume more of the admitted
ordinary positive unit source.

The next live link is a source-conditioned inequality for arbitrary cuts,
or a full-phase periodic carry using both conductors. The finite tests keep
that continuation credible; they supply neither universal acceptance nor
a reason to terminate it at a failed local shortcut.


The [[theory/g0_cycles/L2709_twisted_u_carry_remainders/_index|Euclidean U-carry normal form]]
refines source-relative displacements without forcing them to be multiples
of local U. Its centered integer coefficient is odd and antiperiodic,
its remainder is periodic, and a local S reset remains explicit.
[[theory/g0_cycles/L2710_local_u_multiple_target_supplier/_index|The zero-remainder restriction loses every target]]
on a size-qualified occupied control. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/u_carries|full remainder repair]]
does not choose a target; it states the exact simultaneous forcing and seam
obligations that a proposed construction must satisfy.
