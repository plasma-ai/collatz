---
name: theory/g0_cycles/L2281_sparse_decorated_return_exclusion/_proof
desc: "Repeated decorated contexts force exponential integer spacing, leaving a finite period remainder."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T15:41:21Z
---

# theory/g0_cycles/L2281_sparse_decorated_return_exclusion/_proof

***

All standing here is author-recorded. The only external mathematical
input is the explicit estimate of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], with its
published-source qualification:

    |log2(3)-p/q| > 1/(360*q^(143/10)),  q>=1.

## Literal rows and the rank hypothesis

Write S(x)=(3x+1)/2^v_2(3x+1). For b=2^H, the holes are the integers
h in [b,2b) with h=3 modulo 4 and 3h+1>=4b. Every return in question
is a literal first return, with every intermediate state below 4b.
The three affine rows are

    P(h)=(9h+5)/8,
    Q(h)=(27h+19)/32,
    R(h)=(27h+31)/32.

Let a,z be the extreme holes of a hypothetical primitive cycle. If
delta=4a-3z>=3, then all P inputs precede all C=Q/R inputs:

    P input <= (8z-5)/9,
    C input >= (32a-31)/27,
    (32a-31)/27-(8z-5)/9=(8delta-16)/27>0.

All C outputs precede all P outputs, since

    P(a)-R(z)=(9delta-11)/32>0.

P is strictly increasing. Within C, any two distinct integer holes
are separated by at least 4; the adverse offset difference is only
12/32, so their target difference is at least (108-12)/32=3.
Thus each group preserves order. On n sorted holes the successor is
the rotation j -> j+c modulo n, where c counts C returns.

The theorem may instead assume this rank rotation directly. A
primitive cycle then has gcd(n,c)=1, unless n=1. Coding the last c
ranks as C and the others as P gives, up to cyclic shift, the word

    B_i=floor((i+1)c/n)-floor(ic/n),  0<=i<n.

Indeed the rotation advances by c modulo n and C records a wrap
across n. This label assignment also follows under the direct rank
hypothesis: P(h)>h for every positive h, whereas Q(h),R(h)<h for
integer holes h>=7. Neither Q nor R is an integer edge at h=3.
Thus C labels exactly the decreasing, wrapping ranks. This is the
usual mechanical coding, derived here from
the sorted input groups. It has at most l+1 distinct length-l
contexts, since their boundaries are the l+1 translated wrap
boundaries. Every such context contains at least floor(lc/n)
C letters, by telescoping the displayed floor differences.

Put gamma=c/n. The expanded odd-step length and exponent sum are

    K=2n+c, E=3n+2c.

Positive cycle values and positive unit forcing imply 2^E>3^K.
Since 3^12>2^19, this forces E/K>19/12, hence gamma>2/5.

## Common contexts force ordinary integer spacing

Suppose two distinct hole visits have the same length-l decorated
context, including every Q/R choice. Its expanded affine row is

    y=(3^k*x+rho)/2^e,

with k>=2l+floor(lc/n). Subtract the two rows. The terminal holes
are distinct, because successor along a primitive cycle is a
permutation, and their difference is divisible by 4. Their integer
source difference gives

    3^k*(x-x')=2^e*(y-y').

Coprimality of 2 and 3 implies that y-y' is divisible by 3^k, and
therefore by 4*3^k. Consequently the hole spread Delta=z-a satisfies

    Delta >= 4*3^(2l+floor(lc/n)).                    (1)

This is where the argument uses one closed set of ordinary integers.
Real spacing inequalities or positive 2-adic integer values do not
make the difference divisible by an ordinary integer in this sense.

Let r=min(number of Q,number of R). Replace the minority label by
the majority label to obtain a fixed coding of the binary mechanical
word. At most r*l cyclic starting positions have a length-l window
meeting a replaced label. The other windows have at most l+1 values.
Thus the number p(l) of decorated contexts satisfies

    p(l) <= (r+1)l+1.                               (2)

For completeness, a sharper general entropy interface also follows.
Choose a uniform random starting hole. The skeleton window has
entropy at most log2(l+1). At each position a C occurs with probability
gamma, and conditional on C its minority frequency is r/c. The
conditional chain rule and entropy concavity give

    H(decorated window) <= log2(l+1)+l*gamma*h2(r/c), (3)

where h2 is binary entropy, with h2(0)=0. If the right side of (1)
exceeds Delta, all n contexts are distinct, so the left side of (3)
is log2 n. This statement makes no assumption about the arrangement
of the minority labels. It does not impose sparsity on them.

## A qualified polynomial upper bound on the hole spread

Let m be the least ordinary state on the expanded cycle. Multiplying
the literal odd-step equations gives

    0<E*ln(2)-K*ln(3)
      =sum_i ln(1+1/(3x_i)) < K/(3m).

L328 bounds the left side below by ln(2)/(360*K^(133/10)). Hence

    m < (120/ln(2))*K^(143/10) <174*K^(143/10).

The last comparison follows, for example, from the elementary bound
ln(2)>2(1/3+1/81)=56/81>20/29.

All hole endpoints are at least a. The nonterminal intermediate
states on P and Q are above their starting holes; the only smaller
intermediate state on R is (9h+5)/16. Therefore

    m >= (9a+5)/16,   a < (16/9)*174*K^(143/10).

Because a=3 modulo 4, the integer 3a+1 is 2 modulo 4. Its hole
inequality implies 3a+1>=4b+2. Also z<=2b-1. It follows that
z-a <= (a-3)/2 <a/2, and thus

    Delta <155*K^(143/10) <=155*(3n)^(143/10).        (4)

No cycle period floor from the literature is used.

## At most one minority label reduces to n<64

Suppose r<=1 and n>=64. Take l=floor((n-2)/2). Then (2) gives
p(l)<=2l+1<n, so some context repeats. Equations (1), gamma>2/5,
and (4) imply

    4*3^(2l+floor(2l/5)) <155*(3n)^(143/10).         (5)

This is false for every n>=64. For n=64 and 65, exact integer
comparison after raising to the tenth power gives the reverse strict
inequality. On increasing n by two, l increases by one, so the left
side gains at least a factor 9. The right side gains less than

    (33/32)^15 <2,

using 143/10<15 and n>=64. The same-parity induction proves the
contradiction for the entire tail. The two base comparisons and
33^15<2*32^15 are rechecked by the evidence entry point.

## Complete finite remainder

For 2<=n<=63 and 1<=c<n with gcd(n,c)=1, construct the mechanical
word B above. Its cyclic shifts cover every primitive rank-rotating
skeleton. At a fixed cut, assigning either Q or R to every C slot,
then optionally changing any one C slot, covers both possible
majorities and every word with at most one minority label. Changing
the cut does not change integrality of a periodic orbit.

For each skeleton with D=2^(3n+2c)-3^(2n+c)>0, compose the literal
rows to obtain its carry rho. If position j is changed, the carry
changes by exactly

    +/-12*2^(E_before_j)*3^(K_after_j).

Direct composition of the changed word is separately checked.
Every corresponding test D divides rho fails: there are
724 positive-conductor skeletons and 44,694 tested words, counting
the deliberately redundant majority descriptions. The entry point
regenerates this entire finite domain and checks the nonzero residue
for each word with exact integers. It does not read cached answers.

For n=1 the P fixed point is -5 and the Q,R fixed points are 19/5
and 31/5. None is an ordinary positive integer. For n>1 the cases
c=0 or c=n cannot be primitive rank rotations. This exhausts the
finite remainder and proves the stated exclusion.

## Controls and remaining scope

The argument uses the actual three unit-offset rows, integer-hole
spacing, and the positive 3x+1 logarithmic gap. For 3x-1 the same
positive gap is absent on its positive cycles; for 5x+1 neither the
rows nor the L328 estimate for log2(3) applies. The ordinary control
cycles through 5 and 17 for 3x-1 and through 13 and 17 for 5x+1 are
preserved by their literal maps in the evidence.

Rank rotation is an additional hypothesis; it has only the stated
integer-separation sufficient condition here. Nothing bounds r for
arbitrary original cycles, and returns outside P/Q/R have not been
replaced by this alphabet. Neither (3) nor the restricted exclusion
settles the uniform induced-graph obligation in
[[research/g0_cycles/dyadic_hole_lifting/_index|the whole-target sketch]].
