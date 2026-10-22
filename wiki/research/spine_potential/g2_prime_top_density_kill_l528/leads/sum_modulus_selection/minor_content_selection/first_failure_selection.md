---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/first_failure_selection
title: Selecting the first recurrence failure
desc: |
  An actual low-collision window forces every escape and full span above
  rate five. A first recurrence failure selects a later actual level
  with an integral escape. Long exact prefixes suffice without minimality;
  their occurrence and the weighted first-failure budget remain the
  source-arithmetic alternative to prove, at the fixed rate c=9/2.
tags: []
sources: []
created: 2026-10-20T23:49:06Z
updated: 2026-10-20T23:49:06Z
---

# Selecting the first recurrence failure

***

**Standing.** Elementary author arguments and exact finite evidence by
Plasma AI, tier 0. [[theory/g2_divergence/L803_actual_jump_height_separation/_index|L803]]
is an all-witness obstruction at one actual qualifying level and an
integral selector at a later actual qualifying level of the same word.
[[theory/g2_divergence/L804_first_failure_modular_selector/_index|L804]]
proves the conditional construction for minimal recurrences.
[[theory/g2_divergence/L805_long_prefix_first_failure_selector/_index|L805]]
removes minimality under a long exact prefix hypothesis, retaining the
explicit uniform rate c=9/2. No universal source-arithmetic alternative
is proved.

## Target and revised editable sketch

Keep the [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/_index|main
sketch's]] original coordinates, difference convention and prime:

```text
M_r[i,k]=a_(2r+1+i-k),  0<=i<r, 0<=k<=2r,
g_n=a_n-a_(n-1), n>=2,
L_g(N_1+1)>L_g(N_1), r=ceil((N_1+1)/2).
```

A qualifying level has full and untrapped ranks over that same p in
{5,23} and E_r<r/10. In E_r, the signed agreement is
a_(i+k+j)=sigma a_(i+j), 0<=j<R, with i,k,R>=1 and
i+k+R-1<=3r; k is the separation, and both signs are scanned.
The objective remains a full rational span or an integral modular
escape of height at most2^((9/2)r), at unbounded actual qualifying
levels of each source. It never required the bound at every level.

The first two links are held, at author tier0:

1. [[theory/g2_divergence/L802_integral_anchor_completion/_index|Integral
   anchor completion]] gives a short full rational span when its actual
   image-generation and full-anchor height budget (AC) holds.
2. L805 selects the first failure after a long exact recurrence prefix
   and constructs an integral modular escape at the resulting actual level when its
   explicit triangular budget holds. It supplies all same-level ranks
   as part of the construction.

The source-arithmetic link still owed is a disjunction: every source
in the remaining class must have either unbounded actual levels with
the AC budget, or unbounded recurrent prefixes whose first failures
meet L805's budget. The recurrence need not be minimal; its order allowance
must bound both its connection degree and its numerator degree plus one,
and the prefix length must be at least twice that allowance.
The bounded-weight version is a sufficient special
case; the weighted version allows the recurrence weight to grow with
the selected level. Neither disjunct is inferred merely from low
signed collision, large common content, or many short directions.

For a source that is not eventually periodic and is eventually
low-score, unbounded input prefix lengths force unbounded finite first
failures, and hence unbounded qualifying selected levels. If the score
is instead high at unbounded levels, the separate held
[[theory/g2_divergence/L797_sign_run_rational_bound/_index|L797]]
branch applies at its author standing. This is a conditional reduction
of the height link, not a solution of the disjunction, P5 or L528.

## A qualifying obstruction to every all-level construction

Interleave fifteen literal period509 sign channels and one period-four
channel (1,1,1,-1). At r=8191 the exact recurrence is

```text
G=(1-X^8144)(1+X^16+X^32+X^48),  deg G=r+1,
G(1)=0,  ||G||_infinity=1,  ||G||_1=8.
```

The literal certificate has an actual F_23 jump at N_1=16380,
complexities8190 to8191, window ranks8191 and8192, and a complete
signed scan with E_r<14630/250<r/10. It checks every hypothesis before
using the integer quotient. The supplied recurrence has r independent
height-one shifts in the kernel, all with sum zero.

Monic division identifies the whole integer kernel with those shifts
plus ZR, where R is the primitive relation of degree below8192.
The reconstruction gives

```text
||R||_infinity=|R_40|,  bit_length(|R_40|)=41023,
R(1)=17 modulo23,
sum_k |[X^40](X^k mod G)|=258, 0<=k<=2r,
|R_40|>258*2^(5r).
```

Every full rational spanning family has a member with nonzero R
coordinate. Every modular escape has such a coordinate as well.
The complete remainder row therefore makes both heights strictly
larger than2^(5r). Conversely R and the r shifts form an integral
basis of height below2^41023. This is an all-witness lower bound in
the original coefficients, not a large pivot, a bad choice of anchor,
or a height product missing the last direction.

**Post-mortem of all-level anchor completion.** L802's completion
identity remains valid, but no choice of valid anchors, image clearing
and full anchor relations can give an AC bound below2^(5r) on this
window. Every such choice would construct a forbidden full span.
Changing the anchor chart or allocating a larger fraction below rate
five cannot repair an all-level statement. The original unbounded-level
A4 hypothesis is not refuted: a finite obstruction does not control
which later levels may be selected. The replacement tests the recurrence's
first failure and proves eligibility at that new level.

## First failure creates an integral pivot

Let F=sum a_n X^n and let G be integral with 1<=deg G<=L+1,
L>=1, G(1)=0 and constant coefficient a unit modulo p in{5,23}.
Suppose m>=2L and

```text
[GF]_n=0, L+2<=n<=m+1.
```

Let N>=m+2 be the first later nonzero coefficient and suppose it is
a unit modulo p. The polynomial C=G/(1-X) supplies an order allowance
L; minimality is unnecessary. L805's cross-polynomial argument gives
L_g(N-2)<=L<N-1-L<=L_g(N-1), so N_1=N-2 is an actual jump. Set

```text
r=floor(N/2), s=2r+1-N in {0,1},
d_j=[GF]_(N+j)/2, d=d_0, D_0=|d|, W=||G||_1.
```

The columns X^(s+j)G, 0<=j<r, lie in the allowed degree range. Their
image under M_r is2D, where D is lower triangular Toeplitz with entries
D[i,j]=d_(i-j), diagonal d and determinant d^r. All entries are integers:
the letters are odd and G(1)=0. For h=M_r e_0 and v=adj(D)h,

```text
Q=2d^r-X^s G sum_(j=0)^(r-1) v_j X^j                 (FF)
```

is integral, M_rQ=0 and Q(1)=2d^r. A diagonal prime to p gives both
full rank and a modular escape. No real solution is waiting for a
denominator to be cleared.

For W<=16 the diagonal automatically satisfies0<|d|<=8. L805 gives
||Q||_infinity<=2W^r<=2^(4r+1)<=2^((9/2)r). If W<=8 and the
initial coefficient is nonzero, both modular units are automatic over5.
For W<=16 they are automatic over23; over5 they must be checked.
The bounded-weight case certifies actual-level selection past an
intrinsically bad window. Its relation to the existing rational-value
criterion, including the weighted case below, is stated explicitly
after that budget.

## A budget allowing growing recurrence weight

The triangular formula can use the actual ordered discrepancies.
One sufficient predicate, proved in L805 without minimality, is

```text
r>=4, 1<=D_0<=16, W^2<=2^r,
T_0=0,
T_i=16T_(i-1)+|d_i|D_0^(i-1)<=16^i-D_0^i,
                                              1<=i<r.  (T16)
```

The integer recurrence

```text
u_i=d^i h_i-sum_(j=1)^i d_j d^(j-1)u_(i-j),
v_i=d^(r-i-1)u_i
```

then satisfies |u_i|<=16^i and |v_i|<=16^(r-1), so

```text
||Q||_infinity<=2D_0^r+W16^(r-1)<=2^((9/2)r).
```

The number16 is an explicitly sufficient base with a proved remaining
height allowance, not a fitted local primitive-growth law. The estimate
charges every ordered discrepancy. Small dense controls cover weights18
and32, both parities, nonunit diagonals and the endpoint D_0=16;
corrupting an early or later partial sum is rejected. Finite success
does not establish that T16 occurs for every source.

**Scope check against the existing relation-run bound.** Neither
case of L805 is a new rational-value exclusion class. Reverse G at
index L+2 to obtain a relation with largest position L+2 and a
right-maximal zero run of length R=N-L-2. Its first nonzero value
is2d, with 2-adic valuation at most5. L797 already applies. Since
L<=r-1, N>=2r and beta<1, its logarithmic left side is greater than

```text
7R-beta(L+2)-log_2 W >6r-8-log_2 W.
```

In case (A) this is at least6r-12; in case (B) it is at least
(11/2)r-8. Unbounded selected levels already contradict a fixed
rational value without the T16 inequalities. The extra result proved
here is the quantitative **integral selector**, the actual-jump
certificate and its same-level SM interface. The weighted version
enlarges that selector's explicit input range beyond constant weight;
it does not enlarge the known rational-value exclusion range.

**Post-mortem of using the first-failure theorem as a universal
solution.** The conditional construction does not force its own
exact recurrence prefix or budget. Reading L797 at its full weighted
statement shows that classifying sources already supplying this input
would repeat a held exclusion. The unresolved work must instead force
the alternative from the difficult source class, or find a direct AC
bound there. The finite all-witness obstruction justifies selecting
levels and rejects all-level anchor repair; it supplies no such inverse
implication by itself.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/transient_selection|transient
test]] shows why a minimal-degree extraction is too restrictive. Its
qualifying r=8192 window still forces all last directions above2^(5r),
but the finite complexity8192 is larger than the unique connection
degree8191. A long exact prefix eliminates that false identification:
L805 accepts the recurrence and gives a later qualifying r=12288
selector of height383. A short-prefix control at length2L-1 has a
first failure without a jump, so the length condition must be retained.

The discriminator concerns integer content: can a large unavoidable
last direction be turned into an exact integer prefix pair with
controlled weight and a sufficiently long prefix, whose **first**
failure has the unit and ordered budget T16, or does the source retain
unbounded AC levels? Numerator and connection degrees are bounded
separately by the order allowance. Nonminimal multiples are permitted.
Testing just a determinant, many short kernel vectors, or the mean
discrepancy would not decide it. A failure of T16 at one candidate
would defeat that construction at that selected failure, not the
universal selector. A positive unbounded conclusion still needs an
argument forcing one of these two arithmetic events along each source.

## Exact later window and same-level SM(a)

Continue the literal channels and flip a_24574. At this first failure
[GF]_24574=-2. The selected level is r'=12287, with actual jump
N'_1=24572, old complexity8191 and new complexity at least16382.
The triangular matrix has diagonal-1. Exact integer reconstruction
gives

```text
||Q||_infinity=385, Q(1)=-2, deg Q<=2r'.
```

Both ranks r',r'+1 are certified over23, all integral kernel equations
are checked, and the complete new scan gives E_(r')<14630/250<r'/10.
The literal word, Q, complete quotient row, exact coefficient and
reconstruction are retained on L803's evidence page. No discovery
cache or private input is needed.

Changing the selected level precedes the SM application. At every
level produced by the general theorem, Q, the prime, the actual jump,
the ranks and the required coefficient window all refer to that same
unshifted r. Under the held candidate U/I.5/SM0 interface for a fixed
positive realizer z, F_2=A/230, A=-27(115z+154), and A/2 is an
integer prime to115. The fixed c=9/2 makes

```text
2^(21r+8)>(|A|+230)(2r+1)(2r+2)2^((9/2)r)243^(2r)
```

hold eventually: 243<2^8 leaves2^(r/2+8) against a fixed quadratic.
SM1 then forces (A/2)N_Q=115N_P and SM2 gives115|Q(1). The actual
integer Q of (FF) has sum prime to its selected p in{5,23}, a contradiction.
This is SM(a), with no saturation or arbitrary-height lifting step left. The AC branch
still uses the already stated SM(b) fullness and saturation argument.

All consumer premises keep their candidate author standing. A proof
that AC or first-failure budgets occur at unbounded levels is still
missing. This finite comparison supplies neither that universal
implication nor a new full Collatz conclusion.
