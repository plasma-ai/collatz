---
name: theory/g2_divergence/L885_signed_lift_parent_continuation/_proof
desc: |
  Exact Wronskians turn following parents into 2-adic criteria and
  positive parent predecessors into 3-adic criteria on the same signed
  lift, at every repetition count.
tags: []
sources: []
created: 2026-10-21T02:00:28Z
updated: 2026-10-21T02:00:28Z
---

# theory/g2_divergence/L885_signed_lift_parent_continuation/_proof

This is Plasma AI's author-recorded proof of L885. The Wronskians
consume L884 at tier 0. The orbit remains the actual positive shortcut
orbit throughout; a rational 2-adic periodic word is used only for the
explicit finite-prefix comparison at the end.

Let u=(A_u,K_u) and v=(A_v,K_v) be positive unimodular parents,
A_u K_v-A_v K_u=-1, with A_i>=K_i>=1. Let w=w(u+v) be
the lower mechanical binary word, formed by expanding each exponent
letter e_i as 1 followed by e_i-1 zeros. Write delta,delta_u,delta_v
for the signed conductors, and c,c_u,c_v for the carries. Thus
w=w(u)w(v), A=A_u+A_v and K=K_u+K_v.

Suppose a positive integer x has actual prefix w^r, r>=1, and

\[
 y={\delta x-c\over2^{rA}}\ne0,\qquad X=T^{rA}(x).
 \tag{1}
\]

The exact endpoint identity is delta X-c=3^(rK)y. Put d=v_2(y).
Then the next block of the actual orbit obeys the two equivalences

\[
 \begin{aligned}
 X\text{ begins with }w(u)&\quad\Longleftrightarrow\quad d\ge A_u,\\
 X\text{ begins with }w(v)&\quad\Longleftrightarrow\quad d=A_v-1.
 \end{aligned}
 \tag{2}
\]

This statement uses the same actual endpoint and the same signed
integer lift. It makes no choice of a congruent lift or a new anchor.

To prove it, the exact Wronskian identities underlying UW/UT are

\[
 c_u\delta-c\delta_u=2^{A-1}3^{K_u-1},\qquad
 c\delta_v-c_v\delta=2^{A_v-1}3^{K-1}.
 \tag{3}
\]

They follow from the exact Wronskian and concatenation identities
proved in [[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_proof|L884]].
Consequently

\[
 \begin{aligned}
 \delta(\delta_u X-c_u)
   &=\delta_u3^{rK}y-2^{A-1}3^{K_u-1},\\
 \delta(\delta_v X-c_v)
   &=\delta_v3^{rK}y+2^{A_v-1}3^{K-1}.
 \end{aligned}
 \tag{4}
\]

All three conductors are odd. Since A-1>=A_u, the first expression
is divisible by 2^(A_u) exactly when y is. The second is divisible
by 2^(A_v) exactly when y has valuation A_v-1: its other
summand is 2^(A_v-1) times an odd integer. The actual-prefix
criterion 2^(A_i) divides delta_i X-c_i then proves (2), including
the binary branch guards. That criterion is proved directly below.

In particular, if either parent really occurs next, then

\[
 |y|\ge2^{\min(A_u,A_v-1)}.
 \tag{5}
\]

Along Farey brackets of log_2(3), both parent lengths tend to infinity
with K, by the parent-growth bounds proved in L884.
Thus (5) conflicts with any one event-independent bound |y|<=C on
a common cofinal family of such continued events, at arbitrary r.
This is a sufficient pointwise substitute for the floor part of that
restricted joint; it does not establish an all-address window minimum.
No Div, H2 or NT hypothesis is needed for the local calculation.
Those hypotheses remain necessary inputs to any proposed theorem
forcing the required events on one fixed orbit.

The endpoint also has an exact local comparison with the periodic word.
The parity conjugacy for the shortcut map preserves the first length-N
binary residues: two 2-adic starts have the same N parity bits exactly
when their difference is divisible by 2^N. This follows inductively,
because an equal branch sends a difference to an odd multiple of half
that difference. The rational 2-adic start c/delta has parity word
w repeated forever. Since X-c/delta=3^(rK)y/delta, the endpoint
matches that periodic word for exactly d bits and differs at the next
one. An exit sharing more than d initial bits cannot be appended.


For completeness, the actual-prefix criterion used above holds for
any binary word v with length B>=1, weight Q, carry c_v and odd
conductor delta_v=2^B-3^Q. Its affine iterate is
(3^Q X+c_v)/2^B. Divisibility of delta_v X-c_v by 2^B
is equivalent to integrality of that iterate. Reducing its numerator
modulo each prefix power of two gives the integrality of every prefix;
then induction forces its prescribed parity branches. Repetition gives
2^(rA) divides delta x-c, and expansion of the affine iterate gives
delta T^(rA)(x)-c=3^(rK)y. This establishes the used criterion
without an assumed orbit inventory.

## Positive predecessors and the other prime

Let P_i(x) mean that some positive integer n_i has actual prefix
w_i and T^(A_i)(n_i)=x. The only possible start for this word is

\[
 n_i={2^{A_i}x-c_i\over3^{K_i}}.
 \tag{6}
\]

It is positive exactly when 2^(A_i)x>c_i. If it is an integer,
the equality 3^(K_i)n_i+c_i=2^(A_i)x and the actual-prefix
criterion just proved force all the desired branch guards. Thus
positivity and this divisibility are both necessary and sufficient.

Multiplying the numerator of (6) by delta and using
delta x=c+2^(rA)y, the Wronskians (3) give

\[
 \begin{aligned}
 \delta(2^{A_u}x-c_u)
  &=2^{A_u+rA}y+3^{K_u}c-2^{A-1}3^{K_u-1},\\
 \delta(2^{A_v}x-c_v)
  &=2^{A_v+rA}y+3^{K_v}c+2^{A_v-1}3^{K-1}.
 \end{aligned}
 \tag{7}
\]

Delta is prime to 3. The first numerator is divisible by 3^(K_u)
exactly when

\[
 y\equiv2^{A_v-1-rA}3^{K_u-1}\pmod{3^{K_u}}.
 \tag{8}
\]

This residue has 3-adic valuation exactly K_u-1. In the second
line K-1>=K_v, so its divisibility is equivalent to 3^(K_v)
dividing y. All powers of two canceled here are units modulo a power
of 3; no nonunit finite-ring division occurs. Together with the
positivity condition, these are the two asserted predecessor criteria.
In particular, their respective size bounds are 3^(K_u-1) and
3^(K_v).

Both K_u and K_v tend to infinity on the near-critical brackets,
by L884's parent-growth argument. Combining these predecessor bounds
with (5), any of the four parent contexts gives

\[
 |y|\ge\min\{2^{A_u},2^{A_v-1},3^{K_u-1},3^{K_v}\}
       \longrightarrow\infty.
 \tag{9}
\]

No orbit-dependent choice of sign or a new modular representative was
made. These are criteria for a positive predecessor to exist. An actual
preceding block on one fixed orbit meets them, but existence alone says
nothing about which of the possible predecessors is that orbit's past.
