---
name: research/models_computation/moving_scale_hubs/signed_cancellation
title: "Signed cancellation through actual forward mergers"
desc: "A finite certificate formulation preserves whole futures, with explicit affine cancellations and an open uniform residual construction."
created: 2026-10-27T11:15:00Z
updated: 2026-10-27T14:04:45Z
---

# Signed cancellation through actual forward mergers

***

The target is boundedness. The
[[theory/models_computation/moving_scale_hubs/L5979_fixed_block_cost_consumer/_index|fixed-block consumer]]
shows that an unbounded orbit forces \(U_{m,+}(R-1,R^3)\ge c_m/R\)
for every fixed block length \(m\). This permits cancellation before
taking a positive part. It does not permit a growing block length to inherit
the fixed constant.

## Whole argument and the remaining link

1. Expand a fixed spatial block into its finite signed vector of ordinary
   source coefficients \(d_{x,m}\).
2. Follow each source to its actual first exit from \([1,K)\), or to an
   internal cycle. Pool all coefficients with the same exit. The positive
   mass \(C_m(x,K)\) bounds the block's complete positive charge for
   every \(H\ge K\). Increasing \(K\) cannot increase this bound.
3. **[GAP]** Construct zero-cancellation certificates at every state, for one
   fixed \(m\). A uniform bound \(K_x\le C(x+1)^\alpha\),
   \(1\le\alpha<3\), is a concrete stronger sufficient target.
4. The [[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_index|complete consumer]]
   then gives \(U_{m,+}(R-1,R^3)=O(\log R\,R^{-3/\alpha})=o(1/R)\),
   contradicting step 1's unbounded-orbit consequence. It pays the entire
   auxiliary future and the upper strip.

Even the nonquantitative certificate condition is equivalent to boundedness.
No strict-weakness or keystone claim is made. For \(m=1\), the quantitative
condition would imply the open
[[theory/models_computation/moving_scale_hubs/L5978_critical_spatial_cost_bound/_index|one-step upper bound]].
For larger fixed \(m\), it supplies a different sufficient block bound,
without asserting that the one-step cost is small.

The [[research/models_computation/moving_scale_hubs/weighted_residual|dyadic occupation repair]]
gives the sharper one-step estimate \(U_+\le40/L\) when zero residuals
hold below \(L\), removing the logarithmic factor in that case. More
generally its complete weighted sum permits nonzero residuals. The required
arithmetic upper estimate is still open.

## What the arithmetic construction already does

At \(m=1\), positive sources carry coefficient \(2/3\), negative
sources \(-1/3\). For example, at \(x=27\), the positive source
27 and negative sources 31 and 41 have one common future:
\(27\to41\to62\to31\). Their total coefficient is zero. The
complete local test at \(K=256\) certifies zero positive mass while
this future is still unresolved above \(K\); it does not need the later
descent of 27. Thus local pooling can use more than a complete-boundedness
check of its positive sources.

Two infinite affine families in L5286 cancel disjoint triples of this kind.
For the plus map they pair even \(2u\), with
\(x/4<u\le3x/8\), \(u\equiv2\pmod3\), to the two low negative
sources \(u,(2u-1)/3\); and pair suitable
\(n\equiv3\pmod8\) near the top of the positive interval to
\((3n+1)/2,(9n+5)/8\). The paths stay below \((9x+5)/4\).
They remove \(x/18+O(1)\) positive sources, with no repeated use of a
negative source. Explicit counterpart families work for the minus map.

These two families alone do not give a residual induction. At \(x=288\),
128 positive sources remain after their 16 cancellations, including even
source 146. The
[[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_profiles|whole halving profile]]
instead pools all halving chains simultaneously, paying that source with
negatives 73 and 292 and reducing total positive mass from 96 to 42. Its
exact first odd image has mass 36 but creates positive coefficient 2 at 431.
A nonnegative smaller-scale canonical-profile closure is false there.
Further signed or growing-scale transport and a complete weighted estimate
remain open. Neither isolated triples nor the first-step leading constant
can be renewed without such a construction.

## Failed shortcuts and finite first tests

The [[theory/models_computation/moving_scale_hubs/L5287_fixed_horizon_signed_obstruction/_index|fixed-horizon obstruction]]
rules out replacing adaptive mergers by a fixed number of ordinary forward
steps for the one-step vector. For every horizon \(\ell\), arbitrarily
large \(x\equiv0\pmod{2^\ell}\) leave the source \(x-1\) with
unpaired coefficient \(2/3\). This is a finite-prefix obstruction, not
an unbounded integer orbit or an obstruction to all longer-block methods.

The [[research/models_computation/moving_scale_hubs/evidence/_index|complete local tests]]
use \(x=31,127,511\), \(m=1,4,8\) and both signs. All 18 eventually
produce a zero certificate as the local cutoff increases. These cutoffs
depend on the actual arithmetic graph; they give no uniform growth law.
At \(x=511,m=8\), the plus bound drops from \(646/729\) at
\(K=13122\) to zero at \(K=26244\). A separate exhaustive local
test detects cancellation while positive source paths remain unresolved,
including the target-27 example above.

The literal proposals \(K=64x\) and \(K=256x\) fail. For the plus
map at \(x=8191,m=1\), their positive bounds are \(20/3\) and
1, respectively. Failure of these constants does not refute every linear
ceiling or a larger fixed block length. The proposed quadratic cutoff passes
78 tested triples: both signs, \(m=1,4,8\), and
\(x\in\{127,128,255,511,703,1023,1819,2047,3071,4095,6143,6171,8191\}\).
Those successes are explained already by the verified positive-source
maxima below \(x^2\). They do not test a new uniform cancellation law.

The [[research/models_computation/moving_scale_hubs/predecessor_density|same-forest density comparison]]
supplies a separate exact statistic and its limitations. It supplies no
missing signed residual estimate. Both constructions retain actual ordinary
sources, complete later flags and merger dependence. Bounded minus cycles
are allowed; the ternary spatial normalization fails for the quinary map.

The next mathematical task is a controlled representation of the transported
whole signed profiles, or a bound on their complete Green-weighted cost.
The exact delayed merger identity says which signed overlap would pay that
cost; uniform fourfold contraction is false in the retained finite examples.
No closure of the transported family, summable all-scale charge, or late-time
estimate has been proved.
