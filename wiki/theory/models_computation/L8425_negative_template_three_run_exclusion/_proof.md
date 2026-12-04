---
name: theory/models_computation/L8425_negative_template_three_run_exclusion/_proof
desc: "Native template divisibility, a uniform three-run tail, exact power-gap reduction, and complete integer-cycle remainder."
tags: []
sources: []
created: 2026-10-28T02:35:40Z
updated: 2026-10-28T02:35:40Z
---

# theory/models_computation/L8425_negative_template_three_run_exclusion/_proof

***

For a binary word P of length L and odd count k write

    T_P(x)=(A x+c)/B,     A=3^k, B=2^L.

The carry c is nonnegative and is positive when P contains a one. All
fifteen negative phases in the statement have magnitude at most 136.
Suppose P carries the negative phase -a to -e. Then

    c=A a-B e,            T_P(x)=-e+(A/B)(x+a).

If an ordinary integer x follows P, its endpoint is also an integer.
Since A is odd, B divides x+a. Therefore

    t=(x+a)/B

is a positive integer when x>0. This uses the one original integer
source, without choosing a new residue representative.

## Normalization and the cyclic identities

A prefix consisting only of zeros may be absorbed into the adjacent
zero connector. Strip initial and final zeros from every other P,
moving them to the preceding and following connectors. The retained
middle is still a prefix read from a phase of the same negative cycle.
Thus the nonempty P's may all be assumed to start and end in one.
A word with no ones cannot be a positive cycle. Removing an empty run
merges its neighboring connectors and leaves at most three runs.

For bounds only, pad a one- or two-run decomposition to three runs
using empty prefixes and zero-length connectors. An empty prefix has
A=B=1, c=0 and a=e; its integer pivot x+a is still positive.

Use cyclic subscripts i=1,2,3. Put Z_i=2^b_i and write the boundary
values as x_i=B_i t_i-a_i. The complete cyclic equations are

    B_(i+1) Z_i t_(i+1) = A_i t_i+Z_i a_(i+1)-e_i.       (1)

Let K=sum k_i, N=sum(L_i+b_i), and D=2^N-3^K. A positive cycle
containing a one has D>0, because its carry is positive. Define

    z=D/2^N,            Lambda=N-K log_2(3)=-log_2(1-z).

Every ordinary positive row is at least one. Each odd step increases
its row by a factor at most two, and each even step divides by two.
Multiplying over the cycle gives N<=2K. In particular every connector
has length at most K; this also follows by traversing the complementary
arc between its endpoints.

Two bounds on z will be used. If all B_i>a_i, multiplication of the
three exact block equations in the original x coordinates gives

    3^K/2^N = product_i (1+c_i/(A_i x_i))^(-1)
             > product_i (1-a_i/B_i).

Indeed x_i>=B_i-a_i and c_i/A_i<a_i. Consequently

    z < sum_i a_i/B_i <=408*2^(-min_i L_i).               (2)

For the other bound rotate the decomposition so that L_1=L=max_i L_i.
Let Q be the remaining word after P_1, including all connectors, with
map (A_Q x+c_Q)/B_Q. The fixed-point equation and the integer t_1 give

    D t_1=B_Q a_1-A_Q e_1+c_Q,
    z < (a_1+c_Q/B_Q)/2^L.                              (3)

Inserting zero steps reduces the nonnegative affine translation.
Thus

    c_Q/B_Q <= c_2 A_3/(B_2 B_3)+c_3/B_3
             <136*((3/2)^(L_2+L_3)+(3/2)^L_3),

and (3) implies

    z <136*2^(-L)*(1+(3/2)^L_3+(3/2)^(L_2+L_3)).        (4)

The strict inequalities also hold with empty padded prefixes.

## Effective tail

Suppose L>=80. If every L_i>=L/2, (2) gives
z<408*2^(-L/2). Otherwise the two lengths other than a largest one
sum to at most 3L/2, and (4) gives

    z <408*(27/32)^(L/2).

This latter bound covers both cases. It is below 1/2 at L=80 and
decreases thereafter, as certified by

    816^2 *27^80 <32^80.

For 0<z<1/2, the bounds -ln(1-z)<2z and ln 2>2/3 yield
Lambda<3z. Therefore

    Lambda <1224*(27/32)^(L/2).                         (5)

The exact input from
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's published-source-qualified irrationality measure]]
is, for every integer n and positive integer k,

    |log_2(3)-n/k| >1/(360*k^(143/10)).

No coprimality is required. Applying it to (N,K), and using K<=3L,
turns (5) into the necessary inequality

    (32/27)^(L/2) <440640*(3L)^(133/10).                (6)

It fails for every L>=1467. The initial comparison and monotonicity
are exact integer checks:

    32^(5*1467) >=27^(5*1467)*440640^10*4401^133,
    32^5*1467^133 >27^5*1468^133.

The second comparison continues to hold as L increases because
(1+1/L)^133 decreases. Thus L<1467, including the already finite
case L<80. This is the only external theorem in the argument.

## Exact reduction to length 55

For a known bound L<C, K<=3(C-1). Set

    g_C = min_(1<=k<=3(C-1)) (1-3^k/2^n_k),
    n_k = bit_length(3^k).

Every positive D has z>=g_C, since n_k is the least integer n with
2^n>3^k. These rational minima are computed exactly.

If 2^s g_C>=408 for an integer s>=8, equation (2) excludes
min L_i>=s. Put S=s-1. With the shortest length at most S and the
middle length at most L, equation (4) gives

    z < h_S(L),
    h_S(L)=136/2^L+136*(3/4)^L*(1+(3/2)^S).             (7)

Both summands decrease with L. Any C' with h_S(C')<=g_C therefore
implies L<C'. Empty padded prefixes already satisfy the shortest-run
bound and obey the same estimate. The exact finite reductions are:

| Starting C | Minimizing (k,n_k) | S | Resulting C' |
| --- | --- | --- | --- |
| 1467 | (4296,6809) | 19 | 69 |
| 69 | (200,317) | 16 | 58 |
| 58 | (147,233) | 15 | 56 |
| 56 | (147,233) | 15 | 56 |

Hence every nonempty normalized prefix has length at most 55. With
three nonempty prefixes, at least one has length at most 15.

## Complete remainder

The [exact evidence](evidence/main.py) generates every phase prefix
of length 1 through 55 that starts and ends in one. Equal words are
deduplicated, retaining a phase witness with smallest a. There are
351 words. This choice loses no cyclic word or physical guard: a word
has its unique parity residue modulo its power-of-two length, whichever
negative phase witnesses it.

For one run the fixed point is c/(B 2^b-A), and 0<=b<=k suffices.
For two runs the fixed-point carry is

    C=A_2 c_1+c_2 B_1 2^b_1,
    D=B_1 B_2 2^(b_1+b_2)-A_1 A_2.                    (8)

The two-run enumerator retains every unordered pair, because swapping
the two complete blocks is a cyclic rotation, and every b_i<=K.
It uses both necessary inequalities

    (B_1 B_2-a_1 B_2-c_2) 2^(b_1+b_2) <A_1 A_2,

and its swapped version. To see this, eliminate t_2 in (1):

    D t_1=a_1 B_2 2^(b_1+b_2)+c_2 2^b_1-A_2 e_1.

Use t_1>=1 and 2^b_1<=2^(b_1+b_2). Every surviving fixed point
is tested for full integer divisibility in (8).

For three runs rotate to a shortest prefix and enumerate both orders
of the other two. For total connector length b, use 0<=b<=2K-sum L_i
and every split b=b_1+b_2+b_3 with nonnegative components. The carry is

    C=A_3 A_2 c_1+A_3 c_2 B_1 2^b_1
                  +c_3 B_1 B_2 2^(b_1+b_2).           (9)

One may prune using H 2^b<A_1 A_2 A_3, where H is the largest of
the three cyclic expressions

    B_1 B_2 B_3-a_1 B_2 B_3-A_3 c_2-B_2 c_3.

Indeed (3), with c_Q/B_Q no larger than the translation without
inserted zeros, gives this necessary inequality. If H<=0 there is
no such pruning. Positivity of D supplies the lower bound on b.

There are 7,805,240 normalized three-run triples, of which the
necessary bounds leave 9,162 connector totals and 1,465,857 exact
divisibility tests. The complete lists of integer survivors, for
one, two, and three runs, have every nonempty prefix in {1,101}
and every connector length equal to one. Thus each survivor is a
repeat of 10, at starting value one. The code also follows every
survivor literally to check all physical parities and closure.

For completeness, an integer fixed point of a specified parity word
has the specified physical parities: the fixed-point equation gives
the unique starting residue modulo 2^N for that word. Alternatively,
successive backward division of the affine equality gives the same
branch guards. Every positive starting integer stays positive.

The tail and finite remainder therefore cover all presentations in
the statement, including empty runs and terminal repetitions.

## Integrality and controls

The essential unit input is t_i a positive integer, hence t_i>=1.
The rational cycles 19/5 and 5/7 give -1 pivots 3/5 and 3/7,
respectively. They do not meet that input. Clearing their denominators
changes the offset to five or seven.

For 3x-1 the cycles through five and seventeen are the sign-reversed
templates themselves; their corresponding pivots can be zero, and the
positive-pivot argument does not apply. For 5x+1 the coefficients are
powers of five, so neither the template identities here nor the
logarithm-three estimate transfers. The literal cycles through thirteen
and seventeen are retained by the evidence. Terminal repeats occur in
the complete remainder. No control is removed by denominator clearing.
