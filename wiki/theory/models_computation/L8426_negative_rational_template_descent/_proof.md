---
name: theory/models_computation/L8426_negative_rational_template_descent/_proof
desc: "A denominator-aware pivot at an arbitrary negative rational cycle gives a uniform odd-count bound and a complete ordinary-input remainder."
tags: []
sources: []
created: 2026-10-28T03:30:00Z
updated: 2026-10-28T03:30:00Z
---

# theory/models_computation/L8426_negative_rational_template_descent/_proof

***

For a binary word U of length n and odd count j write

    T_U(x)=(3^j x+c_U)/2^n.

The carry is nonnegative. Moving its one positions later increases
the carry, so for a word Q of length p with k ones,

    0<c_Q<=2^(p-k)*(3^k-2^k)<2^(p-k)*3^k.             (1)

Here k>=1 because Q is expanding. Set A=3^k, B=2^p and
write its negative fixed point in lowest terms as

    -a/d=-c_Q/(A-B),             a,d>0.

The denominator d is odd and coprime to three. This fixed point
physically follows Q: the endpoint integrality congruence of an
affine word determines its parity residue, also over rationals with
odd denominator. All phases are negative, since a nonnegative phase
could never return to a negative one. Their reduced denominator is d.

Put P=Q^r R, L=|P|, K=ones(P), and s=|R|. Its ending
negative phase is -e/d with e>0. On the one actual source x,

    T_P(x)=(3^K*(d*x+a)/2^L-e)/d.

Since both x and T_P(x) are ordinary integers and 3^K is odd,

    t=(d*x+a)/2^L

is a positive integer. In particular t>=1. This coordinate change
does not assert that d*x follows the unit map.

## Nondecrease forces a small power gap

Suppose, for a contradiction, that the final ordinary row y after
P 0^b satisfies y>=x. Put

    N=L+b,   D=2^N-3^K>0,   z=D/2^N.

The exact source equations give

    d*2^b*(y-x)=2^b*a-e-D*t.

Consequently

    z<a/2^L<=c_Q/2^L
      <3^k/2^((r-1)*p+k+s)
      <=3^k/2^K
      <=(sqrt(3)/2)^K.                              (2)

The penultimate inequality uses p>=k and ones(R)<=s. The last
uses K>=r*k>=2k. These bounds include arbitrary partial windings.

Every odd step on a positive integer multiplies its input by at most
two, and every even step divides by two. Thus y>=x also gives

    N<=2K.                                         (3)

For K>=6, (2) implies z<27/64<1/2. With
Lambda=N-K*log_2(3), the elementary bound Lambda<3z and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's exact published-source-qualified estimate]]
give

    (2/sqrt(3))^K <1080*K^(133/10).                  (4)

Equation (4) fails for every K>=648. The evidence checks the
integer comparisons

    2^(20*648)>=3^(10*648)*1080^20*648^266,
    2^20*648^266>3^10*649^266.

The second comparison continues to hold because (1+1/K)^266
decreases. Hence every hypothetical nondecreasing instance has K<648.
The cases K<6 were already included in this finite bound.

## Exact power-gap reduction

When K<C, define the exact rational number

    g_C=min_(1<=j<C) (1-3^j/2^n_j),
    n_j=bit_length(3^j).

Every positive determinant has z>=g_C. In particular (2) requires

    g_C*2^K<3^k,             K>=2k.                 (5)

Let d_C be the largest integer k>=1 with g_C*4^k<3^k.
Then k<=d_C. Moreover the failure at d_C+1 implies

    g_C*2^(2*d_C+1)>3^d_C,

because 3/2>1. Therefore (5) forces K<=2*d_C. This deduction
does not assume K is a multiple of k: it also covers the partial
prefix R. The complete reductions are

| Starting C | Minimizing (j,n_j) | d_C | Resulting C |
| --- | --- | --- | --- |
| 648 | (306,485) | 23 | 47 |
| 47 | (41,65) | 15 | 31 |
| 31 | (29,46) | 12 | 25 |
| 25 | (17,27) | 11 | 23 |
| 23 | (17,27) | 11 | 23 |

The final gap is g=5077565/134217728. Thus k<=11 and K<=22.
Since Q is expanding, k<=p<k*log_2(3). All Q in this range are
enumerated, including every phase and imprimitive word. The required
inequality g*2^(r*k)<3^k bounds the repeat count as follows:

| k | Allowed r before further pruning |
| --- | --- |
| 1 | 2 through 6 |
| 2 | 2 through 3 |
| 3 | 2 through 3 |
| 4 through 11 | 2 |

For each Q,r and 0<=s<p, use R=Q[:s]. Reject K>=23 and reject
g*2^L>=a, both impossible by (2). These tests discard 426,269
partial-prefix choices. For the others, enumerate every b between
the least value giving D>0 and 2K-L, inclusive, by (3).

## Complete integer guard test

Write T_P(x)=(3^K*x+c_P)/2^L. Appending zeros does not change
c_P. A positive integer physically follows W=P 0^b exactly when

    x == -c_P*(3^K)^(-1) mod 2^N.

Let x_0 be its least positive representative. Nondecrease is
equivalent to D*x<=c_P, so it is enough to test x_0. A larger
representative increases D*x. The complete 222 remaining guard tests
all have

    D*x_0>c_P.

The code also follows every such x_0 literally, checking all physical
parities and the strict endpoint inequality. This contradicts the
assumed nondecrease. No search cutoff on the source integer is used.

As a separate, less-pruned cross-check for empty R, the code tests
257,841 guard cases on the same 27,324 cores, again with no
nondecreasing source.

## Controls and limits

The rational unit cycles 5/7 with word 1100 and 19/5 with word
11100 have pivots 3/7 and 3/5 at the -1 reference. They fail
t>=1. Their numerator orbits have offsets seven and five, so
clearing their denominators does not meet the theorem's unit offset.

For 5x+1 the cycle through 13 has word 1110000, consisting of
three repeats of 1 and four zeros. At reference -1/3 its pivot is
five, and 5*(128-125)=2^4-1=15. The corresponding calculation
retains this cycle; the multiplier-three estimates and finite check
are essential. The other required native cousin cycles are checked
with their own maps. Terminal repeats have contracting core 10 and
are outside the expanding-core premise.

The two-winding premise cannot simply be replaced by one winding
and a long partial winding. Core 1011 has negative fixed point
-29/11. The ordinary source 9 follows P=1011101, one full
winding plus three of four further letters, then one zero, and
reaches 10. Its complete multiplier is 243/256<1. A further
even step descends to five; the asserted endpoint descent itself
fails at seven quarters of a winding.

The result supplies local descent, not a universal occurrence
theorem for a hypothetical least-maximum or least-minimum cycle.
