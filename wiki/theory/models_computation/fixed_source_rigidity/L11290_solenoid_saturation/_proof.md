---
name: theory/models_computation/fixed_source_rigidity/L11290_solenoid_saturation/_proof
title: "L11290: proof"
desc: "The exact dyadic solenoid graph retains the ordinary-integer leaf, while adjoining the second multiplication by unweighted saturation fills the entire solenoid."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:00:00Z
---

# L11290: proof

***

Let

    S_2=(R x Q_2)/diagonal Z[1/2],
    R(e)=-(c/p) sum e_j(q/p)^j  (real sum),
    V(e)=-(c/p) sum e_j(q/p)^j  (2-adic sum),
    K_q={V(e):e in {0,1}^N}.

The graph X of [(R(e),V(e))] is compact. Its coding is injective except
for 0^infinity and 1^infinity, which both represent zero. Two representatives
in [-1,0] x Z_2 differing by a diagonal element differ by an integer; a
nonzero such real difference is possible only at the two endpoints.
The q-adic digit coding is injective.

Multiplication L=p/q sends X onto X, because

    (p/q)(R(e),V(e))+(c e0/q,c e0/q)
      =(R(shift e),V(shift e)),

and the correction is diagonal in Z[1/2]. The coding gives the binary shift up to endpoint identification.


Let L_real be the image of R x {0}. Then

    X intersects L_real away from zero
      iff K_q contains an integer other than 0,-1.              (I)

Indeed V(e) must lie in Z[1/2] intersect Z_2=Z. For a positive integer
source the real-leaf representative is (-theta,0). This is an exact
reformulation, not an exclusion; native cosets are extra restrictions.

## Separate invariance is false

Single multiplication p/q does not supply separate p- and q-invariance.
Finite-word diagonal rational points give these counterexamples, after
the unique integer translate into (-1,0]:

| p/q | multiplier | code | translated image | forbidden residue mod q |
| --- | --- | --- | --- | --- |
| 9/8 | p | 0110... | -55/81 | 1 |
| 9/8 | q | 110... | -55/81 | 1 |
| 243/128 | p | 010... | -140/243 | 60 |
| 243/128 | q | 10... | -140/243 | 60 |
| 2187/2048 | p | 010... | -362/2187 | 130 |
| 2187/2048 | q | 10... | -362/2187 | 130 |

Each residue is outside {0,-1}, so the image is not on the graph. The
integer translate is essential: testing an untranslated q-adic point alone
would not test solenoid membership.

L_real is dense and not closed. An orbit closure or invariant-measure
limit need not preserve this ordinary-source condition. Entropy of the
whole graph also does not supply positive entropy for a measure generated
by one hypothetical integer orbit. Those missing inputs were not proved.

## Multiplicative saturation fills the space

Set Y=closure(union_(j in Z) q^j X). It is p- and q-invariant, since
(p/q)X=X. At all three native ratios, however,

    Y=S_2,                                                      (S2)

without assuming any ordinary survivor.

Proof: write p=3^b,q=2^a with a=3,7,11. The code with a single 1 at
position k-1 gives the diagonal rational -c q^(k-1)/p^k. Its q-multiples,
after integer translation, include -m/p^k for every m in a fixed pair
of nonempty unit classes modulo h=3^(1+v3(a)).

To see this, 2 has order 2*3^(N-1) modulo 3^N. Induction on
v3(4^(3^t)-1)=t+1 follows from the binomial expansion. Thus 2^a generates
exactly the units congruent to +/-1 modulo h: index 3 for a=3, index 1
for a=7 or 11. Multiplication by c q^(k-1) changes only the fixed classes.


Given (r,z) in (-1,0) x Z_2, tolerance eta>0 and precision 2^ell, require

    m in one available unit class mod h,
    m=-p^k z mod 2^ell.

CRT gives a progression of spacing h*2^ell. For large k it meets the
interval of length 2 eta p^k centered at -r p^k inside (0,p^k).
Then -m/p^k approximates r in R and z in Q_2. These points are dense in
a fundamental domain, proving (S2).

Thus a two-multiplication theorem applied to this saturation loses the
binary restriction before any positive integer is considered.

The unweighted saturation does not carry the restriction in (I). A further repair must preserve the bounded real
band and the actual integer lift quantitatively when introducing the
second action. No such invariant object or height estimate was built.
This does not rule out all source-sensitive dynamical approaches.
