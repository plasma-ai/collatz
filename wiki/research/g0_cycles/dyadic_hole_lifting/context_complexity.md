---
name: research/g0_cycles/dyadic_hole_lifting/context_complexity
desc: "Integer context-spacing consumers, their block and decorated-return complexity bounds, and the missing uniform supplier."
tags: []
sources: []
created: 2026-10-26T16:17:53Z
updated: 2026-10-26T16:17:53Z
---

# research/g0_cycles/dyadic_hole_lifting/context_complexity

***

These are author-recorded consequences and research interfaces for the
[[research/g0_cycles/dyadic_hole_lifting/_index|literal return-graph sketch]].
The integer spacing argument is complete. No bound on the complexity of
an arbitrary cycle is supplied. Whenever the effective irrationality
measure is used below, it is
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 at its published-source qualification]]:
Rhin's stated theorem is consumed as published, not re-proved here.

## General block complexity

Let x_i be a primitive ordinary positive odd cycle with K>=2 states.
Write beta_i=bitlength(x_i), let w be the number of visited blocks, and
let T count the positions where beta changes. Let m be the least
nonnegative integer such that 2*3^m>max(x)-min(x).

If two positions have the same preceding m exponents, subtraction of
their affine rows gives

\[
 3^m(x-x')=2^E(y-y').
\]

The terminal states are distinct odd integers, so y-y' is a nonzero
multiple of 2*3^m, contrary to the definition of m. Thus all K
length-m cyclic exponent contexts are distinct. This is precisely where
one ordinary integer cycle, rather than a family of rational paths, enters.

For block j define, on 0<=theta<1, the lift

\[
 F_j(\theta)=\log_2(3\cdot2^{j-1+\theta}+1)-(j-1),
 \qquad F_j(\theta+1)=F_j(\theta)+1.
\]

It is strictly increasing, including its upward jump at an integer:
the right and left seam values compare 3*2^j+2 with 3*2^j+1.
The homogeneous carry at x in block j is floor(F_j(theta)), and
the next normalized angle is its fractional part. For a prescribed
sequence of m blocks, form the successive compositions G_t.
Each is increasing of degree one. Consequently floor(G_t(theta))
has at most one threshold on [0,1), and the joint carry vector has
at most m+1 values. The exponent is recovered as
e_t=D_t+beta_t-beta_{t+1}. If p_beta counts cyclic block contexts,

\[
 K\le(m+1)p_\beta(m+1),\qquad K\le w(m+1)+Tm.
\]

For the second inequality, at most Tm windows cross a block transition;
the remaining windows have at most m+1 exponent patterns per constant
block. No assumption about random itineraries is used. The seam
argument requires positive unit forcing; it does not extend as written
to 3x-1, whose seam jump is downward.

The product identity and L328 give, for a=min(x),

\[
 \frac1{360K^{143/10}}<\frac EK-\log_2 3
 =\frac1{K\ln2}\sum_i\ln(1+1/(3x_i))
 <\frac1{3a\ln2},
 \qquad a<174K^{143/10}.
\]

Here ln2>56/81>20/29 justifies the final constant. Upward block
motion is skip-free because bitlength(S(x))<=bitlength(x)+1,
so the visited blocks are contiguous and max(x)/min(x)<2^w.
Using 87<3^5 and log_3(2)<7/11 gives

\[
 m<6+7w/11+(91/10)\log_2 K,
 \qquad
 K<(w+T)(7+7w/11+(91/10)\log_2 K).
\]

If w>1, at least w-1 upward transitions and one downward transition
are needed around the cycle, so w<=T. One may then replace the last
right-hand side by 2T(7+7T/11+(91/10)log_2 K). These are necessary
inequalities, not an unrestricted exclusion or a finite remainder proof.

## Level arcs and temporal transitions are different

Put K=306, E=485, r_i=485i modulo 306, and b_i=0 precisely on the
level arc 200<=r_i<250, with b_i=1 elsewhere. Set

\[
 e_i=\lfloor485(i+1)/306\rfloor-\lfloor485i/306\rfloor
       +b_i-b_{i+1}.
\]

This positive exponent word has a primitive positive rational fixed
cycle. Its one level arc produces 100 temporal b-transitions, and
its actual bit-length word has 128 transitions and visits blocks
16,17,18. At length 10 it has 33 exponent contexts. The
[[research/g0_cycles/dyadic_hole_lifting/evidence/_index|exact probe]]
checks the complete word and rational trajectory. It is not an
integer countercycle.

The valid interface is direct rotation complexity. For a mechanical
word with r cyclic level arcs of decoration, the length-m exponent
context changes at at most m+1 mechanical thresholds and 2r(m+1)
translated decoration boundaries. Hence

\[
 p_e(m)\le(2r+1)(m+1).
\]

The one-arc example attains 33=3(10+1). This bypasses temporal T,
but supplies no bound on an unrestricted number of level arcs.

## Decorated hole-return contexts

Suppose an ordinary P/Q/R return cycle has n holes, c labels of
type C=Q/R, and its increasing ranks rotate by c. Write
gamma=c/n, a=min(h), z=max(h), and r=min(#Q,#R). This is an
explicit restricted hypothesis, not a property of the complete return
graph. Its binary skeleton is mechanical, so a length-l context has
at least floor(lc/n) C letters and at least
k_l=2l+floor(lc/n) ordinary odd steps.

If two positions have the same full decorated context, subtract
their rows. Terminal holes are distinct integers congruent to 3
modulo 4, so

\[
 z-a\ge4\cdot3^{k_l}.
\]

Thus 4*3^{k_l}>z-a forces all n contexts to be different.
Changing the r minority labels affects at most rl starting windows;
therefore p_decorated(l)<=(r+1)l+1. More generally, for a uniformly
chosen cyclic starting position the entropy chain rule gives

\[
 H(\text{full context})\le\log_2(l+1)+l\gamma h_2(r/c).
\]

Indeed the skeleton has at most l+1 contexts. At each position,
a C occurs with probability gamma, and conditional on C its minority
frequency is r/c. Conditioning on the entire skeleton only decreases
this upper bound. If the spacing test forces distinct contexts, the
left side is log_2 n. Exponentiating gives the exact finite check

\[
 n^n r^{lr}(c-r)^{l(c-r)}
 \le(l+1)^n c^{lc}\prod_v f_v^{f_v},
\]

where f_v is the multiplicity of decorated context v and 0^0=1.
The evidence of
[[theory/g0_cycles/L2281_sparse_decorated_return_exclusion/_index|L2281]]
checks this identity on the stated finite recipes and supplies its
complete one-minority exclusion. With L328, the hole geometry gives
z-a<155((2+gamma)n)^{143/10}; the detailed derivation is in that
claim. Combining these bounds gives a finite-period consumer whenever

\[
 A_\mu(\gamma,\epsilon)
 =\frac{\mu\gamma h_2(\epsilon)}{(2+\gamma)\log_2 3}<1
\]

with a uniform margin, where mu=143/10 and epsilon=r/c. One may
choose l at most
1+[log_3(465/4)+mu log_3((2+gamma)n)]/(2+gamma). The extra factor
3 accounts for the floor in k_l.

For any unbounded family of ordinary P/Q/R cycles,
gamma tends to gamma_*=ln(9/8)/ln(4/3). In fact distinct hole
spacing and the hole interval imply a>8(n-1). Writing the return
product as its homogeneous part times positive corrections gives

\[
 (\gamma-\gamma_*)\ln(4/3)
 =\frac1n\sum_i\ln(1+\rho_i/(3^{k_i}h_i))
 <\frac{31}{216(n-1)},
\]

where rho_i is 5,19 or 31. The unrestricted limiting coefficient
at mu=14.3 is about 1.53311. A sufficient density condition in
this limit is h_2(epsilon)<0.6522674, approximately
epsilon<0.1676356 on [0,1/2]. These decimals are descriptions of
the coefficient, not a certified period cutoff.

The dense rational construction in
[[theory/g0_cycles/L2282_guarded_rational_return_controls/_index|L2282]]
has all the real ordering guards but violates this sufficient density
condition. It does not refute an integer-only supplier, or a sharper
entropy bound using the arrangement rather than just the density of
decorations. The sparse rational construction is rejected by the
integer context test itself: a repeated three-return context has at
least seven odd steps and would require spread at least 4*3^7=8748,
while its spread is below 7500.

An effective measure with exponent 8.616 would instead have limiting
unrestricted coefficient about 0.92373. This is a conditional first
test, not a consumed input: L328's source discussion retains no printed
validity threshold for that improvement. An effective threshold and
the resulting finite remainder would still be needed, as would a
way to cover arbitrary return words and nonrotating orderings.
The limiting coefficient simplifies to mu(2-3/log_2 3). Its comparisons
with one at mu=14.3 and mu=8.616 are certified respectively by
3^92>2^143 and 3^2029<2^3231 in the local evidence.
