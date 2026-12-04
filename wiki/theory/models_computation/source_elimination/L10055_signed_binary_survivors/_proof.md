---
name: theory/models_computation/source_elimination/L10055_signed_binary_survivors/_proof
desc: "Exact signed coordinates for the two-block survivor, positive finite lifts and a repetition bound that leaves infinite integer survival open."
tags: []
sources: []
created: 2026-10-28T20:13:47Z
updated: 2026-10-28T20:13:47Z
---

# theory/models_computation/source_elimination/L10055_signed_binary_survivors/_proof

***

Let p=243, q=128, lambda=p/q and theta=q/p. The native Collatz blocks
A=1101110 and B=1110110 have maps (243x+287)/128 and
(243x+251)/128 and source residues 91 and 39 modulo 128.
At a continuing boundary after the first block, x=36v+31 with v>0.
Substitution gives

\[
v'=\frac{243v+107}{128}\quad(v\equiv87\pmod{128}),\qquad
v'=\frac{243v+106}{128}\quad(v\equiv18\pmod{128}).
\]

Each is the ceiling of 243v/128. The maps and residues follow by composing
the seven affine letters; the common boundary lattice follows because both
images are 4 modulo 9 and a continuing source is 3 modulo 4. Conversely the
specified v residues give all native letters, so no future bit is chosen
freely. These calculations prove the coordinate assertion without using the
open exclusion in L10054.

## Signed integer coordinate

Set sigma=230v+213. The v residues give sigma congruent to -1 and +1
modulo 256 respectively. If sigma=256j+delta, delta in {-1,1}, then

\[
M(\sigma)=\frac{243\sigma-115\delta}{128}=486j+\delta.
\]

The difference M(sigma)-sigma=230j preserves every invariant residue
class modulo 230. Positive domain points in class 213 correspond to positive
v: the only smaller nonnegative candidate v=0 has sigma=213, outside the
domain. Conversely the displayed substitution gives the two v branches.

Requiring the next sigma to belong to the domain yields exactly

| state and residue | next j | next state |
| --- | --- | --- |
| j=0 modulo 128 | 243j/128 | delta |
| delta=1, j=69 modulo 128 | (243j+1)/128 | -1 |
| delta=-1, j=59 modulo 128 | (243j-1)/128 | 1 |

For switch s in {0,1} this is

\[
qj_{n+1}-pj_n=e_n=\delta_n s_n,\qquad
\delta_{n+1}=\delta_n(-1)^{s_n}.
\]

For sigma>1, j>=1 and M(sigma)>sigma. For sigma<-1, j<=-1 and
M(sigma)<sigma. Thus the only integer periodic points of M are its fixed
points 1 and -1. These facts concern M; they assert nothing about other
Collatz cycles.

## Exact nearest-integer correspondence

Suppose an infinite positive M orbit is not the fixed point 1. All j_n>=1.
Since |e_n|<=1, the limit

\[
\xi=\lim_{n\to\infty}j_n\lambda^{-n},\qquad
f_n=\xi\lambda^n-j_n
   =\sum_{h\ge0}\frac{e_{n+h}q^h}{p^{h+1}}
\]

exists. Nonzero e values alternate in sign. There are infinitely many: an
eventually zero tail would force a nonzero integer j to be divisible by q^h
for every h. Starting from the first nonzero digit in the tail, the strict
alternating-series estimate proves

\[
0<\delta_n f_n<1/p.
\]

Hence xi>=1-1/p>0, and j_n is the nearest integer to xi*lambda^n.

Conversely suppose xi>0 and ||xi*lambda^n||<1/p for every n. Let g_n
be its unique nearest integer and f_n the signed error. Then

\[
d_n=qg_{n+1}-pg_n=pf_n-qf_{n+1}\in\{-1,0,1\},
\]

because its absolute value is less than 1+q/p<2. No f_n vanishes: if one
did, |d_n|<q/p<1 would force d_n=f_(n+1)=0, and repetition would require
a nonzero integer g_n to be divisible by all powers of q. No g_n vanishes
either: xi*lambda^n<1/p would imply xi*lambda^(n+1)<1/q<1/2, and the
hypothesis then iterates this conclusion, contradicting unbounded positive
xi*lambda^n. Thus g_n>=1.

If d_n=1, the error bound implies f_(n+1)<0 and
f_n>(1-q/p)/p>0; d_n=-1 reverses the signs. If d_n=0, the sign is
unchanged. Put delta_n=sign(f_n), s_n=|d_n|. These are exactly the
signed recurrence above. Therefore sigma_n=256g_n+delta_n is an infinite
positive M orbit. This proves both directions over all invariant classes.
The forward implication from the class-213 subset needs no class transfer;
no converse from class 213 to all classes is supplied.

## Every finite switch code has positive native lifts

Fix m switches and an initial delta. Compose the recurrence:

\[
q^m j_m=p^m j_0+C,\qquad
C=\sum_{i=0}^{m-1}p^{m-1-i}q^i\delta_i s_i.
\]

Since p is coprime to q, this fixes one j_0 residue modulo q^m.
Reducing the final identity modulo q^i verifies each earlier integrality
condition. The additional class condition
256j_0+delta_0=213 modulo 230 is one condition modulo 115, which is
coprime to q. The Chinese remainder theorem gives arbitrarily large positive
j_0, and all intermediate j_i are positive for sufficiently large lifts.
The corresponding sigmas and v values are integral and native. This proves
finite realizability in the actual GE class, without giving one positive
integer that realizes a prescribed infinite code.

The scaled errors a_n=p|f_n| have inverse relations

\[
h_0(y)=\theta y,\qquad h_1(y)=1-\theta y.
\]

Both take (0,1) into (0,1). Their closed images are [0,128/243] and
[115/243,1]. Every finite switch word is realized in the interior by
composing inverses from an all-switch tail, whose fixed value is 243/371.
Every infinite word has a closed-interval realization by nested compact
images. Thus the folded relation has the full binary language, with 2^m
length-m words, not an entropy restriction on native integer survivors.

For a concrete finite witness, sigma_0=91091890802491393,
v_0=396051699141266, x_0=14257861169085607 has switches 010111,
states +,+,-,-,+,-,+ and native blocks B B A A B A B. The windows
010 and 111 have common interior 1 and start in opposite states. Its exact
literal trajectory refutes a proposed local ban on that pair. A periodic
real continuation of 010111 has initial scaled error
746630711424/1752113787683. That real continuation and this finite positive
integer lift are different objects; neither gives an infinite positive lift.

## Signed repetition and complexity

Suppose an unsigned length-m switch word occurs at positions i<k. Set
epsilon=delta_k*delta_i. Its signed digits at k are epsilon times those at
i, so subtraction of their affine identities gives

\[
q^m(j_{k+m}-\epsilon j_{i+m})
 =p^m(j_k-\epsilon j_i).
\]

Coprimality gives q^m dividing j_k-epsilon*j_i. The j sequence is strictly
increasing: j_(n+1)-j_n>=((p-q)j_n-1)/q>0. The divisible integer is
therefore positive for either sign; opposite states give a sum, not a zero
cancellation. Iterating j_(n+1)<=lambda*j_n+1/q gives

\[
q^m\le j_k-\epsilon j_i
 <2\left(j_0+\frac1{p-q}\right)\lambda^k.
\]

Let P(s,m) be the number of length-m factors in the infinite unsigned
switch word, and kappa=log(q)/log(lambda). If P(s,m)<=m*(kappa-eta)
for arbitrarily large m and some eta>0, among the first P(s,m)+1 windows
there is a repetition with k<=P(s,m). The last inequality would force

\[
\eta m\log\lambda<\log\left(2(j_0+1/115)\right),
\]

impossible as m grows. Hence liminf P(s,m)/m>=kappa. This is a lower
complexity bound; no upper bound excluding such an integer orbit is proved.

The evidence checks all 1020 finite lifts of lengths 1 through 8 with both
initial signs, the explicit witness, and 851 same-state and 864 opposite-state
repetition identities. It does not replace the quantified arguments above.
