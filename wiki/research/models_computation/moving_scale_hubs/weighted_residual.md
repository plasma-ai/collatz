---
name: research/models_computation/moving_scale_hubs/weighted_residual
title: "Complete weighted residuals and exact signed profiles"
desc: "A log-free occupation bound leaves an explicit arithmetic supplier, with corrected fibre quantifiers and tested repairs of the signed residual."
created: 2026-10-27T14:00:00Z
updated: 2026-10-27T16:57:36Z
---

# Complete weighted residuals and exact signed profiles

***

The target is boundedness of every positive integer Collatz orbit. The
complete spatial consumer is proved at author level; its arithmetic upper
estimate remains open. The argument counts actual integer sources and their
whole future flags. An auxiliary occupation law is a count normalization,
not a random-word law for those sources.

## Whole-target argument

1. An unbounded ordinary orbit gives a nonempty invariant unbounded mask.
   [[theory/models_computation/moving_scale_hubs/L5977_density_root_cost_consumer/_index|The fixed-charge consumer]]
   forces some fixed positive residue charge and complete cost
   \(U_+(R-1,H)\ge\eta(1/(R-1)-1/H)\) for large \(H\ge2R\).
   This uses no predecessor-floor premise.
2. For \(a=\lfloor x/2\rfloor\), \(b=\lfloor(3x+1)/2\rfloor\),
   the one-step signed vector is \((-1,2,-1)/3\) on the intervals
   \([1,a],(a,x],(x,b]\). Follow every source to a first exit or
   internal cycle at height \(H\); an already high source exits immediately.
   This finite classification gives \((r_H(x))_+\le C(x,H)/[x(x+1)]\).
3. [[theory/models_computation/moving_scale_hubs/L5297_complete_weighted_residual/_index|Dyadic occupation]]
   is at most \(30\min(1,Y/R)\) in \([Y,2Y)\), including all
   auxiliary time. With \(B_Y=\max_{Y\le x<\min(2Y,H)}C(x,H)/[x(x+1)]\),
   \(W(R,H)=R\sum_Y\min(1,Y/R)B_Y\) satisfies
   \(RU_+(R-1,H)\le30W(R,H)\).
4. **Open supplier:** prove cofinal \(W(R,H(R))\to0\),
   \(H(R)\ge2R\), or the analogous bound using actual positive
   rewards. This would contradict step 1. The raw coefficient envelope
   gives only \(W=O(\log R)\).

Zero certificates below \(L\) give \(U_+\le40/L\), with no logarithmic
loss. Finite ceilings at every state together with \(K_x=o(x^3)\)
therefore suffice at \(H=R^3\), but no such envelope is proved.
If the height function is free, existence of a suitable \(H(R)\) is
equivalent to boundedness: choose \(L=R^2\) and a height above all the
finitely many zero ceilings below \(L\), giving \(W\le4/(3R)\).
This supplies no rate on the chosen heights and no converse at \(H=R^3\).
For \(0<s<1\), \(V_s(H)=\sum_Y Y^s B_Y(H)\) has a finite limit;
its limit being zero is equivalent to boundedness. It supplies a rate-free
consumer by choosing \(R\) sufficiently slowly. This is not a strictly
weaker keystone and does not imply a polynomial rate through its displayed
comparison.

There is also a direct
[[theory/models_computation/moving_scale_hubs/L5297_complete_weighted_residual/_localization|fixed-state localization proof]]:
any hypothetical unbounded \(n\) forces a charge at some
\(y<n(n+1)\), hence \(W(R,H)\ge1/[6n(n+1)]\) for sufficiently
large \(H\ge2R\), \(R>n(n+1)\). The boundary value at 1 is essential.
The all-ones invariant mask violates it and cannot prove a general
impossibility theorem for suppliers that absorb known bounded components.

The same kernel works for both ternary signs and allows bounded minus cycles.
The corresponding quinary quadratic weights sum to \(151/101>1\) at
\(x=100\), so the occupation proof does not transfer unchanged. The still
missing literal arithmetic upper estimate must supply the remaining separation.

## A concrete residual, and what its first tests decide

The [[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_profiles|exact signed profiles]]
retain three operations, all author-proved:

- Raising the ceiling pays exactly the positive old mass absorbed into
  cycles plus \(\sum_z\min(P_z,N_z)\) at new exit fibres. This identity
  supplies no lower bound on that delayed credit.
- Collapsing every halving chain gives
  \(w_x(u)=3\mathbf1_{u\le x}-\#\{j\ge0:2^ju\le b\}\) on odd
  \(u\), with total positive mass \(7x/48+O(1)\). The entire residual,
  including low negative weights, is explicit.
- One exact odd image pushes the whole signed profile to
  \(A_{x,c}(v)=\sum_d w_x((2^dv-c)/3)\). Its positive mass is
  \(x/8+O((\log x)^2)\), with paths bounded by \((3b+1)/2\).
  This is a fixed-prefix estimate; its error and residue law have no proved
  uniform renewal over complete time.

The direct first tests reject several possible closures. At \(x=31\),
\(C=2/3\) throughout ceilings 256 through 4096 in powers of two; a
strict contraction at every fourfold increase is false. Even
\(V_{1/2}(512)>V_{1/2}(128)\), certified by rational bounds for
\(\sqrt2\), so its proposed uniform three-quarter contraction fails.
At \(x=86\), a genuine merger instead pays \(1/3\) between 512 and
1024 while relevant positive-source peaks remain 4616.

At \(x=288\), halving reduces mass 96 to 42 and pays source 146 with
negatives 73 and 292. Eight odd transforms then give masses
\(36,89/3,27,26,25,24,70/3,64/3\). But the first image has coefficient
2 at 431, while every smaller untransported profile is nonpositive there.
A nonnegative combination of smaller profiles plus nonpositive error is
therefore impossible. Fixed-step strict contraction also fails at \(x=27\),
whose second and third odd images both have positive mass \(8/3\).

An inverse-run repair pays the top source for every
\(n\equiv273\pmod{1458}\), including \(2^{20+486t}-1\). It
does not pay all positive sources at that scale. The specified design of
one upper negative partner and one additional odd-run/even-run partner
covers upper relative density at most \(1/162\) among odd multiples of
3. A six-block finite search below \(64x\), at \(x=2^k-c\) for
\(2\le k\le80\), finds single-source bundles in 40, 42 and 36 of
79 cases for plus, minus and quinary respectively. All other cases are
explicitly unresolved at that depth; simultaneous bundles would still need
disjoint negative-source allocation.

These failures leave a specific repair open: a closed signed representation
of the transported profiles with growing support or further actual transport,
and a complete weighted estimate of its delayed overlap. It must retain low
negative weights, new upper positive bands, residue restrictions and all
intermediate heights. It cannot iterate the first-step leading constant as
an independent contraction. The profile formulas make this next input
precise; no such closing representation has been proved.

The
[[research/models_computation/moving_scale_hubs/packet_transport|complete signed transport construction]]
makes that repair more concrete. Exact reserve increments retain the
negative exit mass; a common-exit cone avoids raw dictionary costs but has
an unpaid opposite-orientation core. A variable first-turn identity then
couples eligible sources to smaller integers, with an explicit joining
height. Applied to every signed source, it produces a terminating rewrite
and the exact residual \(d_{x,H}=\sum_r v_x(r)e_H(r)\). Its first unpaid
plus packet is \(\delta_{39}-2\delta_{43}\). The joining-height estimate
does not bound these roots' complete future. A uniform family-level rule
or joint weighted estimate for the terminal packets remains open.

## Distinct maximum and fibre implications

[[theory/models_computation/moving_scale_hubs/L5298_finite_prefix_certificate/_index|The finite-prefix consumer]]
uses zero ceilings for every \(2\le x<n(n+1)\) to bound \(M(n)\)
by their maximum. The elementary ceiling bound includes the full support
\(b(x)\); a single ceiling can be far below the largest positive-source
peak. For example \(K_{27}=81\) while \(M(27)=4616\). Thus this
comparison neither rules out genuine signed cancellation nor supplies a
polynomial ceiling from all-state finite existence.

The independent
[[theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_index|first-entry fibre consumer]]
uses the boxed floor at \(\theta=21/32\): a fixed fertile root on an
unbounded orbit forces \(\Phi(A)\ge c_wA^\theta\). Cofinal
\(\Phi=o(A^\theta)\) contradicts this. A fixed power upper bound
gives a power-sized unclimbed source prefix at each supplied height; a
global polynomial maximum requires sufficiently well-spaced supplied heights,
for example every sufficiently large dyadic height. The little-o hypothesis
alone gives no power through this comparison. Likewise the critical cost
bound \(U_+=o(1/R)\) implies only \(N=o(R)\) through the direct count
identity, not \(N=o(R^\theta)\); its boundedness consumer is the different
fixed-charge argument.

The proposed law \(\Phi(A)\le C\log(A)A/m(A)\), where \(m(A)\)
is the least climber, remains unproved. A generic maximum exponent \(B\)
would combine with it to beat \(\theta\) only for \(B<32/11\).
The unboxed first-dip decomposition still owes pre-dip hits, never-dipping
starts and each selected entry's complete later hitting flag. None is
discarded by replacing it with a finite horizon.

## Other first tests and their remaining input

The [[research/models_computation/moving_scale_hubs/evidence/_index|retained evidence]] supplies complete first-exit control
panels, a bounded-depth inverse-run search and an optional random-law probe.
For the latter, the iid Syracuse variable obeys
\(S_{j+1}=(3S_j+1)2^{-A}\pmod{3^{j+1}}\), with
\(\Pr(A=a)=2^{-a}\). Restricting each exponent to \(1\le A\le40\)
gives an exact integer subdistribution of mass \((1-2^{-40})^j\).
The omitted Fourier mass is at most \(j2^{-40}\). Numerical Fourier
evaluations at two frequencies do not certify a uniform exponential mixing
law; their reported first tests use no interval-certified trigonometric
comparison. Even such a law would need a new transfer to the actual selected
integer sources and their full first-passage future. No iid premise enters
the signed consumer.

Finite multiplier comparisons and the boxed-tree upper proposal remain
exploratory. The tested \(7x+1\) first-exit graph at \(A=2^{24}\) has
\(\Phi(A)=9009\) and least climber 3. Neither this finite trace nor the
model roots of \(2^{-s}+q^{-1}(q/2)^s=1\) proves an asymptotic integer
predecessor exponent or a divergent orbit. The
[[research/models_computation/moving_scale_hubs/peak_recursion|native quarter-integrated comparison]] also remains open;
even a proof would leave its pre-dip peaks and same-high-ceiling lower-source
term unpaid. These are separate hypotheses, not interchangeable names for
one already settled rate statement.
