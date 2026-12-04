---
name: research/g0_cycles/all_anchor_near_spacing/analysis
title: "All-anchor spacing: definitions, counterwords and gauge identity"
desc: "The integer interface, exact finite counterexamples, primitive anchor gauges and the remaining arithmetic gap."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-12-04T03:37:29Z
---

# All-anchor spacing: definitions, counterwords and gauge identity

***

## The quantified supplier

Let w be a primitive binary word of length A with K>=2 ones and
Delta=2^A-3^K>0. The shortcut branches are x/2 and (3x+1)/2.
If q_0<...<q_(K-1) are its odd positions, its actual rational starting
point is

    n_0 = rho/Delta,
    rho = sum_(i=0)^(K-1) 3^(K-1-i) 2^q_i.

All states have the same reduced odd denominator D, prime to 3. Their
parities are their reduced numerator parities. The finite evidence
reconstructs the fixed point by direct affine composition and checks
literal parity and closure, instead of assuming that a proposed word is
its actual itinerary.

Write (A,K)=g(a,k), with gcd(a,k)=1 and k>=2. Take the least positive
Bezout solution ah-ku=1, 1<=h<k. A cell is canonically near if
3^h>2^u. The equivalence with the best upper approximation criterion is
[[theory/g0_cycles/L1104_near_cell_upper_approximation/_index|L1104's
classification]]; the explicit inequality suffices for both witnesses.

For original states n_s,n_t, let r be the maximal common forward parity
length. Let o count ones in their maximal common backward parity block.
Test only nonzero differences, with bound

    abs(n_s-n_t) >= 2^r 3^o.                            (O)

At each odd anchor rotate the word to make that anchor position zero.
Put C_i=floor(Ai/K), d_i=q_i-C_i, a_i=2^(d_i-min d), and let
y_i be the actual odd state at q_i. For indices modulo K set

    L_i = 2a_i,
    R_i = a_(i-h)       if Ai mod K=0,
          2a_(i-h)      otherwise,
    G = gcd(L_0,...,L_(K-1),R_0,...,R_(K-1)),
    x_i = (L_i y_i-R_i y_(i-h))/G,
    b_i = (L_i-R_i)/G,
    c_i = C_(i+1)-C_i.

These are the coefficients of
[[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_index|L1090's
actual-orbit transform]], divided by their full common coefficient
factor. They satisfy

    2^c_i x_(i+1) = 3x_i+b_i.

The transformed label is the complete pair (c_i,b_i). If the maximal
matching forward label block has c-sum s and the maximal matching
backward label block has t transitions, the nonzero difference test is

    abs(x_i-x_j) >= 2^s 3^t.                            (T)

Zero differences are omitted. In particular, equality of the entire
cyclic label sequences forces equality of the corresponding states:
subtract their full-cycle equations and use Delta!=0. It does not
supply a violation by an infinite bound on a zero difference.

The supplier says that every word in this domain violates some (O) or
some (T) at an odd anchor. Its negation requires an actual word passing
all the tests, not merely an arbitrary positive solution to a recurrence
with freely chosen sources.

## The integer consumer

Every L_i and R_i is a power of two. Hence G is their minimum, and every
coefficient after division by G is integral. The gcd of all normalized
coefficients is one. In particular an integral original cycle makes
every x_i integral. Dividing by G does not divide out any portion of the
cycle conductor. A coordinate's own value or source gcd is not the
normalizing divisor.

For (O), subtraction over r common forward steps gives a power of 3
times n_s-n_t divisible by 2^r. Subtraction over the common backward
block gives a power of 2 times n_s-n_t divisible by 3^o. If the states
are integers, coprimality gives divisibility by 2^r 3^o, and a nonzero
integer multiple has at least that absolute value.

For (T), matching r complete forward labels gives

    2^s (x_(i+r)-x_(j+r)) = 3^r (x_i-x_j).

Matching t backward labels gives

    2^v (x_i-x_j) = 3^t (x_(i-t)-x_(j-t))

for the backward c-sum v. Integrality again gives the two coprime
divisors. Matching c alone would not cancel the affine sources and
does not justify either equation. These arguments are valid at every
anchor simultaneously. Therefore the supplier, if true, would exclude
the near integer-cycle branch.

For a rational cycle with denominator D, the same argument gives only
membership of the difference in (2^s 3^t/D) Z. The displayed witnesses
also satisfy the stronger real bounds (O) and (T), while D>1. This is
the exact information loss in the proposed consumer-to-exclusion chain.

## Exact all-anchor counterwords

The smaller witness is

```text
111111100110000101100111110
```

It has (A,K)=(27,17), h=12, u=19, and

    Delta = D = 5077565,
    n_0 = 811793219/5077565,
    min n_i = 209396707/5077565.

All 351 original pairs pass, with minimum ratio
6381803/5077565>1, attained at (0,1), with r=6,o=0. All 17 anchors
pass all 136 transformed pairs each. Their minimum ratio is
6056393/5077565>1, attained at shortcut anchor 3 and transformed
indices (0,4), with empty matching contexts. Every transformed value
is positive and every transformed pair has nonzero difference.

The second witness is

```text
10011010000110011101001100100110011111101110111111111011110111100
```

It has (A,K)=(65,41), h=12, u=19, and

    Delta = D = 420491770248316829,
    n_0 = 36843124845882485658313/Delta,
    min n_i = 61772795608092877603/Delta.

All 2080 original pairs pass, with minimum ratio
971770115286581163/Delta>1, at (33,34), with r=5,o=0.
All 41 anchors pass all 820 transformed pairs each. Their minimum is
1005650126581194120/Delta>1, at shortcut anchor 0 and transformed
indices (7,12). Every anchor has at least four pairs with a nonempty
matched source context. All transformed values are positive and all
transformed pair differences are nonzero.

Both words have exactly the stated numbers of distinct rational states,
so they are primitive. Both satisfy 3^12>2^19 and have positive full
conductor. Either word refutes the quantified supplier.

## Finite power strengthening

Use U f_i=2^c_i f_(i+1) and M=2^u U^(-h), as in L1090. For
1<=j<K with jh not congruent to zero modulo K, form (1-M^j)v,
where v_i=2^d_i y_i. Clear powers of two and divide by the gcd of
all integer coefficient entries. One direct coefficient formula uses
the extended floors C_i=floor(Ai/K) for all integers i:

    E_i = d_i,
    F_i = ju+C_(i-jh)-C_i+d_(i-jh),
    e = min_i(E_i,F_i),
    L_i = 2^(E_i-e),       R_i = 2^(F_i-e),
    x_i = L_i y_i-R_i y_(i-jh),
    b_i = L_i-R_i.

Here d is K-periodic and the y index is reduced modulo K. The
recurrence and integer consumer are unchanged. Near positivity follows
from (1-M^j)=(1+M+...+M^(j-1))(1-M), since M has positive
coefficients and the j=1 transform is positive by
[[theory/g0_cycles/L1098_near_far_cycle_dichotomy/_index|L1098's
near-cell argument]].

The (65,41) word passes every pair at every anchor for j=1,...,40:
1,344,800 transformed pair tests in total. The minimum over this
finite family is the displayed j=1 minimum. The (27,17) word fails
at j=2,4,10; its finite-family minimum is 2564144/5077565<1.

This statement quantifies over 1<=j<K only. It does not assert all
positive integer powers. In fact M^K=2^(-g) times the identity, so
reducing j modulo K inside 1-M^j changes the coefficient ratio and
does not reproduce the primitive normalized transform. Scalar cases
with jh congruent to zero also require merging the two coefficients
before a matrix-entry normalization. No such extension is needed for
the refutation.

The powers j>=K are therefore a further family, and no test of it is
held. By M^K=2^(-g), the power K+j has the coefficients of
1-2^(-g)M^j, which are not those of 1-M^j. The first test of that
family is the powers K+1 through 2K-1 on the (65,41) word. If the
word fails one of them, neither witness refutes the supplier that
allows every positive power. This test was recorded when the route
was planned. It is not derived or carried out here.

## Primitive anchor gauges

[[theory/g0_cycles/L1108_primitive_anchor_gauge/_index|The following
coefficient-level identity]] holds for any cell, any Bezout choice, and each
fixed power with jh not congruent to zero modulo K; it is not restricted
to near cells. The argument uses coefficient matrices and does not
assume nonzero transformed states.

Fix an intrinsic odd index p and extend q_(p+K)=q_p+A and
C_(p+K)=C_p+A. Put rho_p=Ap mod K. At the anchor of odd index m,
write delta_p=1 if rho_p<rho_m and delta_p=0 otherwise. For
i=p-m, the floor identity gives

    C_i = C_p-C_m-delta_p,
    d_i^(m) = d_p-d_m+delta_p.

In the coefficient formula above both row exponents E_p,F_p therefore
change by exactly -d_m+delta_p. Let e be the original minimum row
exponent. The new minimum is

    e_m = -d_m + min_p(E_p+delta_p,F_p+delta_p).

Since delta takes values zero and one, the last minimum is either e
or e+1. Thus, after primitive normalization,

    lambda_m in {1,1/2},
    x_(p-m)^(m) = lambda_m 2^delta_p x_p,
    b_(p-m)^(m) = lambda_m 2^delta_p b_p,
    c_(p-m)^(m) = c_p+delta_p-delta_(p+1).              (G)

The same scaling holds for each of the two normalized coefficient
entries in a row. Lambda is one exactly when some coefficient attaining
the original minimum lies in a row with rho_p>=rho_m; otherwise it
is one half. This proves (G) without determining lambda from the
value of x. Multiplying the source by any fixed odd offset preserves
the identity, and replacing 3 by another odd multiplier does too.

Consequently anchors with the same rho_m give the same system up to
cyclic relabeling. There are at most K/g distinct systems. If
rho_p<rho_q, the only possible delta-pair patterns are (0,0), (1,0)
and (1,1), among the thresholds actually attained by anchors. Some
patterns may be absent; lambda and the matched contexts must be
recomputed. Thus (G) describes the complete coupling, not an independent
choice of gauges for each pair.

The identity preserves the odd part of each coordinate denominator.
It does not preserve all valuations of pair differences: unequal row
scalings change differences, and division by two is not a unit at the
prime 2. Every actual rational cycle already satisfies the matched
source congruences in its common denominator lattice. The counterwords
prove that the additional real bounds in this particular family do
not force denominator one. Neither observation is a general
impossibility theorem for arguments that retain more arithmetic of
the complete anchor family.

## Finite minimality and controls

The exact census, omitting zero differences correctly, gives:

| Cell | Primitive necklaces | Pass (O) | Pass (O) and all anchors |
| --- | ---: | ---: | ---: |
| (5,3) | 2 | 0 | 0 |
| (8,5) | 7 | 2 | 0 |
| (10,6) | 20 | 0 | 0 |
| (15,9) | 333 | 0 | 0 |
| (16,10) | 497 | 0 | 0 |
| (20,12) | 6288 | 0 | 0 |
| (24,15) | 54477 | 0 | 0 |
| (25,15) | 130750 | 0 | 0 |
| (27,17) | 312455 | 7379 | 1 |

These are all canonical near cells with A<=27 and k>=2. The
census generates primitive necklaces by the lexicographic prefix
recursion. It also checks that each output is strictly smaller than
every nontrivial rotation, that no output repeats, and that the count
equals the Mobius formula

    (1/A) sum_(e|gcd(A,K)) mu(e) binom(A/e,K/e).

Indeed, words that are e-fold repeats correspond to length A/e words
with K/e ones. Mobius inversion counts primitive words, each of
whose rotation orbits has A members. Thus the verified distinct
canonical outputs and this count certify coverage independently of
the generator's claimed completeness.

The sole survivor up to rotation is the (27,17) word above. No
uniform exclusion is inferred from the empty cells.

The integer controls include 3x-1 through 5 and 17, negative 3x+1
through -1,-5,-17, the usual 3x+1 cycle, and 5x+1 through 1,13,17.
For multiplier m, every spacing divisor uses m in place of 3, and
the transformed label contains the actual offset times b_i. All
nonzero tests pass. Thirty-five transformed differences are zero in
the stated finite control families and are omitted, not rejected.
For example, the 5x+1 cycle (1,3,8,4,2) at shortcut anchor 1 has
primitive transform (1,1), with c=(2,3) and b=(-1,3).

Sign reversal with offset reversal changes x to -x and b to -b,
preserving equality of labels and all absolute difference bounds.
Thus spacing itself is sign-neutral. The positive conductor and
near inequality give the intended orientation and positivity, and
both counterwords satisfy them. The tests do not exclude any retained
integer control.

## Remaining arithmetic gap

Multiplying the rational cycle by its full reduced denominator D
gives an integer 3x+D cycle with the same word. Its primitive
transforms are D times the rational transforms, with sources D b_i.
The witnesses show that all tested differences can exceed D times
their divisibility moduli. The literal offset 1 in the rational
system and the full original conductor have not been discarded.

A new near-cell supplier must consume original integrality more
strongly or add a condition these witnesses fail. Exact divisibility
Delta|rho does so, but is the original integer condition and does
not itself supply a proof.
[[theory/g0_cycles/L1107_rotation_magnitude_certificate/_index|L1107's
rotation-multiplicity criterion]] is a possible setting for an
additional estimate; for a single necklace its strict energy bound
is equivalent to nonintegrality, so that restatement is not a gap
closure.

Nor can its unmodified E<A^2 criterion apply to a complete large
near cell. Diagonal pairs give E>=N=|F|. A rotation-closed family of
r primitive necklaces has N=Ar, so the criterion requires r<A.
At (27,17), the complete family has 312455 necklaces and
N=8436285>27^2. Applying this particular threshold to that entire
family is therefore impossible, independently of any residue
calculation. Smaller packets or a stronger multiplicity estimate
would need a separate argument. No independent near-family estimate
or integer-preserving change of word is constructed here.
