---
name: theory/models_computation/L8000_native_binary_neighbor_branch/_proof
title: "Proof of the native binary-neighbor branch"
desc: "Exact valuations, the integer parameter domain and the whole-height envelope."
tags: []
sources: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:00:00Z
---

# Proof of the native binary-neighbor branch

***

This is the author-recorded proof of
[[theory/models_computation/L8000_native_binary_neighbor_branch/_index|L8000]].
Indices satisfy x_n=x_0 and mx_j+c=2^{a_{j+1}}x_{j+1}.
Put P_j=2^{a_1+...+a_j}, P_0=1, and

\[
S=\sum_{j=0}^{n-1}m^{n-1-j}P_j,\qquad Dx_0=cS.
\]

Thus D has sign c and is odd. Write a=a_n, y=x_0+Qs and u=Ds+c.
The first n-2 odd steps have their old exact exponents: their labels are
x_j+s m^j Q/P_j, and before each division the extra term retains at least
one more factor of two than the old exponent. The next unnormalized label
is h=x_{n-1}+s m^{n-1}, with

\[
mh=2^a y-u.
\]

On the proposed domain u is divisible by 2^E. Since E>a and y is odd,
h has exact valuation a. Therefore the (n-1)st odd step has exponent
a_{n-1}+a and lands at w=(y-u/2^a)/m. Its next numerator satisfies

\[
mw+c=x_0+c+Qs-u/2^a.
\]

Both terms after x_0+c are divisible by 2^q. Because v<q, its valuation
is exactly v. Its odd quotient is

\[
\frac{x_0+c}{2^v}
 +\frac{Q}{2^v}\frac{m^n s-c}{2^E}
 =x_*+Q_*s_*.
\]

The congruences m^n s-c=0 modulo 2^E and Ds+c=0 modulo 2^E are equivalent.
Consequently s_* is an integer, and it is positive since m^n s-c>0.
Conversely, for the displayed word its affine formula gives this same s_*;
integer membership in x_*+Q_*Z therefore requires the congruence. This proves
the necessary-and-sufficient statement for the word together with membership.

For c=1, D>0 gives 0<s_*<s. Also x_*<=x_0, with strict inequality if
x_0>1, and Q_*<Q. Hence the endpoint is strictly less than y, including
the terminal case x_0=1. For c=-1, D<0 gives s_*>s. The same assertion of
strict contraction is therefore unavailable for signed cycles.

For any beta with 2^beta=1 modulo |D|, set
s=c(2^beta-1)/D. If beta>=E this is in the domain and

\[
s_*=s-c2^{\beta-E},\qquad Ds_*+c=c m^n2^{\beta-E}.
\]

Choosing a larger beta changes the initial integer. It makes no assertion
about the fate of a translate made with the least order.

## Exact whole height

Expand W into shortcut parities p_0,...,p_{L-1}, with L=E+v, replacing an
exponent a by one odd step followed by a-1 even steps. Let h_j count the
ones before j, and put B_0=0, with B_{j+1}=B_j for p_j=0 and
B_{j+1}=mB_j+c2^j for p_j=1. Induction gives

\[
z_j(s)=\frac{m^{h_j}(x_0+Qs)+B_j}{2^j},\qquad 0\le j\le L.
\]

All these are actual shortcut iterates on the proved domain. The exact
intermediate whole maximum is

\[
H_W(s)=\max\bigl(\{z_j(s):0\le j\le L\}
 \cup\{mz_j(s)+c:0\le j<L,\ p_j=1\}\bigr).
\]

This includes every unhalved odd production; subsequent halving values do
not exceed it. It is a finite maximum of explicit affine functions of s.
Endpoint descent is not substituted for this charge.

## Closure is a separate input

At the new anchor the old word's closure defect is
Dx_*-cS=D(x_*-x_0), nonzero in the nonterminal positive case. The fixed
point of W itself is

\[
\theta=\frac{Dx_0+c(2^E-Q)}{2^{E+v}-m^n}.
\]

For c=1 it is positive, smaller than x_0, and its n odd labels are
pointwise below the corresponding source labels. The first n-2 maps are
unchanged positive affine maps; the merged next step divides the source's
last label by an additional 2^{a_n}. It therefore has smaller whole cycle
maximum as well. None of these inequalities makes theta integral.
For example it is 163/131 for the production-five cycle at 13 and 85/101
for the threefold terminal word. Integer recovery is not a conclusion of
this claim.
