---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/context_rectangles
desc: Two-incidence context rectangles, exact zero examples, a failed mismatch supplier, and the remaining affine selection and scale gaps.
tags: []
sources: []
created: 2026-10-27T12:12:02Z
updated: 2026-10-27T12:12:02Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/context_rectangles

***

Write a primitive positive rational unit cycle as
2^e_i y_(i+1)=3y_i+1, with y_i=n_i/q, K positions,
E=sum e_i, D=2^E-3^K>0 and rho=3^K/2^E. The common reduced
denominator q is prime to six. Let X=max y-min y. Every incoming
and outgoing occurrence of n_i below denotes the same actual vertex.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/_index|weighted
cut construction]] needs both real size and divisibility. Rectangles
provide one explicit way to retain two incidences, but their two missing
inputs are nonvanishing at the available scale and coverage of words
outside that scale. Neither is supplied by counting alone.

## Exact closure and residue identities

Unrolling the incoming rows around the whole closed matching gives

    (1-rho)y_i = sum_(k=1..K) 3^(k-1) 2^-(e_(i-1)+...+e_(i-k)).

For S_i=sum_(j<i)e_j, u_i=3^i/2^S_i, Z=sum_(j<K)1/u_j and
T_i=sum_(j=i..K-1)1/u_j, an equivalent form is

    y_i=(u_i/3)(Z/(1-rho)-T_i).

On an open path following the same word, x_0-y_0=R/(1-rho), where
R=x_0-x_K. The correction need not be integral. With forcing c the
right sides of the closed formulas scale by c. With c=-1 a positive
cycle has rho>1, so positive-forcing contraction estimates do not apply.

If two positions have a maximal common future of length f and exponent
sum s, then

    v2(n_i-n_j)=s+min(e_(i+f),e_(j+f)).

The first unequal outgoing valuations give the minimum, and every
preceding common edge adds its exponent. A common past of length h
gives v3(n_i-n_j)>=h. Equality holds if the first unequal incoming
exponents have opposite parity. Binary exponent words satisfy this last
condition; arbitrary words need the exact residue computation instead.

For arbitrary positive exponents the incoming formula is

    y_i = sum_(k=1..h) 3^(k-1) 2^-B_(i,k) mod 3^h,
    B_(i,k)=e_(i-1)+...+e_(i-k).

In cleared coordinates multiply the residue by q. This follows by
iterating the incoming row h times: the remaining predecessor term
has a factor 3^h. Thus no assumed exact ternary valuation is necessary.
For multiplier five the same identity uses powers of five.

## The rectangle consumer

Take four distinct positions (a,b,c,d). The pairs (a,b),(c,d) share
past windows of length h; (a,c),(b,d) share future windows of length f,
with exponent sums s,s'. Require two distinct past labels and two
distinct future labels. Put Q=n_a-n_b-n_c+n_d. Then

    M=2^(min(s,s')+1) 3^h divides Q.

Indeed the row differences are 3^h-divisible, and the column
differences are respectively 2^(s+1)- and 2^(s'+1)-divisible. This
retains both incidences of each of the four vertices. Unequal exact
valuations within either pair of differences certify Q!=0.

Transporting the common futures yields

    |Q|/q <= (2^s+2^s') X / 3^f.

Consequently 2*3^(h+f)>(1+2^abs(s-s'))X suffices for |Q|<qM.
The more conservative condition

    3^(h+f)>2^abs(s-s')X

defines the class C used here. For a nonzero Q on an ordinary integer
source, M|Q and |Q|<M are incompatible. For Q=0 they are compatible:
the integer floor is a consumer, not a nonvanishing theorem.

A simple bipartite context graph with m past labels and n future
labels and no C4 has at most n+m*sqrt(n) edges. Counting pairs of
neighbors proves this bound by Cauchy--Schwarz. A repeated label cell
instead gives a two-sided pair. For binary words and K>=16, the
choices h=floor((log2 K)/2)-1 and f=floor(log2 K)-1 make the upper
bound at most K/2+K/(2*sqrt(2))<K. Omitting the two constant shifts
would give only an upper bound of 2K. Even the valid count provides
no relation between 3^(h+f) and the actual spread X.

## A false supplier and its live repair

[[theory/g0_cycles/L2584_context_mismatch_supplier/_index|L2584 refutes
the assertion that membership in C supplies a mismatched rectangle]].
Its seventeen-state word has exactly one qualifying rectangle, with
equal dyadic valuations on the two column differences and equal
ternary valuations on the two row differences. Nevertheless that
rectangle is nonzero and has normalized core below one.

Unroll the literal rows from a positive anchor x. Each vertex is
(3^i*x+B_i)/2^S_i. A four-value form becomes alpha*x+beta. After
clearing powers of two, the least orbit index has the unique smallest
3-adic valuation, so alpha!=0 for four distinct positions with signs
plus or minus one. If alpha*beta>=0, the form cannot vanish for x>0.
For L2584's tuple the form is

    -(1315845*x+1137381)/524288.

This repairs the actual counterexample without assuming q>1. It does
not prove that some sign-certified rectangle is always available in C.
The sign test is sufficient, not necessary: nonzero forms can have a
positive zero root at every cyclic anchor. Selection among all
rectangles, rather than certification of one arbitrary form, remains
the live question.

The integer open lift starting at 51168412113125023 and ending at
49232669776232095 has the same word, full ranks and vertex residues
modulo 2^16*3^8. It retains the tuple valuations (13,1), but its
tuple core is 5225472403457. The exact return defect is
1935742336892928. Thus the nonvanishing certificate transfers to
this path; the small-size bound from actual closure does not.

## Exact zeros and a restricted arithmetic handler

The primitive binary word

    (1,1,2,2,1,2,2,2,2,1,2,2)

has q=1753 and reduced numerators

    (6703,10931,17273,13393,10483,16601,12889,10105,8017,
     6451,10553,8353).

Here n_1+n_7=n_4+n_10=21036. The rectangle (1,10,4,7) has
h=f=3 and s=s'=5, and lies inside the conservative size regime.
Thus neither primitivity nor binary exponents prevent at-scale zeros.

After rotation this example is AABB, with A=(1,2,2), B=(2,2,1).
[[theory/g0_cycles/L2585_repeated_equal_gain_blocks/_index|L2585
excludes unit integer cycles of the entire A^r B^r family]] by a
carry-divisibility argument independent of rectangle nonvanishing.
It does not classify all exact zeros. The block pattern

    A A A B A B B B A B

gives a primitive K=30, E=50 word with q=47903339 and
y_0+y_15=y_3+y_18=12. No cyclic rotation has an A'^r B'^r
representation with distinct equal-length, equal-total blocks and
r>=2. The pattern is complementary after five blocks; opposite
boundary sums obey the same contraction with constant forcing
C_A+C_B=60, so their closed value is 60/(32-27)=12.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/block_compression|block
interval repair]] handles all patterns over this particular alphabet.
A general decomposition of every zero rectangle into a useful small
block alphabet is open. Arbitrary positive-exponent words, including
coprime length/total fixtures, need a different scale argument.

## Why the scale gap remains

Localizing the triangle bound to the four actual vertices improves some
fixtures but cannot repair a universal four-value supplier:
[[theory/g0_cycles/L2185_all_rank_four_value_obstruction/_index|L2185
already rules out every balanced four-value detector on its retained
primitive word]]. Long repeated one-runs need not supply a modulus
comparable to the full spread either.

For higher arity, separate perfect matchings of positive to negative
terms at the two primes give a valid modulus: divisibility of every
matched difference by 2^a in one matching and 3^b in the other implies
divisibility of the balanced total by 2^a3^b. But on the retained
six-value L2185 witness, positive indices (8,9,15598) and negative
(0,1,15600), the best matching valuations are only (3,2), whereas
the total has valuations (18,4). A supplier needs collective carries
beyond pair matching and a simultaneous closed size estimate.

An explicitly nonlinear repair uses distinct ranks i<j<k<ell and
P=n_k*n_ell-n_i*n_j>0. Its exact product row is

    2^(e_i+e_j)y_(i+1)y_(j+1)=9y_i*y_j+3(y_i+y_j)+1.

The ordinary integer floor is core(P)>=1; after unit normalization it
is compared to q^2. The full seventeen-state fixture has no detector
among its 2380 rank-separated products. This refutes that particular
universal quadratic supplier, not all nonlinear integer polynomials.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/coupled_intervals|record-phase
height construction]] replaces full spread by a smaller global bound.
Its own counterexamples show why selecting independent residue classes
still omits the common starting value. The two live links are therefore
a rectangle selector with a zero handler inside C, and a genuinely
coupled arithmetic comparison outside it.

**Standing and evidence.** These are author-recorded derivations and
explicit counterexamples. The shared `evidence/main.py` checks the
retained words, zero identities, mismatch failure, affine repair, open
lift, block counterexample and interval constructions. It does not
establish either uniform supplier or L526.
