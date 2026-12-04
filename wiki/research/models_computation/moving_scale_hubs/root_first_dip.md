---
name: research/models_computation/moving_scale_hubs/root_first_dip
title: Complete first dips of the original boundary roots
desc: An exact disjoint root partition retains landing multiplicities, later mergers and positive cross prices; its weighted-landing estimate is proved but has no uniform bound.
created: 2026-10-28T03:20:00Z
updated: 2026-10-28T03:20:00Z
---

# Complete first dips of the original boundary roots

The [[research/models_computation/moving_scale_hubs/residue_forcing|exact residue equation]]
leaves the mean discrepancy forced by boundary roots. This page splits
those roots by their actual first dips. The identities and inequalities
are author-recorded; the uniform price and boundedness remain open.

## Disjoint source partition

Use \(T(n)=n/2\) on even integers and \((qn+c)/2\) on odd integers,
where \((q,c)\in\{(3,1),(3,-1),(5,1)\}\). Fix \(A\ge2\),
\(B=2A\), \(p=5/3\), \(t=10/21\), and
\[
 \mathcal R_B=\{1\le n<B:n\text{ odd},\ T(n)\ge B\}.
\]
Each root is one original source even if its future merges with others.
For the plus map the images are the distinct integers congruent to 2
modulo 3 in \([B,3B/2)\).

Start the excursion of \(n\in\mathcal R_B\) at \(T(n)\). Let
\(\tau_n\) be its first subsequent time below \(A\), or infinity.
For a finite dip let \(y_n\) be the landing and \(h_n\) the maximum
before that dip. A downward crossing must be even, so
\(A/2\le y_n<A\). Starting after the initial exit also covers quinary
roots which originally lay below \(A\).

At \(H_j=2^{j+1}A\), write \(e_{H_j}(y)\) for the first exit value,
or zero if none occurs. Let \(P_j(f)\) count roots whose first exit
\(f\) at this height occurs before the dip, including never-dipping
roots that reach the height. Put
\[
 k_j(y)=\#\{n\in\mathcal R_B:\tau_n<\infty,
                         \ y_n=y,\ h_n<H_j\},\qquad
 S_j(f)=\sum_{y:e_{H_j}(y)=f}k_j(y).
\]
Then the number \(r_j(f)\) of original boundary roots in the first-exit
component \(f>0\) satisfies exactly
\[
 r_j(f)=P_j(f)+S_j(f).                                  \tag{1}
\]
Indeed a root first reaches \(H_j\) before its first dip, or it dips
with all previous values below \(H_j\) and its future first exit is the
landing's first exit. These alternatives are disjoint. A root that never
dips is retained in the pre-dip case if it reaches \(H_j\), and otherwise
has no contribution at that height. No future is truncated in (1).

## Weighted repair and its proof

For \(f>0\), let
\[
 d_j(f)=\#\{y:k_j(y)>0,\ e_{H_j}(y)=f\}.
\]
Define the nonnegative, possibly infinite, sums
\[
 U_A=\sum_{j,f>0}t^jP_j(f)^p,\qquad
 W_A=\sum_{j,f>0}t^j d_j(f)^{p-1}
                  \sum_{y:e_{H_j}(y)=f}k_j(y)^p.
\]
Holder on the \(d_j(f)\) distinct positive landing loads yields
\[
 S_j(f)^p\le d_j(f)^{p-1}\sum_{y:e_{H_j}(y)=f}k_j(y)^p.
\]
When \(d_j(f)=0\), both sides are zero. Summing and applying
\((a+b)^p\le2^{p-1}(a^p+b^p)\) to (1) gives
\[
 V_A:=\sum_{j,f>0}t^jr_j(f)^p
       \le2^{p-1}(U_A+W_A).                            \tag{2}
\]
All inequalities also hold for finite partial sums; nonnegativity permits
passage to the infinite sums. In fact \(V_A\) is finite by total root
mass and geometric discounting. The right side's uniform growth is open.

The coarse alternative keeps only the largest landing multiplicity
\(M_A=\max_y\#\{n\in\mathcal R_B:y_n=y\}\), with zero if there
are no dips. If \(L_j(f)\) counts the original sources \(n<A\) in
the same first-exit component, then \(S_j(f)\le M_AL_j(f)\). In the
notation of
[[theory/models_computation/moving_scale_hubs/L8718_fractional_component_consumer/_index|the complete fractional potential]],
\[
 \sum_{j,f}t^jS_j(f)^p\le M_A^p\mu(Q_A-E_A).
\]
Even a uniform \(M_A\) would compare to the old unknown return potential,
not supply the desired linear or near-linear error. The sharper cost
\(W_A\) retains the number of landing points which subsequently merge.

## Actual counterexamples and complete finite prices

At \(A=512\), the plus map has 171 roots and 90 distinct first-dip
landings. Roots 689, 763, 859, 919, 967 and 1017 all land first at 388.
Thus landing injectivity is false on ordinary positive integers.

At \(H=2048\), the component exiting at 2429 contains one pre-dip
root, 719, and 35 post-dip roots with 26 distinct landings. Its fractional
price is \(36^p>1+35^p\). Hence separate pre/post prices omit a positive
term. The complete plus-map prices, divided by \(A\), have certified
rational enclosures within the following displayed intervals:

| Quantity | Lower bound | Upper bound |
|---|---|---|
| \(V_A/A\) | 1.23941814023 | 1.23941814024 |
| \(U_A/A\) | 0.45511618778 | 0.45511618779 |
| \(\sum t^jS_j(f)^p/A\) | 0.72630508445 | 0.72630508446 |
| Omitted cross price divided by \(A\) | 0.05799686799 | 0.05799686801 |
| \(\sum_{j,y}t^jk_j(y)^p/A\) | 0.34513560081 | 0.34513560083 |
| \(W_A/A\) | 0.87958583354 | 0.87958583358 |

The landing-only price is strictly smaller than the post-dip price, so
contractivity from that proxy to the actual post-dip price is false.
The proxy's nonzero geometric tail is included: its masks remain positive
even after every actual source absorbs. Equation (2) retains the missing
merger cost rather than asserting such contractivity.

For \(3x-1\), all 171 roots dip at these cutoffs, with 94 landing
values and maximum load 8. Its complete \(W_A/A\) lies between
.05807010217 and .05807010218; its omitted cross price is positive.
Cycles are consistent with the boundedness target.

For \(5x+1\), 186 of 307 roots dip and 121 reach \(2^{22}\) before
any dip. Those 121 remain unresolved, not called divergent. Every height
through \(2^{22}\) is nevertheless resolved for each root. The evaluated
\(W_A/A\) lies between .40859859292 and .40859859295; this is not a
complete \(W_A\) bound. The entire unevaluated root-price tail satisfies
\[
 \sum_{j\ge N,f}t^jr_j(f)^p\le\frac{t^N}{1-t}r_{N-1}^{\,p},
\]
where \(r_{N-1}\) is the total surviving root count at the last evaluated
height. Divided by \(A\), the bound is below .002944534. That bound is
for \(V_A\), not automatically for the stronger weighted cost \(W_A\).

## Open link and reproduction

A uniform estimate for \(U_A+W_A\) would bound the boundary-root price.
The residue and cohort terms in the
[[research/models_computation/moving_scale_hubs/residue_forcing|exact stationary projection]]
and the independent return-coalescence input would still require payment.
No constant inferred from the finite panel proves an eventual all-dyadic
bound. Both estimates in
[[theory/models_computation/moving_scale_hubs/L8719_fractional_uniform_suppliers/_index|L8719]]
remain open, as do their relaxed-error alternatives.

The [[research/models_computation/moving_scale_hubs/evidence/_index|residue-only evidence]]
reconstructs the roots, first dips, complete first-exit labels and every
displayed price from original sources below 4096. It retains multiplicity
and unresolved cases, and uses exact rational cube-root enclosures. From
the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --residue-only
~~~
