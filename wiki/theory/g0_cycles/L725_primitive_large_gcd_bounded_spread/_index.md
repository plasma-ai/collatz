---
name: theory/g0_cycles/L725_primitive_large_gcd_bounded_spread
desc: |
  Primitive positive rational words with normalized coefficient spread 1,
  almost full original gcd, and a subexponential rational denominator.
  Every nonparallel relation modulo that gcd has at least quadratic
  determinant cost.
tags: []
sources: []
id: L725
statement: |
  For each integer n >= 8, put p=n, q=n+1, d=2pq, K=3d, A=5d.
  For 0 <= j < d let b_j=1 if either j is even and p divides j/2,
  or j is odd and q divides (j-1)/2; otherwise let b_j=0. Set b_d=b_0.
  Concatenate the d blocks (2,1,2+b_{j+1}-b_j) to form w=(e_i)_{i<K}.
  Put E_i=sum_{j<i} e_j, rho=sum_{i<K} 2^{E_i}3^{K-1-i},
  Delta=2^A-3^K, g=gcd(Delta,rho), and q_w=Delta/g.
  This word is primitive, all its letters are positive, K<A<2K,
  Delta>0, and 29/10<rho/Delta<3. In particular q_w>1.
  For c_i=E_i+floor(A(K-1-i)/K)-min_{j<K}
  (E_j+floor(A(K-1-j)/K)), one has {c_i:i<K}={0,1}.
  Also 2^A/Delta<2,
  log2(g)>A-10(2n+1)-1, and
  log2(q_w)<10(2n+1)-log2(295).
  For every u,v in Z and sigma in {1,-1}, if
  2^u 3^v = sigma modulo this original g and tau=|Av+Ku|>0,
  then tau>(A-10(2n+1)-1)^2/18.
  Negative powers are interpreted in the unit group modulo g.
status: proved
tier: 0
lean: Collatz.L725.claim
depends_on: []
created: 2026-10-20T19:32:10Z
updated: 2026-11-25T14:43:37Z
---

# theory/g0_cycles/L725_primitive_large_gcd_bounded_spread

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/_proof|_proof]]: Proof composition for the two-period decorated words, retaining the
original gcd and the sign cost in every nonparallel unit relation.

[[theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/evidence/_index|evidence/]]: Dispatcher to exact checks of the decorated words, their original
numerators and gcds, primitivity, spread, and rational denominator.

***

## Statement

For each integer \(n\ge8\), put
\[
 p=n,\qquad q=n+1,\qquad d=2pq,\qquad K=3d,\qquad A=5d.
\]
Define a cyclic binary word of length \(d\) by
\[
 b_j=
 \begin{cases}
  1,&j\text{ even and }p\mid j/2,\\
  1,&j\text{ odd and }q\mid(j-1)/2,\\
  0,&\text{otherwise},
 \end{cases}
 \qquad b_d=b_0=1.
\]
Concatenate the blocks \((2,1,2+b_{j+1}-b_j)\), in order, to form
\(w=(e_0,\ldots,e_{K-1})\). Set
\[
 E_i=\sum_{j<i}e_j,\quad
 \rho=\sum_{i<K}2^{E_i}3^{K-1-i},\quad
 \Delta=2^A-3^K,\quad
 g=\gcd(\Delta,\rho),\quad q_w=\Delta/g.
\]

The word is primitive, has positive letters, and satisfies
\[
 K<A<2K,\qquad \Delta>0,\qquad
 \frac{29}{10}<\frac{\rho}{\Delta}<3,\qquad
 \frac{2^A}{\Delta}<2.
\]
For the normalized coefficient exponents
\[
 c_i=E_i+\left\lfloor\frac{A(K-1-i)}K\right\rfloor
       -\min_{j<K}\left(E_j+\left\lfloor\frac{A(K-1-j)}K\right\rfloor\right)
\]
one has \(\{c_i:i<K\}=\{0,1\}\). Nevertheless
\[
 \log_2g>A-10(2n+1)-1,\qquad
 0<\log_2q_w<10(2n+1)-\log_2 295.
\]
Every relation
\[
 2^u3^v=\sigma\pmod g,\qquad
 u,v\in\mathbb Z,\quad \sigma\in\{1,-1\},\quad
 \tau=|Av+Ku|>0
\]
at this original modulus satisfies
\[
                \tau>\frac{(A-10(2n+1)-1)^2}{18}.
\]
The units 2 and 3 make the negative powers well-defined.

**Standing and dependencies.** Proved at tier 0 by Plasma AI, with an
elementary author-recorded proof and exact finite controls; no external
theorem is used. The declaration named in the `lean:` field,
`Collatz.L725.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, and no other independent verification record
is retained, so the card stays author-recorded (tier 0).
The construction and the group-size argument are proved in the linked
derivation; they do not assume the existence or nonexistence of an integral
Collatz cycle.

**Proof and significance.** [_proof.md](_proof.md) specifies the proof
composition and its canonical derivation. Since \(A=10n(n+1)\), these
words have \(\log_2g=A-O(\sqrt A)\) and
\(\log_2q_w=O(\sqrt A)\), with the displayed constants.
Thus a subquadratic exponent determinant cannot follow uniformly from
primitivity, positivity, coefficient spread 1, and a subexponential
rational denominator. The exact condition \(q_w=1\) is absent: every word
here is nonintegral. This is a control for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/_index|whole-conductor
estimate]], not a counterexample to its integral domain or a solution of
L526.

**How to verify.** Read the linked proof and run from this claim directory:

    uv run --no-sync python evidence/main.py

The dispatcher runs the canonical ideal-relation evidence and preserves
its failure status. The finite samples check the exact formulas and
boundary controls; the universal statement rests on the proof.

## Roadmap

No gap remains in this author-recorded counterfamily statement.
The effective relation on the original integral complement is not an
intermediate target. On an integral word it is a property of the cell, and
the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/post_mortem|post-mortem
of the order-carrier route's relation plan]] retires it as a link:
constructing it there is the exclusion itself. This family supplies no
exclusion from that complement.
