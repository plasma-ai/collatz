---
name: theory/g0_cycles/L2789_ternary_carry_descent_family/_proof
desc: "The carry rows, positivity and strict peak comparison for every word over the two-letter parameter alphabet."
tags: []
sources: []
created: 2026-10-27T13:22:00Z
updated: 2026-10-27T13:22:00Z
---

# theory/g0_cycles/L2789_ternary_carry_descent_family/_proof

There are exactly two occurrences of exponent 2 in w. Any proper power
presentation would repeat twice, but the letters following those two
occurrences are 1 and 3. Thus w is primitive.

Use the unnormalized coefficients beta_0=1, beta_1=8, beta_h=2^b.
At positions j=0 and j=h the ratios Z_j/2^S_j are respectively 9/4
and 9. At every other position the two half-separated summands agree.
According as the preceding exponent is 1, 3 or 2, the ratio is 6, 3 or
4. These identities follow directly by comparing the two halves
(1,B,2,1) and (3,B,2,3), whose sums are b-2 and b+2.

It follows that c=(2,1^(h-2),0)^2, with

\[
 H_{j-c_j}=S_j+r_j,
 \qquad
 r_0=-2,\quad r_h=0,
\]

and r_j=1,0,2 at the other positions according as the preceding exponent
is 1,3,2. The labels j-c_j permute the positions. In the order shifted
by one, they exchange the two adjacent pairs that cross half boundaries
and fix every other position. This proves the full convolution rows.

Every target exponent is positive. To see this without a finite case
cutoff, set kappa(1)=1 and kappa(3)=0. Away from the boundary swaps, two
consecutive preceding exponents e,e' in {1,3} give target difference
e'+kappa(e')-kappa(e), which lies in {1,2,3}. On entering a swap, the
difference is 3-kappa(e). The two outgoing pairs at the half boundaries
are (1,2) and (1,3). If B is empty, these boundary checks cover every
position. This constructs the target rather than merely matching totals.

For an ordinary source D>0, and the coefficients are integral, hence
[[theory/g0_cycles/L2787_positive_cyclic_convolution_transport/_index|L2787 gives the entire positive integer target]].
At a carry-0 position a the convolution weights on source phases
a,a-1,a-h are 1/4,1/2,1/4. The
[[theory/g0_cycles/L2788_integer_spacing_carry_descent/_index|crossing formula of L2788]]
adds 1/2 there, subtracts 2/9 at carry-2 positions, and adds zero at
carry-1 positions. Both phases a and a-h follow exponent 2, so each
is at most (3M+1)/4. Thus

\[
 y_{\sigma(a)}\leq\frac12 M+rac12\frac{3M+1}{4}
                        +\frac12
                    =\frac{7M+5}{8}<M
 \quad\hbox{if }M>5.
\]

At every other position the three positive weights involve distinct
phases of the primitive source. Their average is strictly less than M;
the correction is nonpositive. The positive odd starts 1,3,5 all reach
1 by direct iteration, so a nontrivial ordinary cycle has M>5. Every
target phase is therefore strictly below M. L2788's A<2K argument gives
nontriviality, and the target primitive period is at most K.

For B=(1), normalize the target prefixes to H_0=0. The words are

```text
w=(1,1,2,1,3,1,2,3),
f=(1,2,1,2,2,2,1,3).
```

To specify the synchronous obstruction precisely, let
P_(i,t)=2^(e_t+...+e_(t+i-1)), for 0<=i,t<8, with cyclic e, and
b_i=2^(f_0+...+f_(i-1)). The exact matrix P is nonsingular. Solving
P alpha=b gives uniquely

```text
(-86/93,29/31,-16/31,23/31,-37/93,29/31,-16/31,23/31).
```

Hence this target prefix profile is not a nonnegative mixture of the
cyclic source profiles at that clock. Exact row elimination is retained
in the evidence. This is a statement about the specified mixture class,
not every non-affine transformation. The variable carries above construct
the target nevertheless; its normalized beta is
(1/4,2,0,0,32,0,0,0). The source and target maxima are respectively
54467/9823 and 41183/9823, so this exhibited source is rational.
