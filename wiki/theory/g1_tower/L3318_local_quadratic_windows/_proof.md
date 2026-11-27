---
name: theory/g1_tower/L3318_local_quadratic_windows/_proof
desc: |
  Group localization retains the original Gaussian saving while allowing
  bounded support and even-clock changes outside the cancellation window.
tags: []
sources: []
created: 2026-10-28T03:58:00Z
updated: 2026-10-28T03:58:00Z
---

# theory/g1_tower/L3318_local_quadratic_windows/_proof

***

This is a complete author proof, without independent verification.
Write q_i=ai(i+1)/2+bi, E_i=p_i-q_i and s=aj+b. Then
0<=E_i<=Mi and E_i is nondecreasing. At a stated cut put r=floor(5j/8)
and t=2^g. We may take j large enough that j>r>=1 and
a(r+1)+1>G. The coefficient degree and formal-order arguments below
only require j>r>=1.

The Gaussian polynomials have nonnegative integer coefficients, degree
h(r-h), and satisfy

$$
 \sum_{h=0}^r(-x)^h q^{h(h-1)/2}{r\brack h}_q
       =\prod_{v=0}^{r-1}(1-xq^v).
$$

These are the identities proved in
[[theory/g1_tower/L3317_growing_gaussian_cancellation/_index|L3317's finite cancellation argument]].
Set B as in the statement. Its h-th summand has degree
hs+ah(r-h), at most rs, so deg B=rs. Also
D-rs=q_(j-r-1)+E_(j-1)>=0.

## Three groups of source terms

In B Phi group a source index i and a denominator index h by l=i+h.
The window hypotheses give constants E,H such that

$$
 E_i=E,\qquad c_i=(t-1)2^H t^i
       \quad (j-r\le i\le j+r-1).
$$

Here H=G_(j-r)-g(j-r) can be negative; the displayed coefficients
are still the original integers. For j<=l<=j+r-1 every index l-h
lies in this window. That entire group is

$$
 (t-1)2^H t^l Z^{q_l+E}
       \prod_{v=0}^{r-1}(1-Z^{a(j-l+v)})=0.
 \tag{1}
$$

For l<j no coefficient cancellation is needed. Every summand has
degree at most

$$
 q_l+E+a h(j+r-l)-a h(h+1)/2,
       \qquad 0\le h\le\min(l,r).                 \tag{2}
$$

This expression increases with h. When r<=l<j its maximum is
q_l+E+ar(j-l)+ar(r-1)/2, which increases with l and reaches D
at l=j-1. When l<r the maximum is E+l(a(j+r-l)+b), which
increases through l=r-1 and is below E+rs<=D. The coefficients
outside the window can therefore be arbitrary at this stage. The
bound E_(l-h)<=E, not any omission of the prefix, justifies (2).

For l>=j+r we have i=l-h>=j. The least possible exponent in that
summand is p_i+hs. At fixed l this increases when i increases:
the difference is s_(i+1)-s>=a(i+1-j)>0. It is thus minimized at
h=r, i=l-r. As l increases its minimum increases strictly. Its
unique global minimum is N=p_j+rs, at l=j+r, h=r, i=j; the
Gaussian coefficient there is one. Hence A=[B Phi]_(<=D)
contains exactly the low groups, the middle groups vanish, and
B Phi-A has exact order N with coefficient

$$
 (-1)^r(t-1)2^{G_j+gr}.                           \tag{3}
$$

In particular N>D. The argument retains all later source terms.

## Exact order after dyadic evaluation

The least order contributed by the summand indexed by i,h is
p_i+hs+G_i+gh. Extra Gaussian monomials have nonnegative extra
degree and integral coefficients, so cannot lower that order.
Among the high groups, increasing i and decreasing h at fixed l
changes the bound by

$$
 s_{i+1}+g_i-s-g.
$$

For j<=i<=j+r-1 this is at least a(i+1-j)>0. For i>=j+r it is at least
a(r+1)+1-g>0, since eta_(i+1)>=0 and g_i>=1. The least bound
is again the unique term i=j,h=r, and it equals N+G_j+gr.
For fixed h the bounds tend to infinity with i. Thus the infinite
dyadic sum converges and has exactly this order. This proves more
than a lower bound inferred from formal contact.

## Full price and the single positive integer

The entire source has real radius one: G_i<=Gi, with the G on
the right denoting the fixed clock bound, and p_i=ai^2/2+O(i).
Thus Phi_R(xi) is finite and positive at xi=2/3. The coefficient
bound for the Gaussian polynomials gives, uniformly in 1<=g<=G,

$$
 \|B-1\|_\xi\le\sum_{h=1}^r z_j^h,
       \qquad z_j=\frac{2^G\xi^{aj+b}}{1-\xi^a}
       \longrightarrow0.
$$

Truncation is a contraction in the weighted coefficient norm, so

$$
 \|A-\Phi\|_\xi\le
   \|B-1\|_\xi\|\Phi\|_\xi+
                  \sum_{p_i>D}c_i\xi^{p_i}
       \longrightarrow0.                         \tag{4}
$$

Consequently B(xi)>0 and A(xi)>0 eventually. For the fixed
nonnegative prefix in the statement, C(xi)>0 and

$$
 \|B\|_\xi+\|C\|_\xi
       \longrightarrow1+F(\xi)+2^e\xi^k\Phi_R(\xi)>0.
$$

With n=D+k, P=3^n(||B||_xi+||C||_xi) is the exact ordinary
integer coefficient price of both full graph blocks. In particular
log_2 P=log_2(3)D+O(1). No odd index or evaluated-content saving
is used. Since E_j=O(j), G_j=O(j), r/j tends to 5/8 and g is
bounded, the leading limits are

$$
 \frac{D}{j^2}\longrightarrow\frac{89a}{128},
 \qquad
 \frac{N+G_j+gr+e+k}{j^2}\longrightarrow\frac{144a}{128}.
$$

Their difference gives the stated saving. The lower bound a/80
follows from log_2(3)<8/5, itself equivalent to 3^5<2^8.

If f_2(xi)=-Y for one fixed positive ordinary integer Y, where
f=F+2^e Z^k Phi, the integers u=3^nB(xi), v=3^nC(xi) satisfy

$$
 v_2(uY+v)=N+G_j+gr+e+k,
       \qquad0<uY+v\le\max(1,Y)P.
$$

The growing margin contradicts these inequalities at that same Y.
Separate finite integer realizers are never used.

## An infinite perturbed example and the controls

Let eta_i be one exactly when i=8^m, m>=0, and zero otherwise,
and let every g_i equal one. For j=3*8^m and large m, r=5j/8
is integral, j-r=(9/8)8^m exceeds 8^m, and j+r=(39/8)8^m
is less than 8^(m+1). These windows contain no support defect.
There are infinitely many defects, so no fixed prefix turns the
whole remaining support into an exact quadratic.

More generally the bounded perturbations and clocks in the theorem
define formal H1 reset words, without claiming integer realization.
At successive odd starts, the score 3d_j-2tau_j has difference
3(d_(j+1)-d_j)-2(d_j+g_j), eventually negative and tending to
minus infinity cumulatively. Even times are eventually dominated
by the following deep odd start. Within an odd run, a pd time of
remaining depth u must have 5u>=3d_(j+1)-2g_j. Thus its depth
tends to infinity. Here d_j=aj+b+eta_j for j>=1; the fixed
initial depth has no effect on the conclusion.

At multiplier five the same degree/order calculation has leading
saving a(144-89log_2(5))/128<0. This is the price comparison for
this construction only. A minus-sign source loses positivity of
the numerator coordinate. The seed-seven root and the positive
cycles of the sign and multiplier controls are retained exactly
in the evidence; their words do not satisfy the growing quadratic
window hypotheses.

The theorem does not assert that a defect inside the window can
be repaired. In the unit-clock example j=16,r=10 with one unit
defect at index 16, direct substitution has D=265 and residual
order 276 rather than 453, and negative paid margin. The
gcd-reduced consecutive-difference determinant at j=16,r=8 on
that same word has degree 326, contact 417, original precision
447 for prefix Z^6, evaluated odd content one, and price greater
than 2^V. These exact finite failures leave the complete source
and other parameter selections open.
