---
name: theory/g0_cycles/L2440_two_state_return_fold/_proof
desc: "Six exact affine intertwiners, phase cancellation, integer transfer, exit descent and the complete fixed-map comparison."
tags: []
sources: []
created: 2026-10-27T12:07:03Z
updated: 2026-10-27T12:07:03Z
---

# theory/g0_cycles/L2440_two_state_return_fold/_proof

This proves the precise restricted statement of
[[theory/g0_cycles/L2440_two_state_return_fold/_index|L2440]]. An exponent
word is a finite sequence of positive integers. Its odd length, total
exponent and number of exits are denoted by k(w), a(w) and e(w).

## Exact word maps

For w=(a_0,...,a_(k-1)), set

    N(w)=sum_(0<=j<k) 3^(k-1-j) 2^(a_0+...+a_(j-1)),
    D(w)=2^a(w)-3^k(w),
    T_w(x)=(3^k(w) x+N(w))/2^a(w).

The order is chronological, so T_(uv)=T_v composed with T_u. A cyclic
word of positive conductor D has fixed point N(w)/D and positive odd
rational states with denominator prime to six. If one state is an
integer, every rotated state is an odd integer: rotation sends N to
(3N+D)/2^a_0, and D is coprime to two. Positivity follows from the
positive word numerators. Thus the displayed exponents are exact
valuations, rather than merely formal branch labels.

Define

    H_0(x)=(79x-115)/54,       H_1(x)=(79x-85)/96.

The complete source grammar has U,V loops at both states, J:0->1,
and Z:1->0, with the four source words on the claim card. Its six
target words are as follows.

| Source | From | To | Target word | Exit decrease |
| --- | --- | --- | --- | --- |
| U | 0 | 0 | (1,3,1,1,2) | 1 |
| V | 0 | 0 | (1,3,1,2,1,1,2) | 1 |
| U | 1 | 1 | (1,1,2,1,3) | 1 |
| V | 1 | 1 | (1,2,1,1,2,1,3) | 1 |
| J | 0 | 1 | (2,2,1,2,1,2,1,1,1,1,3,3) | 0 |
| Z | 1 | 0 | (1,1,3,1,1,1,3,1) | 4 |

For every row w:s->t with target c, direct substitution gives

    T_c composed with H_s = H_t composed with T_w.             (1)

For an explicit way to check both coefficients, write H_s(x)=u_s x+v_s.
Then (1) is exactly

    u_t/u_s = 3^(k(c)-k(w)) 2^(a(w)-a(c)),
    N(c) = 2^a(c) v_t-3^k(c) v_s+3^(k(c)-k(w)) u_s N(w).      (2)

The four background rows preserve k and a separately. At J they
increase by 2 and 4; at Z they decrease by 2 and 4. Indeed
u_1/u_0=9/16. The executable evidence checks (1) by composing affine
maps and also checks the two scalar identities (2). Every target
letter in the table is positive.

These are identities in the free input x. No separately legal path is
spliced to a different successor, and no empirical stability under
padding is a premise. In particular every copy of U or V can be
inserted at its state without changing either incident relation.

All letters of both source and target atoms remain in the construction.
If an intermediate comparison is needed, compose a target prefix with
H_s and then the inverse of a source prefix. This gives its exact affine
relation between those two intermediate vertices, with denominators
supported on two and three. Expanding the two prefixes recovers every
incident source and target equation. No interior vertex or carry is
identified with another one.

## Closure and ordinary integrality

Take a nonempty closed walk and concatenate its source and target
labels into w and c. A closed walk uses J and Z equally often; call
that number r. Hence the local length changes cancel, giving
k(c)=k(w)=K and a(c)=a(w)=A. Composing (1) gives

    T_c composed with H_s = H_s composed with T_w.             (3)

At the source fixed point x=N(w)/D, equation (3) says that
y=H_s(x) is the target fixed point N(c)/D, where D=2^A-3^K>0.
In particular y>0. If x is an ordinary integer, H_s(x) lies in
Z[1/6], whereas N(c)/D has denominator prime to six. Their intersection
is Z, so y is an integer. The rotated target argument above proves
ordinary integrality and exact positive exponents at every target
vertex. It also proves that all boundary values in (1) agree with the
single constructed target cycle.

This is the ordinary-source step. Positive rational closure supplies
(3) but does not supply its intersection with Z[1/6]. No conclusion
about an integer cycle is drawn from an isolated rational word.

## Exact descent and the least-block consequence

Write n_U,n_V for the numbers of background labels. Then

    K = 5n_U+7n_V+20r,       A = 8n_U+11n_V+32r,
    e(w) = 3n_U+4n_V+12r,
    e(c) = 2n_U+3n_V+8r.

The difference n_U+n_V+4r is positive for every nonempty closed walk.
Also A<2K. Thus c cannot present the trivial positive odd cycle {1},
whose every exponent is two. A shorter primitive target is permitted;
its exit count is at most e(c).

If a nontrivial ordinary countercycle is chosen with least primitive
block count and one primitive turn has this coding, its source count
is e(w). The constructed nontrivial ordinary target has smaller
primitive block count, a contradiction. This uses well-ordering only;
it does not import a small-block classification. The qualification
about a primitive source turn is necessary: strict descent of a
repeated presentation does not compare the two primitive counts.

## Why the target phase must be allowed to change

Suppose one fixed map H(x)=u x+v, u>0, intertwines each of U,V,J,Z
with a positive-exponent target having that atom's own k and a. This
comparison does not restrict the denominators of u or v. For U and V,

    (N(U),D(U))=(319,13),       (N(V),D(V))=(3767,-139),
    N(U)D(V)-N(V)D(U)=-93312.

Any choice of their target numerators c_U,c_V therefore fixes

    u=(c_U D(V)-c_V D(U))/(-93312),
    v=(N(U)c_V-N(V)c_U)/(-93312).                              (4)

There are exactly binomial(7,4)=35 positive targets of length 5,
total 8, and binomial(10,6)=210 targets of length 7, total 11.
Thus (4) is a complete 7350-case reduction, including maps with
arbitrary rational coefficients. The checker enumerates each of
these compositions and all positive length-10, total-16 targets for
J and Z. It tests the exact required numerators uN(w)+vD(w).

Exactly five maps remain:

    x,   (32x-23)/27,   (4x-1)/3,   (3x+1)/2,   (16x-7)/9.

Each preserves the exit count of all four atoms. Their target words
are cyclic shifts; the inverse shifts use a shared final suffix, and
the forward shift uses the common first letter one. Consequently no
map in this comparison class gives a strict exit decrease. Allowing
J and Z to exchange two target steps and four halvings is the
specific repair supplied by the six-row construction.

## Controls and scope

For forcing -1, replace each H_s(x)=u_s x+v_s by u_s x-v_s. All six
affine identities still hold with T_a(x)=(3x-1)/2^a. Thus their algebra
does not wrongly assert a sign-independent exclusion of all cycles.
The positive minus cycles through 5 and 17 have words (1,2) and
(1,1,1,2,1,1,4). The first has no consecutive twos, whereas every
source atom has them; the second has a letter four. Neither admits
the displayed coding, even by repetition. The multiplier-five cycles
through 13 and 17 have words (1,1,5) and (1,3,3); they likewise lie
outside the binary source grammar. Their literal cycles are checked.
Replacing three by five also changes the affine identities themselves.

No height comparison is consumed by this result. It compares exits
on one constructed ordinary target. The grammar omits all words with
three consecutive ones, among many other words; it supplies no full
return-depth or old-suffix coverage. The positive result is the
compatible phase-changing operation and its exact unbounded grammar.
