---
name: theory/models_computation/minimum_heads/L12177_admitted_rational_scaling_chains/_proof
desc: "Complete argument for L12177, including admission, original prices and precise limitations."
tags: []
sources: []
created: 2026-10-29T17:07:35Z
updated: 2026-10-29T17:07:35Z
---

# theory/models_computation/minimum_heads/L12177_admitted_rational_scaling_chains/_proof

***

Use T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x. Write
A_t=3^O_t/2^t, with O_t the number of odd inputs before time t,
and L(x)=lim_t T^t(x)/A_t wherever the limit is finite.

The statement uses the displayed bounded-stretch assumptions. Initially
q dividing n+1 follows from integer admission because q is prime to2
and3. No later congruence is freely selected. The proof below derives
all subsequent literal parities from this one source.

Author derivation. Finite completion, a global completion minimum, and the
actual positive source are retained wherever a minimum is excluded. None of
the formal infinite tapes below is asserted to have a positive realization.

## 1. Exact chain equations, including later ternary fractions

Put y=x+1. A word R acts by

    y -> (3^o y + D(R))/2^l,
    D(R)=sum_{j: R_j=0} 2^j 3^(number of ones after j).

At a stretch 1^d R let the shadow satisfy Y=(u/2^a)y, with u a positive
odd rational and a an integer. Let it emit 1^(d-a) R', where d>=a and
R,R' start with 0. Comparing the linear and constant coefficients gives

    a' = |R'|-|R|,
    u' = u*3^(O(R')-O(R)-a),
    D(R') = u' D(R).                                      (1)

The correct condition is that u'D(R) be an integer. Requiring u' itself to
be an integer removes legitimate word-determined transitions.

For example, R=00, D(R)=3 has the transition

    (a,u)=(1,1), R'=0, (a',u')=(-1,1/3).

On another R=00 this state has R'=00 and successor (0,1). The initial
price is 1/2, the intermediate scale is 2/3, and the last scale is one.
In fact the join is already visible on the input 1^d 001 and output
1^(d-1)011. This is an already available equal-deposit merging head
(D(001)=D(011)=9), now expressed through the previously omitted intermediate
state; it is not a new universal descent.

Admission is exact. Write the invariant rational core as p/q in lowest
terms with p,q prime to 6; all states have u_i=(p/q)3^e_i. Suppose the
initial donor is integral, q divides y_0, and a_i<=d_i at every boundary.
The formal boundary values lie in Z[1/(3q)], since their dyadic denominator
is canceled by 2^d_i | y_i. Starting from an ordinary integer, applying any
finite prescribed Collatz word gives a number in Z[1/2]. These rings
intersect in Z. A first wrong parity would create a dyadic denominator
which cannot disappear, so every finite stretch is literal. Positivity
then follows from the positive original donor and the actual positive map.
Thus a later ternary denominator is not automatically a new free native
choice: a chain identity can force its guard through the actual history.

For a word R starting0, 1<=D(R)<=3^(|R|-1). Induct on its length:
appending1 multiplies D by3, and appending0 adds2^|R|, preserving
this bound. For uniformly bounded stretch lengths l_i<=B and a_i<=A,
with fixed integer A and integer ternary exponents, (1) therefore gives
v3(u_{i+1}) >= -v3(D(R_i)) >= -(B-1) when q is prime to 3. Hence

    alpha_i=u_i/2^a_i >= 1/(q*3^(B-1)*2^A), i>=1.

This is the lower bound needed to pay temporary expansion and contraction.
Boundary clocks obey A'_i/A_i=alpha_i/alpha_0, so

    m_i/A'_i = alpha_0 * (x_i/A_i + (1-1/alpha_i)/A_i)
              -> alpha_0 L(n).

Because x_i tends to infinity and x_i/A_i tends to the finite positive
L(n), the input boundary clock tends to infinity; the last error tends
to zero by the displayed lower bound. Boundary shadow values tend to
infinity, and normalized completion is nondecreasing along the actual
positive shadow orbit. Thus its full completion is alpha_0 L(n), and it
diverges. If d_i tends to infinity and the stretch words are bounded, the
shadow has the same deep-run property. At a later anchor r its price is
alpha_0 A_r, not alpha_0.

## 2. The prime-to-6 denominator must persist

For a fixed parse, let u_i=(p/q)3^e_i with (p,q)=1 and p,q prime to 6.
Equation (1) implies, for every stretch,

    q | D(R_i).                                            (2)

Indeed q is prime to 3 and cannot cancel against p or the changing powers
of 3. Initial admission also requires q | y_0. Therefore

    q | gcd(y_0, D(R_0), D(R_1), ...), after factors 2 and 3 are removed.

The infinite gcd is attained at a finite prefix: it is a descending sequence
of divisors of the first positive deposit. If that gcd is one, no new
prime-to-6 rational core is possible in this parse. This does not eliminate
later ternary fractions (section 1), changed parses, new anchors, inhomogeneous
shadows, or arbitrary non-merging descents.

For a global minimum, n cannot be 2 modulo 3: the ordinary odd predecessor
(2n-1)/3 has price 2/3. Hence 3 does not divide n+1, so an initially
admitted pure scale has e_0>=0. If q=1 and alpha_0<1, its initial state is
exactly an odd integer u_0<2^a_0 with a_0>=1. This observation does not
justify requiring every successor u_i to remain integral.

The exact 120 nested length-14 tapes, generated with seed 441, have
nontrivial prime-to-6 prefix deposit gcd in respectively

    120, 7, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0

cases after stretches 1 through 12. Thus the proposed new rational *core*
adds no four-stretch paths on this particular sample. This is a finite
diagnostic plus an exact necessary condition, not a statement about every
H1 minimum.

The repaired compiler also allows every later u_i in Z[1/3], using the
complete exponent range permitted by u'D(R) integral, |R'|<=24 and
a'<=10. Its length-14 first-exit union remains 5749/8192, and the same
120 nested tapes have live counts 73,62,58,57,57,57,57 at lengths
1,2,3,4,6,8,12. All 57 surviving length-four tapes already permit a join.
The repair is mathematically necessary, but it does not improve this
coverage diagnostic. Ten paths with fractional ternary successor states
and the two-gap join pass complete ordinary integer replay.

There is also an all-size first-step obstruction in the canonical single-zero
parse, not just a finite census. If R=0 then D(R)=1, so (2) forces q=1.
At a global minimum initial ternary admission gives an integer u>=1.
A contracting initial scale requires a>=1 and u<2^a. Dividing (1) by
the output odd multiplier gives

    delta(R')=D(R')/3^O(R')=u/3^a < (2/3)^a <1.

But every 0-starting output has delta>=1, from its first even deposit.
Thus no such pure-scaling chain can even start on R=0 in that fixed parse,
at any state bound. This is a compiler obstruction, not a proof that an
ordinary minimum can have that infinite tape. Grouping words changes the
deposit and is a different premise, as the next section demonstrates.

## 3. Three admitted rational classes

The following fixed-scale equations are direct integer identities:

| Input R | Output R' | a | D(R) | D(R') | Price c=D(R')/(2^a D(R)) | Native guard |
| --- | --- | --- | --- | --- | --- | --- |
| 0001 | 01100 | 1 | 21 | 33 | 11/14 | 7 divides n+1 |
| 0010 | 01100 | 1 | 17 | 33 | 33/34 | 17 divides n+1 |
| 001110 | 011100 | 0 | 113 | 75 | 75/113 | 113 divides n+1 |

In every row |R'|=|R|+a and O(R')=O(R)+a. Under the statement's
divergent finite-completion hypothesis, for an actual infinite tape
prod 1^d_i R with d_i>=a and the stated native guard, define

    X=c(n+1)-1.

The price is below one. In the first two rows the initial odd run supplies
the factor 2 in the denominator. The odd denominator divides the initial
y and D(R), hence divides every next y. Endpoint integrality and the full
output parities therefore follow as in section 1. The donor is positive:
in row one y is a positive multiple of 14 and X>=10; in row two it is a
positive multiple of 34 and X>=32; in row three y is a positive multiple
of 113 and X>=74. Boundary clocks are identical, so L(X)=cL(n). These
conditional classes exclude the global minimum. If d_i tends to infinity,
they are also conditional H1 exclusions.

The third row is an explicit repair of extending (2) across a change of
parse. Before grouping, the two stretches R_0=00 and R_1=0 have deposits
3 and 1, with prime-to-6 gcd one. Grouping the intervening run 1^3 gives
R=00 1^3 0, deposit 113. The source tape

    prod_i 1^d_i 00 1^3 0

admits the 75/113 scaling to prod_i 1^d_i 0 1^3 00 when 113 divides n+1.
The scale need not hold at the old internal boundaries. Thus a fixed-parse
gcd theorem is not an all-parse obstruction. Bounded grouped words and
unbounded outer runs retain the H1 hypothesis.

Each row has an exact eight-stretch integer witness, with depths 3 through
10, constructed by the full dyadic cylinder and the native congruence.
The script checks all input/output parities, boundary scales, positivity,
the smaller initial source and equal complete clocks. It does not assert
that an infinite ordinary tape exists.

## 4. A modular return is an additional obligation

Grouping does not by itself force the chosen q to divide another boundary
y. A word-level counterexample to that inference is already visible for
q=7 and R_i=0. Modulo 7,

    y_{i+1}=4*5^d_i*y_i+4.

Start y_0=0, choose d_0=6, d_1=10, and thereafter positive multiples of
6 tending to infinity. Then the boundary residues are

    0,4,1,1,1,... .

There is no positive-time return to zero. Every finite portion admits the
initial q=7 guard together with its dyadic word by CRT; this is a formal
modular obstruction, not an ordinary infinite divergent counterexample.
An actual-source return theorem, another selected divisor, or a different
descent is still required. The rational grouped classes survive their first
test; the proposed automatic modular recurrence does not.

## 5. Native controls and executable records

For 3x-1 use y=x-1 and the negative of D(R), with the actual native
guards q | n-1. Its cycles through 1,5,17 have clocks 3/2,9/8,
2187/2048 and completion zero, so the strict positive-L descent argument
does not exclude them.

For 5x+1 use y=x+1/3 and D_5 with 5 replacing 3 in the deposit. The first
two rows' native prices become 7/10 and 49/46; the latter is expanding.
Ordinary admission is checked in x, not just in y. The cycles through
1,13,17 have clocks 25/32,125/128,125/128 and infinite completion, outside
the finite-L hypothesis. No sign or multiplier is transported silently.

The shared evidence recomputes the fractional-state and denominator
censuses and replays the complete finite integer histories of all three
rational classes. It also checks the exact modular nonreturn recurrence.
The finite tapes do not assert an ordinary infinite realization.
