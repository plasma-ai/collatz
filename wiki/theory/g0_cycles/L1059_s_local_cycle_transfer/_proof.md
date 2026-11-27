---
name: theory/g0_cycles/L1059_s_local_cycle_transfer/_proof
desc: "Localization criterion, exact repair of the forcing -17, and rational-word counterexamples to a universal block merge."
tags: []
sources: []
created: 2026-10-24T18:42:40Z
updated: 2026-10-24T18:42:40Z
---

# theory/g0_cycles/L1059_s_local_cycle_transfer/_proof

***

## Algebra and its domain

For a positive exponent word $w=(e_0,\ldots,e_{K-1})$, put
$E_j=\sum_{i<j}e_i$, $A=E_K$ and

$$
\rho(w)=\sum_{j<K}3^{K-1-j}2^{E_j},\qquad
\Delta=2^A-3^K,\qquad x=\rho(w)/\Delta.
$$

Every rotation satisfies $2^{e_j}x_{j+1}=3x_j+1$. With
$S=\mathbb Z[1/6]$, this puts each $x_j$ in $S+Sx$. A block
$(k,\ell)$ denotes the letters $(1^{k-1},\ell+1)$, and its
quotient $a_i=(x_{s_i}+1)/2^{k_i}$ belongs to the same module.
The reduced denominator $q$ of $x$ is coprime to 6.

For any reduced $r/q$, Bezout gives integers $s,t$ with
$sr+tq=1$, hence $sx+t=1/q$. Both inclusions in

$$
S+Sx=q^{-1}S,\qquad S[x]=S[1/q]=\mathbb Z[1/(6q)]
$$

now follow directly. Unique prime factorization shows that a reduced
target denominator $q'$ coprime to 6 is allowed in the module exactly
when $q'\mid q$, and in the ring exactly when every prime dividing
$q'$ divides $q$. Composing polynomial operations does not enlarge this
ring.

This is a pointwise criterion on rational values. It says nothing about
conditional division by other primes on integral inputs, rounding,
branches that exclude the given rational input, or arbitrary integer-only
operations. A counterword with $q>1$ cannot refute a rule required only
when $q=1$. Nor does transfer to the trivial cycle by itself contradict
anything: the constant expression $x'=1$ is always available.

## The three-block forcing correction

For $(2,1),(2,1),(2,2)$ the word is $(1,2,1,2,1,3)$,
$\Delta=295$, $\rho=1085$, $x=217/59$, and

$$
(a_0,a_1,a_2)=(69,85,103)/59.
$$

The exact block equations are

$$
9a_0-8a_1=-1,\quad 9a_1-8a_2=-1,\quad
9a_2-16a_0=-3.
$$

Eliminating $a_1$ gives $81a_0-64a_2=-17$. This forcing is
not $1-2^\ell$, since 18 is not a power of two. Set

$$
a'_0=\frac32(a_0-1),\qquad a'_2=6a_2-9.
$$

The eliminated equation and the third equation give, respectively,

$$
81a'_0-16a'_2=-3,\qquad 9a'_2-64a'_0=-3.
$$

These are precisely the block equations for $(4,2),(2,2)$.
The total $(K,A)=(6,10)$ and the full conductor are unchanged;
the number of blocks decreases from three to two. The unique rational
solution is $(a'_0,a'_2)=(15,87)/59$, with
$x'=16a'_0-1=181/59=6x-19>0$.

The transformation also respects the conditional integer lift. If the
original orbit were integral, its block quotients would be odd integers.
Thus $a'_0,a'_2$ would be integers. The target equations modulo 2
make both odd. Writing $x'_0=16a'_0-1$ and
$x'_1=4a'_2-1$, they give
$3^4a'_0-1=4x'_1$ and $3^2a'_2-1=4x'_0$.
Within a block the intermediate values are
$3^j2^{k-j}a'-1$ for $0\le j<k$, all odd; the final
division has exactly the specified valuation because the next $x'$ is
odd. Positivity follows also from the unique positive rational solution
of the target word. These equations retain the inverse congruences:
the full admissible word, not just two integral transformed coordinates,
is reconstructed. The input is actually nonintegral; this calculation
establishes a correction for the named test, not a uniform surgery.

## Exact failures of universal polynomial block reduction

The proposed extension
$(2,1),(2,1),(k,\ell)\mapsto(4,2),(k,\ell)$ fails at
$(k,\ell)=(1,3)$. Its common conductor is $781=11\cdot71$.
The input has reduced denominator 71 and the proposed target 781.
The ring criterion therefore rules out every polynomial $S$-expression
for that target value, not just the displayed affine correction.

A smaller-block obstruction is given by $(1,1),(7,4)$, whose
word is $(2,1,1,1,1,1,1,5)$, with $(K,A)=(8,13)$ and
$\Delta=1631=7\cdot233$. It is primitive, every rotation is
greater than 5, and its reduced denominator is 233. The only one-block
word with these totals, up to rotation, is $(8,5)$; its reduced
denominator is 1631. Rotation does not change the reduced denominator,
by the rotation identity and coprimality to 6. Thus no fewer-block target
with these totals admits a polynomial $S$-transfer.

The finite cell $(K,A)=(9,15)$ supplies a three-block version.
Here $\Delta=13085=5\cdot2617$. Enumerating all positive
compositions and selecting the least cyclic rotation gives exactly
21 necklaces with at most two blocks; all have reduced denominator
13085. Exactly ten three-block necklaces have denominator 2617.
Each is primitive and all its rotations exceed one. One is
$(1,1,2,1,1,4,1,1,3)$, whose minimum exceeds $61/20$.
The missing factor 5 rules out polynomial transfer to every shorter-block
target in that cell. The entry point checks the complete finite list;
this census is not a statement about arbitrary cells or integer inputs.

## Controls and consequence

The negative $3x+1$ cycles through $-1,-5,-17$ have negative
conductor. Changing the sign gives the positive $3x-1$ controls
through 5 and 17, with the same negative conductor. In particular the
$-17$ cycle has word $(1,1,1,2,1,1,4)$, conductor $-139$ and
denominator 1, whereas the one-block word with its totals has denominator
139. A sign-blind all-word block descent would already fail there.
This negative cycle is distinct from the positive-word elimination
forcing $-17$ above.

For $5x+1$, the words $(1,1,5)$ and $(1,3,3)$ have conductor
3 and integer starts 13 and 17. The abstract localization criterion
still holds for reduced denominators prime to 6; it supplies no size
contradiction. Exclusion arguments using the multiplier-three numerator
do not apply to those controls.

The obstruction identifies a false stronger rule on all rational words.
An integer-only admissible descent, with a proved decrease and exclusion
of nontrivial lifts, remains open. No conclusion about L526 follows from
these counterwords alone.
