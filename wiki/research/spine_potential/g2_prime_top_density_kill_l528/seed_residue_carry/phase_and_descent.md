---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/phase_and_descent
title: Endpoint phase, tail minima and inverse descent
desc: Summable real forcing leaves the arithmetic endpoint phase intact; complete controls obstruct local seed descent and count-only shallow-return arguments.
tags: []
sources: []
created: 2026-10-27T17:11:09Z
updated: 2026-10-27T18:49:58Z
---

# Endpoint phase, tail minima and inverse descent

***

All statements below are author-recorded. They locate the remaining input in
the [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/_index|L528 seed-residue sketch]],
without claiming an exclusion of an actual divergent H2 orbit.

## Real forcing and its correct remainder

For one positive divergent source n, write x_L=P_L(n+S_L), with
P_L=3^(o_L)/2^L. The
[[theory/g2_divergence/L4706_drop_charged_occupancy/_index|drop-charged occupancy theorem]]
gives S_infinity<infinity, P_L tending to infinity, and

$$x_L=\sigma P_L-\tau_L,\quad \sigma=n+S_\infty,\quad
\tau_L=x_L\left(\prod_{\substack{i\ge L\\x_i\text{ odd}}}
\left(1+\frac1{3x_i}\right)-1\right)=o(x_L).$$

Let mu_L=min_(t>=L)x_t. It tends to infinity. Summing the occupancy bound
over shells above mu_L yields

$$\tau_L\le Cx_L\mu_L^{-1/50}(1+\log\mu_L)$$

for large L. A bound in current height alone needs an extra comparison:
mu_L>=c*x_L gives tau_L<=C' x_L^(49/50)(1+log x_L), while
mu_L>=c*x_L^theta gives exponent 1-theta/50. Last-exit ladder entries
supply the former comparison. General shallow pd times have no proved
comparison of this kind.

## The modular endpoint origin is a different quantity

For a finite word containing an odd bit, let q=2^h, p=3^o and B be its
affine numerator. Its least positive seed residue r satisfies 0<r<q, and
all positive integral endpoints are

$$y_0+pj,\quad j\ge0,\qquad y_0=(pr+B)/q.$$

On an actual window starting at x_t,

$$y_0=x_{t+h}-p\lfloor x_t/q\rfloor,\qquad
y_0/p=r/q+B/(pq).$$

For an original prefix with q>n, r=n and y0=x_h exactly. Therefore the
real remainder tau_h=o(x_h) cannot replace y0 or bound it by a fixed
multiple. Even a power saving for tau does not remove the integer phase
in the [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/return_words|inverse-word endpoint count]].

The formal tape (110)^infinity gives a direct control. At k blocks,
p=9^k, q=8^k, B=5(p-q), r=q-5 and y0=p-5. It has H2 of depth two,
P tending to infinity, S_infinity=5 and real remainder tau=5 at block
heads. Its 2-adic seed is -5, so it is not a positive integral divergent
orbit. The same word is the positive 3x-1 cycle 5,7,10.

## Source bits and the actual inverse basin

At fixed n the least residues equal n once 2^L>n. All their bits are then
constant. The seed of a shifted suffix is instead x_k, and its bit count
is not monotone: complete globally pd source-27 anchors are
(t,x_t,depth,popcount)=(5,71,3,4),(6,107,2,5),(7,161,1,3).

For any positive ancestor u of y at distance at most h,

$$u+1\ge(2/3)^h(y+1),$$

because T(x)+1<=(3/2)(x+1). Thus a bounded h cannot reach below a
fixed n from cofinally unbounded y. Also, preserving the first ell parity
bits with 2^ell>n precludes a smaller positive source, since it must be
congruent to n modulo 2^ell. A descent repair must change early source
bits and allow an unbounded backward reach.

The actual basin minimum m(y)=min{u>=1:T^h(u)=y for some h>=0} is
well-defined and m(T(y))<=m(y). If n is minimal among divergent H2_V
sources, then m(x_t)=n for every t: each ancestor shares that divergent
H2_V tail. Strict descent at some cofinal shallow anchor is therefore the
open requirement. For a proposed inverse word it requires both

$$0<2^h x_k-B<3^o n,\qquad 2^h x_k=B\pmod{3^o}.$$

Neither condition is supplied by the local depth bound. Complete histories
of all sources below 27 have maxima at most 80. Hence a high shallow anchor
on source 27 has no positive ancestor below 27, even at arbitrary inverse
depth. This refutes pointwise descent, not the eventual divergent assertion.

## Shallow returns with and without a later drop

For x_k in [2^m,2^(m+1)), fix 0<eta<1 and let lambda(Y) be the last time
below Y=2^((1-eta)m), or -1 if none. Either k>lambda(Y), giving a lower
bound Y for every future state, or some strictly later state is below Y
and hence below x_k^(1-eta). Along cofinal anchors one branch occurs
infinitely often. The drop case has no bound on arrival time, so the bounded
charging multiplicity in L4706 cannot simply be reused.

The complete family n=(4^N-1)/3 has a depth-one globally pd start and
future minimum 1. It refutes a pointwise current-height comparison.
Numerical sparsity alone does not repair it. In the one-bank formal
[[theory/g2_divergence/L4901_formal_tail_minimum_transfer_failures/_index|L4901 construction]],
the stage-start values obey

$$4(4/3)^j\le z_j\le4(19/6)^j,$$

all intermediate values are at least z_j, and stage lengths are O(j).
Thus its real visit count below Y is O((log Y)^2) and reciprocals are
summable. Its first shallow plateau anchor satisfies
z_anchor >= (3/2)^(j+8)z_j/2, whereas its later minimum is at most
z_(j+1)<=(19/6)z_j. Since log_2(19/6)<49log_2(3/2), these bounds
give future_minimum < x_anchor^(49/50) eventually. The construction
has no ordinary positive source. It shows that occupancy and real growth
alone do not exclude the drop branch; the original integral seed remains
essential.

## Remaining implication

The real-convergence and good-window synchronization inputs are supplied
on actual divergent positive orbits. The arithmetic endpoint phase, a
cofinal strict basin descent, and useful primitive-image directions are
not supplied by those facts. No local or density inference above closes
that gap. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/paid_support|fully paid support construction]]
retains the modular phase rather than replacing it by the real remainder.

## Cycle centers retain the same real and binary gap

For a signed block q*y=p*x+b*B, set D=p-q and c=-b*B/D when
D is nonzero. Direct subtraction gives
D*x+b*B=q*(y-x), D*y+b*B=p*(y-x), and
y-c=(p/q)*(x-c). At an adjacent-block junction the shared state is
the least nonnegative CRT representative of c_left modulo p_left and
c_right modulo q_right, plus k*p_left*q_right. This box has length
p_left*q_right, not 2^(h_left+h_right); k<0 exactly when the state
is negative. The identities themselves do not use present domination.

For a periodic supercritical tape the signed 2-adic expansion equals
the cycle center c; its unsigned positive forcing sum is -c/b.
The ternary (110)^infinity control has these values -5 and 5.
It is not a positive divergent orbit.

At original-prefix cuts of a hypothetical divergent positive ternary
orbit, c_t tends to -S_infinity in R and to n in Z_2. With signed
prefix deposit B_t, p=a^o, q=2^t and next bit v, direct subtraction is

$$c_{t+1}-c_t=
 \frac{q((a^v-2)B_t-bv(p-q))}{(p-q)(a^vp-2q)}.$$

Once P_t=p/q tends to infinity and B_t/p is bounded, this is
O(1/P_t). The actual reciprocal summability supplied by L4706, together
with x_t/P_t tending to n+S_infinity, makes its absolute sum finite.
Finite real variation neither identifies a real limit with a 2-adic
limit nor proves that the real limit is algebraic. The conditional
calculation works for the quinary map if those convergence hypotheses
are separately assumed. It supplies no new L528 implication.
