---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/binary_carry_extinction
title: "Binary coarsening and the missing extinction bound"
desc: |
  Simultaneous binary division gives an exact nonlinear carry map and
  preserves the original gcd by a unit multiplier. Integral positive
  cycles terminate at zero. Neither that descent nor finite propagation
  supplies the needed period bound; primitive integer cycles with a
  different constant forcing extinguish in sublinear time.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T07:50:45Z
---

# Binary coarsening and the missing extinction bound

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/binary_carry_extinction/evidence/_index|evidence/]]: Exact binary carry and full-gcd recovery checks, a complete integer
path with one altered closing row, and three primitive constant-forcing
controls. Finite identity checks support the proofs and do not establish
a unit-forcing extinction-time lower bound or cycle exclusion.

***

This is author-recorded research by Plasma AI. The attempted supplier
uses global integer recovery on the whole remaining domain of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|unrestricted
cycle sketch]]. It constructs a decreasing integer height while keeping
the original conductor, but does not preserve the unit forcing or a
nonzero terminal object. The proposed extinction-time bound remains
unproved. No integral case is excluded and the twelve-class complement
is unchanged.

This operation differs from discarding the remainder in
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/dyadic_compression/_index|least-row
normalization]]: it retains every binary digit and every original row
equation. It is another exact representation of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/_index|finite
marked boundary]], with a quantitative test of a proposed use of that
boundary. Neither a new parser nor an order-preserving first return is
assumed.

## Exact division on the original row lattice

Let \(w=(e_i)_{i<K}\) have positive integer letters. Indices are cyclic,
\(A=\sum_i e_i\), and \(\Delta=2^A-3^K\ne0\). Write
\[
 (Lz)_i=2^{e_i}z_{i+1}-3z_i,\qquad
 R_w(c)=\sum_{i<K}3^{K-1-i}2^{E_i}c_i,
 \qquad E_i=\sum_{j<i}e_j.
\]
Successive substitution gives
\[
 R_w(Lz)=\Delta z_0,\qquad
 (L^{-1}c)_0=R_w(c)/\Delta.                         \tag{1}
\]
The corresponding identity at every rotation makes \(L\) invertible.
Set \(\rho=R_w(\mathbf1)\) and
\(g=\gcd(|\Delta|,\rho)\).

For an integer carry vector \(c\), put
\[
 \epsilon_i=[c_i]_2\in\{0,1\},\qquad
 \Phi_w(c)_i
   =\frac{c_i+3\epsilon_i-2^{e_i}\epsilon_{i+1}}2.
                                                               \tag{2}
\]
The numerator is even. Modulo 2, the row equation says that
\((L^{-1}c)_i\) has residue \(c_i\); the inverse exists over
the 2-adic integers because \(\Delta\) is odd. Hence (2) removes
the actual lowest binary digit of every coordinate, including for
rational coordinates with odd denominator. It also follows directly
that
\[
 L^{-1}\Phi_w(c)=\frac{L^{-1}c-\epsilon}{2},\qquad
 2R_w(\Phi_w(c))=R_w(c)-\Delta\epsilon_0.             \tag{3}
\]

Start at \(c^{(0)}=\mathbf1\), let
\(c^{(h+1)}=\Phi_w(c^{(h)})\), and retain the digit vector
\(a^{(h)}=\sum_{t<h}2^t\epsilon^{(t)}\). Then
\[
 \mathbf1=La^{(h)}+2^h c^{(h)},\qquad
 2^hR_w(c^{(h)})=\rho-\Delta a^{(h)}_0,\qquad
 \gcd(|\Delta|,R_w(c^{(h)}))=g.                       \tag{4}
\]
The last equality keeps the whole original gcd, with a unit multiplier
\(2^{-h}\) modulo \(|\Delta|\). There is no cofactor substitution
or uncharged nonunit loss.

The unit-start orbit stays in the explicit finite box
\[
                    1-2^{e_i}\le c_i^{(h)}\le2.       \tag{5}
\]
For the lower bound in (2), the two possible parities of \(c_i\)
give respective minima \(1-2^{e_i}\) and \(2-2^{e_i}\)
after the neighbor term is subtracted. For the upper bound the
largest even and odd possibilities give 1 and 2. This proves
invariance; the initial vector belongs to the box. Its size is
\(\prod_i(2^{e_i}+2)\), which lies between \(2^A\) and
\(2^{A+K}\). Calling this a finite-state map therefore supplies
no uniform small search.

## What actually decreases, and where the induction leaves its class

If \(x=L^{-1}\mathbf1\) is a positive integer vector, then
\[
 L^{-1}c^{(h)}=\left\lfloor x/2^h\right\rfloor,
 \qquad a^{(h)}=x\bmod2^h,\qquad
 H=1+\lfloor\log_2\max_i x_i\rfloor.                 \tag{6}
\]
In particular \(H\) is exactly the first time the complete carry
vector is zero. The maximum quotient decreases until then.
Conversely, \(c^{(h)}=0\) gives
\(L^{-1}\mathbf1=a^{(h)}\), a nonnegative integer vector.
For \(\Delta>0\) the positive-word fixed orbit is strictly
positive. Thus extinction at some finite time is exactly the original
positive integrality condition; it is not an easier condition proved by
the descent.

The forcing changes immediately:
\[
                       c_i^{(1)}=2-2^{e_i-1}.          \tag{7}
\]
The next object is a cycle of row equations with different carries,
not another positive unit-forcing Collatz cycle. Quotient states can
merge, and the last quotient is the zero vector. Exact recovery needs
the retained digits and the changed carries. The word, \(A,K,\Delta\)
remain unchanged throughout. No induced permutation on the original
distinct states, or admissible itinerary of a shorter unit-forcing
cycle, has been constructed.

On an integral input, the scalar certificate in (4) is
\[
              R_w(c^{(h)})=\Delta\lfloor x_0/2^h\rfloor.
                                                               \tag{8}
\]
Consequently making its absolute value smaller than \(\Delta\)
makes it zero. Even a nonzero carry vector can have zero selected
Cramer numerator. At total extinction the preserved gcd is
\(\gcd(\Delta,0)=\Delta\), not a deficit. A strictly decreasing
height without a preserved nonzero admissible class cannot prove the
required contradiction.

The same calculation applies to any radix \(b\ge2\) coprime to
\(\Delta\): choose \(\epsilon\in\{0,\ldots,b-1\}^K\)
by \(L\epsilon=c\pmod b\) and replace \(c\) by
\((c-L\epsilon)/b\). The Cramer numerator changes by a unit
modulo \(\Delta\), and an integral positive input ends at zero.
This does not cover a radix sharing a conductor prime; that division
would require its own prime-power correction.

## The quantitative period test

There is a concrete sufficient estimate to test. On a primitive
nontrivial integral cycle, a lower bound
\[
                              H\ge3K/5                 \tag{9}
\]
would contradict the qualified
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/small_box_phase/_index|original-state
height bound]] when \(K\ge32768\). That bound gives
\[
 H<12+15\log_2K+K\log_2(3/2).
\]
The exact comparison \(3^{80}<2^{127}\) gives
\(\log_2(3/2)<47/80\). For \(2^j\le K<2^{j+1}\),
\(j\ge15\), the needed remaining comparison follows from
\[
 2^{15}>80(27+15\cdot15),\qquad
 2^{j+1}-2^j>80\cdot15.
\]
Thus \(12+15\log_2K<K/80\), proving the implication.
It uses the height argument's L328/Rhin qualification. It supplies no
new period floor and leaves \(K<32768\) to the separately qualified
finite-range input of the combined sketch or a replacement.

Estimate (9) has **not** been proved. Distinct positive odd states
other than 1 give only \(K\le2^{H-1}-1\), a logarithmic lower
bound on \(H\). The fact that (2) propagates information at most
one row per division does not turn that bound into (9). Repeated
trivial words already extinguish in one division at arbitrarily large
traversal period; primitivity is an essential extra condition.

### A primitive family defeats the uniform-forcing extension

The attempted repair was to use the local propagation rule, primitive
ordered exponents and positive integer recovery, allowing a common odd
forcing and charging its binary height. That extension is false even
after any fixed multiple of the forcing height is charged.

Use the author-recorded
[[theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/_index|L725
two-period family]], whose construction is proved in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/large_gcd_families|original-gcd
account]]. For \(r\ge8\), put \(s=r+1\), mark even positions
\(2j\) when \(r\mid j\) and odd positions \(2j+1\) when
\(s\mid j\), and concatenate
\((2,1,2+b_{j+1}-b_j)\). The word is primitive, with
\(K=6rs,A=10rs\). Its unit-forcing rational orbit has a common
reduced odd denominator \(q>1\), prime to 6, and
\[
 q\le\frac{(32^{2r}-27^{2r})(32^{2s}-27^{2s})}{295}
       <\frac{2^{10(r+s)}}{295}.                         \tag{10}
\]

Here every rational state is less than 14. To see this without a
large-word height estimate, set \(y_j=2^{b_j}x_{3j}\). The exact
block equations give
\[
                32y_{j+1}=27y_j+29\,2^{b_j}.
\]
Their positive periodic solution is a weighted average of the two
constant-forcing fixed points, so
\(29/5<y_j<58/5\). Thus block entrances are between
\(29/10\) and \(58/5\), the next states are between
\(97/40\) and \(179/20\), and the third states are between
\(331/80\) and \(557/40<14\). Both forcing values occur,
so the inequalities are strict.

Now \(p_i=qx_i\) are distinct positive odd integers, with exact
equations \(2^{e_i}p_{i+1}=3p_i+q\). Applying (2) from
\(q\mathbf1\) extinguishes after
\[
 H_q=1+\lfloor\log_2\max_i p_i\rfloor
       \le10(r+s)-4=20r+6=o(K).                          \tag{11}
\]
Indeed \(\max p_i<14q<2^{10(r+s)-4}\), since \(224<295\).
Also \(\log_2q<10(r+s)\). Therefore, for every fixed
\(C\ge0\) and \(\eta>0\), the proposed bound
\(H_q+C\log_2q\ge\eta K\) fails for sufficiently large \(r\).
There is no cutoff repair for this uniform-forcing extension.

The retained exact checks include \((r,s)=(74,75)\):
\(K=33300,A=55500,H_q=1486\), and \(q\) has 1482 bits.
These are integer cycles of \(3x+q\), not of \(3x+1\).
Their unit-start carry vectors never extinguish, since the original
unit-forcing word has denominator \(q>1\). They do not refute (9)
on its exact domain. They show why causality and a charge for the
size of a common forcing do not supply its unit-specific step.

### An actual path makes almost every row disappear

There is also a control retaining unit forcing on all but one row.
The following is the complete actual odd-map path:

```text
41,31,47,71,107,161,121,91,137,103,155,233,175,263,395,593,
445,167,251,377,283,425,319,479,719,1079,1619,2429,911,1367,
2051,3077,577,433,325,61,23,35,53,5.
```

Close its row list by exponent 3 at the last edge. The final forcing
is \(8\cdot41-3\cdot5=313\); all other forcings are 1.
The exponent word is primitive, \((K,A)=(40,68)\), all states
are distinct odd positive units modulo 3, and the complete integer
vector extinguishes at \(H=12\). Changing that last forcing to
1 keeps the original positive word but changes its rational fixed
orbit. After twelve divisions from \(\mathbf1\), its only
nonzero carries are
\[
                    c_{35}=-6,\qquad c_{36}=1,
                    \qquad c_{38}=2.                    \tag{12}
\]
Indices start at zero. Its original \(g\) is 1.

For fixed word labels, a perturbation at one initial row can affect
only that row and its \(h\) preceding rows after \(h\) divisions,
by induction in (2). Hence large zero regions or almost complete
local extinction can coexist with the unresolved closing defect.
The control is a path with one altered closing equation, not an
integral unit-forcing cycle or an example in the surviving complement.

## Post-mortem and remaining obligation

The attempted induction used a genuine global integer operation and
a strictly decreasing height. It fails because the operation changes
the forcing, merges quotient states and admits zero as its terminal
object. Formula (4) preserves the original gcd even there. Restoring
the original unit equations from the retained digits restores the
original integrality question.

The attempted quantitative repair asks for (9). Its causal and
uniform-forcing versions fail by (10)--(12); charging a fixed amount
for the forcing's bit length does not repair them. A local row-cost
repair also cannot reuse the already refuted potential class in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/local_cost_certificate|marked
local-cost account]]. That obstruction has its stated finite-pattern
scope, not the scope of every function of the complete carry history.

The exact unit-forcing estimate (9) is neither proved nor refuted by
these controls. Extinction alone is equivalent to the original target,
and no argument makes its proposed quantitative strengthening easier.
It is therefore not adopted as a replacement proof sketch. Retrying
would require a new joint estimate that uses the value 1 in every
original row, or an itinerary-changing descent preserving an admissible
nonzero class with its recovery conditions. Neither has been supplied.
The hardest unrestricted link has not moved.

The [executable evidence](evidence/_index.md) checks the unit-multiplier
and digit-recovery identities, the finite box, the stated integer
controls, the family height bounds and the exact tail comparison.
The universal conclusions rest on the proofs above. These author
checks confer no independent tier or solution standing.
