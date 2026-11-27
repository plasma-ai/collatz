---
name: theory/g2_divergence/L4866_finite_clock_bank_renewal/_proof
title: "A complete renewal bound for a finite bank of relative clocks — proof"
desc: "Complete argument, hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# A complete renewal bound for a finite bank of relative clocks — proof

***

Use T(x)=x/2 for even x and (3x+1)/2 for odd x. For an ordinary
output y define D_y(t)=sup_(s>=0)[3v2(T^(t+s)(y)+1)-2s].
The full future supremum, not a truncated estimate, appears below.

Fix one pair of positive ordinary originals x0,y0. Let S be a finite set of m
integer offsets. At increasing integer output times t_i, suppose actual
selected offsets delta_i in S satisfy

    1 <= |T^t_i(y0)-T^(t_i+delta_i)(x0)| <= B.              (G)

Indices must be nonnegative. Put ell_i=t_(i+1)-t_i and

    E_i = sup_(j>=i) [7m ell_j-2(t_j-t_i)].                 (H)

Choose an integer R>=1 with (3/2)^R>B. If x0 diverges and liminf E_i is
finite, then y0 diverges and is H2. More precisely, after discarding finitely
many cuts,

    D_y(t_i) <= G_m E_i + H_m R <= E_i+4mR,                (I)
    rho=1+2/(7m),
    G_m=(3/2)(rho^(m+1)-1)<1,
    H_m=3rho(rho^m-1)/(rho-1)<4m.

For m=1 this reproduces the constants 48/49 and 27/7 of L4861.
The offsets are allowed to change at every cut; they need not be known from a
finite sliding window. The originals, B and the finite set S stay fixed.

## Proof of the consumer

At any cut, compare y_u with the single shifted input T^(u+delta)(x0).
During an uninterrupted output odd run, a positive difference increases by
at least 3/2 each step. Starting with a negative difference of magnitude at
most B and input at least 3B, either common odd steps increase its magnitude
by 3/2, or the first input-even/output-odd step makes it positive and larger
than B. The exact calculation is the one in
[[theory/g2_divergence/L4861_bounded_difference_renewal_transport/_index|L4861]]:
for delta=Y-X, an output-odd step gives delta'=3delta/2 when X is odd,
and delta'=3delta/2+X+1/2 when X is even. After q common odd steps,
the first latter mismatch gives
(3/2)^q(X+1+(3/2)delta)-1/2>B when -B<=delta<0 and X>=3B. Therefore two cuts of the
SAME offset, at least R apart inside an output odd run, are impossible.
Divergence of x0 ensures the required input floor at every sufficiently late
cut for every offset in S.

Fix i and u>=t_i, and choose a with t_a<=u<t_(a+1). Start with the cut
t_(a+1), and then choose successively the first cut at least R after the
preceding selected cut, m times. These m+1 selected cuts have pairwise gaps
at least R. By pigeonhole two have the same offset. Thus an output odd run
starting at u ends no later than the last of them.

Set Delta=t_a-t_i and eta=u-t_a. If E_i is finite, (H) implies
ell_j<=(E_i+2(t_j-t_i))/(7m). The first selected cut has displacement at
most rho Delta+E_i/(7m) from t_i. Each subsequent selection, since its
predecessor is less than R before it, maps a displacement bound z to

    z_next <= rho(z+R)+E_i/(7m).

After m such selections the final displacement is at most

    rho^(m+1)Delta
      +(E_i/2)(rho^(m+1)-1)
      +rho R(rho^m-1)/(rho-1).

Subtract the start displacement Delta+eta, multiply the run-length bound by
three, and subtract 2(u-t_i). The result is

    3d_y(u)-2(u-t_i)
      <= [3rho^(m+1)-5]Delta -5eta +G_m E_i+H_m R.

The coefficient of Delta is negative. For c=2/7 the function
(v+1)log(1+c/v) decreases for v>=1: its derivative is less than
c(c-1)/(v(v+c))<0. Consequently rho^(m+1)<=81/49<5/3.
Also rho^m<exp(2/7)<4/3, using log(4/3)>2/7; hence
H_m=3rho sum_(j=0)^(m-1)rho^j<4m. Taking the supremum over the full
future proves (I). The case E_i=infinity is vacuous.

At the selected cuts the output values tend to infinity, so its positive
integer orbit has an unbounded subsequence. A positive integer orbit which
does not tend to infinity repeats a bounded state and becomes periodic;
therefore y0 diverges. A cofinal bounded subsequence of E_i gives a cofinal
bounded subsequence of the COMPLETE D_y(t_i). [[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 converts this complete envelope bound into H2]].

This is a proved author-level conditional consumer. It does not require H2
of x0; that hypothesis remains for the occurrence construction. It does not
permit an unbounded offset set or changing the original y0.

## Failure of uniform same-cut supply

Merely allowing finitely many offsets cannot supply a uniform recurrence
bound from input D. On the [[theory/g2_divergence/L4862_half_source_reset_depth_obstruction/_index|paid reset family of L4862]] the actual reset values have the form

    x=2^(3q)u-5, y=x+1, u positive odd.

Indeed C((110)^q)=5(3^(2q)-2^(3q)), so the completion in L4862 gives
u=(2^(L-3q)+5)/3^(2q), a positive odd integer when L>3q.

For 0<=k<=3q the input is (110)^q, so

    x_k=3^s(k) 2^(3q-k)u-c_(k mod 3),
    s(k)=ceil(2k/3),   (c_0,c_1,c_2)=(5,7,10).

For 2<=t<=3q the output follows its long odd burst and

    y_t=3^(t-2) 2^(3q-t)u-1.

Fix any finite offset radius C and B. Put Z=3^(t-2)2^(3q-t)u. For |d|<=C,
when t+d is inside the displayed input word, the ratio of the homogeneous
part of x_(t+d) to Z is at most

    3^((-t+2C+8)/3) 2^C.

For t>=5C+11 this is at most 1/3. Thus, throughout

    max(5C+11, 2+ceil(log_3(3(B+1)/2))) <= t <= 3q-C,

one has y_t-x_(t+d)>B: the input's subtracted constant is at least five,
so its difference from y_t is at least 2Z/3+4. This interval grows without bound
as q grows. The full L4862 originals pay the same h and M=1 and have full
D_n(0)=15 and the entire displayed forward floor. Hence even a fixed finite
clock bank does not cure the UNIFORM same-cut return-supply problem.

These are convergent, varying originals. They do not refute eventual
source-dependent recurrence on a least divergent H2 source. The consumer is
therefore retained, and the actual sourcewise supplier stays open.


## Scope and controls

The originals and the finite offset set stay fixed. The actual input indices
may move among that set, but two selected cuts with the same offset compare
one fixed pair of trajectories. This is the extra pigeonhole step beyond
L4861. No assertion covers an unbounded offset set or replacement originals.

The separation estimate has analogues for 3x-1 and 5x+1 and supplies no
cycle exclusion or convergence by itself. In the signed 3x+1 extension,
x=-7 cycles and y=-3 reaches -1, with bounded positive differences but
an infinite output odd run; the positive-input hypothesis is essential.
The exact identity between odd-run length and v2(y+1), and the consumed
H2 criterion, have the stated ternary positive-map scope.
