---
name: theory/g2_divergence/L773_nested_antiperiodic_selection/_proof
desc: |
  Proof of L773: nested anti-periods give literal integral selectors;
  finite-field denominator degrees place actual jumps, a graph on
  independent seed labels bounds every long signed agreement, and
  effective summable tails yield a computable source.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T18:19:12Z
---

# theory/g2_divergence/L773_nested_antiperiodic_selection/_proof

***

Use the construction and notation of the
[[theory/g2_divergence/L773_nested_antiperiodic_selection/_index|claim]].
All probabilities below are on the fresh independent seed signs.

## The schedule and the integral polynomial

The schedule search terminates. The number log(11)/log(7) is irrational
by unique prime factorization. Density of its integer multiples modulo
one gives arbitrarily large positive A,B with
`11^A/7^B` in the interior of `[8/5,5/2]`. This is exactly the required
ratio interval for `L/M`. The additional lower bound on u excludes
only finitely many pairs. Here the density fact is the elementary
irrational-rotation fact: the pigeonhole principle gives arbitrarily
small nonzero rotation increments modulo one, whose successive
multiples meet every fixed open interval.

The first pair is L=121, M=98. At every stage

```text
T_old<=u/2000,   s<=9u/4,   3s/u<=27/4<7,   gcd(L,M)=1.
```

Thus an old channel prefix fits inside both new seeds, and each seed
position occurs at most seven times in the filled channel. Also
`LM>=u^2>27u/4>=3s`, since u>=49. Retained lengths increase without
bound, so every coordinate is eventually fixed and remains fixed.
Each fresh sign occurs as an actual retained coordinate. The map from
primitive signs to sources is therefore injective.

Let

```text
Q=(1+X^(2L))(1+X^(2M)).
```

On the odd channel the shift by 2L reverses sign; on the even channel
the shift by 2M reverses sign. Pairing terms in the four-term product
therefore gives

```text
[QF]_j=0   for 2s+1<=j<=6s.
```

Every index used is positive and within the retained prefix. For
`s<=r<=2s`, the interval `[2r+1,3r]` is contained in that interval
and `deg Q=2s<=2r`. The four exponents are distinct because L is odd
and M is even. Hence Q is integral, has height one and sum four, and
belongs to every specified integer kernel. This proves (a).

## Locating a genuine jump

All polynomials in this section are over F_5. For L=11^A, the top
cyclotomic factor of `1+Y^L` is `Phi_(2*11^A)`, of degree `10L/11`.
It has two irreducible factors, each of degree `5L/11`. For
M=2*7^B the top factor of `1+Y^M` is `Phi_(4*7^B)`, of degree
`6M/7`, with two irreducible factors of degree `3M/7`.

Here is the field calculation. The Frobenius orbit of a primitive
m-th root has length `ord_m(5)`, so each irreducible factor of Phi_m
has that degree when 5 does not divide m. Directly,

```text
ord_11(5)=5,   v_11(5^5-1)=1,
ord_7(5)=6,    v_7(5^6-1)=1.
```

If `x=1+c*p^h` with p odd and p not dividing c, binomial expansion
gives `v_p(x^p-1)=h+1`. Induction, together with reduction modulo p,
therefore gives

```text
ord_(11^A)(5)=5*11^(A-1),
ord_(7^B)(5)=6*7^(B-1).
```

Adding a factor 2 to the first modulus or 4 to the second does not
change these orders. The degree and factor counts follow.

At a good stage, these top factors survive cancellation by B and C.
Substitution `Y=X^2` doubles the reduced denominator degrees: a
Bezout identity shows that coprime polynomials in Y remain coprime
after this substitution. Moreover `1+X^(2L)` and `1+X^(2M)` are
coprime. Indeed a root of the first has multiplicative order with
2-adic valuation two, whereas a root of the second has order with
2-adic valuation three. The characteristic divides neither exponent.

Consequently the denominators of the two summands of H cannot cancel
each other. Their reduced product has degree D with

```text
D_0=2s-t<=D<=2s,   t=2(L/11+M/7).
```

H is proper. If H=N/D_pol in lowest terms, its difference series is

```text
((1-X)N-a_1 D_pol)/(X D_pol).
```

The numerator is divisible by X and has degree at most `deg D_pol`;
after division it is proper. No factor of D_pol divides X or 1-X,
because `D_pol(0)!=0` and `Q(1)=4!=0`. Thus the difference series
has the same reduced denominator degree D.

A proper rational series with reduced denominator degree D has
finite complexity D by input length 2D. The denominator supplies
order D. A competing recurrence of order ell<D would supply
`Q'G-P'=O(X^(2D))`, with `deg Q'<=ell` and `deg P'<ell`.
After cross-multiplication the numerator has degree less than
D+ell, hence less than 2D, and vanishes to order 2D. It is zero.
Reducedness then forces the degree-D denominator to divide Q',
which is impossible. This argument uses the recurrence from its
first required position, not an eventual recurrence.

Write L_g(N) for the complexity of `g_2,...,g_(N+1)`. At a
strict jump at input length m, the finite-complexity jump law is

```text
L_g(m)=m-L_g(m-1),   2L_g(m-1)<=m-1.
```

Here is a derivation, including the finite-prefix convention. For a
sequence `S=sum_(j>=0)y_j X^j`, an order L recurrence for its first n
terms is a polynomial C with C(0)=1, deg C<=L and
`CS-P=O(X^n)` for a polynomial P of degree less than L.
Suppose its next discrepancy `d=[CS]_n` is nonzero. If Q of order
ell works through the next term, with numerator R of degree less
than ell, then

```text
QP-CR=-d X^n+O(X^(n+1)).
```

Its degree is at most L+ell-1. Thus every next recurrence has
`ell>=n+1-L`. Complexity is also nondecreasing.

To attain the resulting bound, maintain a current minimal C and,
after the first nonzero input, a saved recurrence B of order L_B
which was valid just before an earlier nonzero discrepancy
`b=[BS]_h`. Maintain

```text
L=h+1-L_B.
```

If the first nonzero input is y_h, its complexity is h+1:
an order at most h cannot produce it from the preceding zeros.
One may take current C=1 of formal order h+1, saved B=1 of
order zero, and b=y_h. This initializes the invariant. A
polynomial may have degree smaller than its formal recurrence
order; the recurrence is required only after that many initial
terms.

At any later input position n with nonzero discrepancy d, put

```text
L_new=max(L,n+1-L),
C_new=C-(d/b) X^(n-h) B.
```

Its degree is at most L_new, because
`n-h+L_B=n+1-L`. For `L_new<=k<n`, the coefficient of CS
vanishes, while the shifted BS coefficient has index between
L_B and h-1 and also vanishes. At k=n the correction cancels
d. Hence C_new is valid through input length n+1, with order
L_new. The preceding lower bound and monotonicity make this
order minimal. If it is larger than L, save the old C as B
and set h=n, b=d, L_B=L; the invariant becomes
`L_new=n+1-L_B`. Otherwise retain the saved data. A zero
discrepancy requires no change. Induction proves the jump law.

This is the usual synthesis argument of Massey, *Shift-register
synthesis and BCH decoding*, IEEE Transactions on Information Theory
15 (1969), 122--127, Theorem 2 on printed page 124 and its derivation
on pages 122--124
([primary paper](https://crypto.stanford.edu/~mironov/cs359/massey.pdf)).
The source statement and relevant derivation were inspected; the
argument needed here is given above. These are also the
same complexity and indexing conventions as the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|sum-modulus
lead's Lemma J2]].

Put N_init=2u-1. The ratio bound gives `t<=83u/154`, so
`D_0>=4u-83u/154>N_init`. Let m be the first length at which
the reference difference complexity reaches D. It is a strict jump,
and `m<=2D`. Since `m>N_init`, goodness and monotonicity give
`L_g(m-1)>t`. Therefore

```text
m=D+L_g(m-1)>D_0+t=2s,   m<=2D<=4s.
```

The actual source and the reference agree through position 6s,
so the jump is an actual jump of the source. Set `r=ceil(m/2)`;
then `s<r<=2s` and `L_g(m)>=r`.

For completeness, this finite jump already proves fullness and
nontrapping, without an aperiodicity premise. If M_r had deficient
row rank, reversal of a nonzero row relation would give
`sum_(i=0)^(r-1) mu_i a_(n-i)=0` for `r<=n<=3r`.
If the ones row were in its row space, the same relation would have
right side one. Let t_0 be the first nonzero mu_i. Differencing
in either case yields an order `r-1-t_0` recurrence for the
difference sequence through length `3r-1-t_0`. Hence

```text
L_g(3r-1-t_0)<=r-1-t_0.
```

But `3r-1-t_0>=2r>=m`, so monotonicity and `L_g(m)>=r`
contradict it. Thus M_r and its ones-row augmentation have ranks
r and r+1. Part (a) supplies the literal integer escape at this
same level, proving (b). No modular lifting theorem is needed.

## Good stages have summably small failure probability

Condition on the entire preceding prefix. The remaining seed
coefficients are still independent fair signs.

Divisibility of a seed polynomial by an irreducible factor of degree
d imposes d independent linear conditions on all its coefficients.
Fixing T_old initial coefficients loses at most T_old rank. After
choosing the nonpivot coefficients, each pivot coefficient has at
most one permitted sign in F_5. Thus the conditional probability
of divisibility is at most `2^(T_old-d)`. There are four top
irreducible factors in total, and each has degree at least 3u/7.
Their total failure probability is at most

```text
4*2^(-2u/5).
```

The first 2u output signs all lie in the two seeds. Precisely K of
these signs are already fixed; the other 2u-K are independent.
There are at most `5^t*2^(t+1)` sign strings of length 2u whose
difference sequence has complexity at most t. Choose t recurrence
coefficients, padding a shorter recurrence with zeros, and the
first t+1 signs. The recurrence then determines each later sign
modulo five, with at most one choice in {-1,1}. Therefore

```text
Pr(L_g(2u-1)<=t | preceding prefix)
  <=2^(K+1-2u)*10^t
  <=2^(1-u/5).
```

For the last inequality use `K<=u/1000`, `t<=83u/154`,
`log_2(10)<10/3`, and `47/231-1/1000>1/5`.
As u>=49, the sum of the two failure bounds is at most
`2^(2-u/5)`. Since `u_n>=49^n`, the failures are summable.
The union bound on every tail, tending to zero, shows that almost
surely only finitely many stages fail. No independence between
stage-failure events is asserted.

## Signed agreements at all scales

Attach to each source coordinate its primitive seed label and its
deterministic sign multiplier. The two channels have disjoint labels.
For a specified agreement `(i,k,R,sigma)`, put `N=i+k+R-1`.
A positive score implies

```text
R>beta(N+1)/(7+beta)>9(N+1)/79>(N+1)/9,
```

because beta>9/10. It suffices to control the larger collection of
agreements satisfying `9R>N+1`.

For N at or beyond the first copying threshold, let n be the last
stage with `2u_n+1<=N`, and abbreviate its parameters by L,M,u,s.
Through position N each primitive label occurs at most 7^n times.
Each completed or partial stage multiplies an old label's
multiplicity by at most seven. Positions between the retained
length `N_n=6s` and the next copying threshold have fresh, distinct
labels. The threshold is conservative by one position when the
shorter channel is even; this causes no additional repeat.

Make a multigraph with one edge from the label at i+j to that at
i+k+j for each `0<=j<R`. If k is odd all edges are nonloops,
because their endpoints lie in different channels. If k>N_n,
each edge has a fresh unique endpoint beyond N_n, so again there
are no loops.

In the remaining case write k=2h<=N_n. We have `h<=3s<LM`.
Since gcd(L,M)=1, at least one of L,M does not divide h. Use that
channel. Two endpoints in its filled prefix have different seed
residues. They can carry the same primitive label only if both
residues belong to its old prefix of length T_old: every fresh
residue has its own new label. There are at most 7T_old possible
left endpoints over old residues in the entire filled channel.
An endpoint beyond N_n has a new unique label and cannot form
a loop. Therefore at least

```text
floor(R/2)-7T_old>=R/3
```

of the edges are nonloops. To check the inequality, `N>=2u+1`
and `R>(N+1)/9` give `u<9R/2` and R>=11. Thus the left side
is greater than `(R-1)/2-63R/4000`, which is at least R/3.
This counts intervals crossing the old prefix, the copied part,
and the next fresh part as well as intervals within one part.

After discarding loops the maximum degree is at most `2*7^n`.
A loop-free multigraph with E edges and maximum degree Delta has
`V-components>=E/Delta`: on each nontrivial component with v
vertices, its e edges satisfy `e<=Delta*v/2<=Delta*(v-1)`.
Parallel edges do not invalidate this bound.

For independent fair vertex signs, a consistent signed edge system
has probability `2^(-(V-components))`; choose one sign per connected
component and all others are determined. An inconsistent cycle
has probability zero. The deterministic sign multipliers only
alter the edge signs. Discarding loops only enlarges the event.
Consequently

```text
Pr(the specified agreement)
  <=2^(-R/(6*7^n))
  <=2^(-sqrt(N)/54),
```

where `7^n<=sqrt(u_n)<=sqrt(N)` and `R>(N+1)/9` were used.
For each endpoint N there are at most 2N^2 signed triples to test.
The sum `sum_N 2N^2*2^(-sqrt(N)/54)` converges. The union bound
on tails again shows that only finitely many such agreements
occur almost surely. Agreements before the first threshold are
finite in number.

Every positive-score agreement is among them, so all positive
scores have a finite maximum. This proves bounded E_r over all
r. An eventually periodic source would have arbitrarily long
agreements at a fixed later starting position, contradicting
this conclusion. Intersecting with the probability-one good-stage
event proves (c).

## Effective selection of one source

Let `N_cut=(54*128)^2=47775744`. List two kinds of finite-cylinder
bad event: every stage failure, and every signed agreement with
`N>=N_cut` and `9R>N+1`.

Their total expected count is less than 1/32. For the stages,

```text
floor(49^n/5)>=9+470(n-1),
sum_n Pr(stage n fails)<=2^(-7)/(1-2^(-470))<1/64.
```

The floor inequality holds at n=1 and its successive increments
are at least 470. For endpoints in
`(54j)^2<=N<(54(j+1))^2`, j>=128, the contribution is at most

```text
6*54^6*(j+1)^5*2^(-j).
```

There are `54^2(2j+1)` endpoints, each with at most 2N^2 events.
This gives the displayed loose upper bound directly. Its term
at j=128 is less than 2^(-49), using
`6*54^6*129^5<2^79`. Successive term ratios are at most
`(130/129)^5/2<3/5`. The endpoint tail is thus less than
2^(-47). These two bounds sum to less than 1/32.

Here is a fully specified algorithm, including its stopping rule.
For a finite primitive-sign prefix w of length q let V(w) be the
sum of all conditional bad-event probabilities. Each event is
decidable from finitely many coins: finite polynomial gcd and
linear-complexity tests for a stage, and a finite sign comparison
for an agreement. Its conditional probability can be computed
exactly by enumerating its still-unassigned coins. No efficiency
claim is needed.

For S>=0 and J>=128 use the rational unconditional tail bounds

```text
T_stage(S)=2^(-7-470S)/(1-2^(-470)),
T_end(J)=15*54^6*(J+1)^5*2^(-J).
```

The first excludes stages 1 through S, and the second excludes
endpoint blocks 128 through J-1. Conditioning on w increases any
event probability by at most 2^q, since w has probability 2^(-q).
The same factor therefore bounds the conditional tails.

To compute an upper approximation U_j(w) of V(w) with error at
most 2^(-j), choose the first pair (S,J), ordered by increasing
S+J and then increasing S, for which

```text
2^q (T_stage(S)+T_end(J))<=2^(-j).
```

Compute exactly the conditional probabilities for stages through
S and endpoints `N_cut<=N<(54J)^2`, and add the displayed tail
bound. Both tails tend to zero, so this finite search terminates,
and

```text
V(w)<=U_j(w)<=V(w)+2^(-j).
```

Start with empty w, for which V(w)<1/32. Given V(w)<1/2, compute
U_j(w-) and U_j(w+) at j=1,2,..., using q+1 for their tail
factor. At the first precision for which either is less than
1/2, append minus if its bound is less than 1/2, and otherwise
append plus. Since

```text
(V(w-)+V(w+))/2=V(w)<1/2,
```

at least one child has a strict margin, so the search terminates.
The invariant V(w)<1/2 is preserved. Every coordinate of the
resulting source is computable by running finitely many of these
terminating searches and finite construction stages.

No bad event occurs in this source. If it did, once its finitely
many determining coins were assigned its conditional probability
would be one, contradicting V(w)<1/2. Thus it belongs to G.
This argument uses effective summable tails; it does not assert
that every positive-measure effectively closed set has a
computable member.

The union bound also gives `Pr(G)>31/32`. A countable subset of
the infinite fair-coin space has probability zero. Injectivity of
the source map therefore gives uncountably many distinct sources
in G. For any of them every positive-score agreement ends before
N_cut, so `E_r<=7(N_cut-1)`. Hence the levels r_n are qualifying
once `r_n>70N_cut`. Already n>=3 suffices: `u_1>=49`,
`u_(n+1)>=1000*6s_n>=12000u_n`, and
`s_3>=2*49*12000^2>70N_cut`. This proves (d).

## Irrationality and the scope of the construction

For every stage, part (a)'s longer zero interval gives the
four-term relation at positions

```text
1,   1+2L,   1+2M,   1+2s
```

for at least 4s successive shifts. If this relation never failed,
its coefficient at the largest position is one, so it would give
a fixed recurrence for the sign sequence. There are only finitely
many states of that recurrence in the finite alphabet {-1,1};
the sequence would be eventually periodic. Thus for an aperiodic
output there is a first failure at a finite R>=4s.

The relation has weight four, and its first discrepancy is a
nonzero member of {-4,-2,2,4}, with 2-adic valuation at most two.
The weighted relation bound of
[[theory/g2_divergence/L797_sign_run_rational_bound/_index|L797(a)]]
would, if F(alpha)=u/v were rational, bound
`7R-beta(2s+1)` by a constant depending only on u and v. But

```text
7R-beta(2s+1)>=28s-beta(2s+1)>26s-1,
```

and the stage sizes are unbounded. This contradiction proves (e).
Bounded two-term signed scores are therefore compatible with
unbounded scores for these four-term relations.

The argument constructs particular sources. It neither produces
a selector for an arbitrary source with bounded E_r nor proves
that every such source has these recurrences. Composing it with
the candidate pair-balanced seed identity yields a named-class
realizer exclusion at that identity's author standing. Extension
to all pair-balanced sources, to P5, and to L528 remains open.
