---
name: research/spine_potential/pointwise_slack/failures
desc: |
  Exact scopes of failed compression, positive-flag, interpolation, window
  cancellation and real-tail deductions, with the surviving repairs.
tags: []
sources: []
created: 2026-10-28T02:39:59Z
updated: 2026-10-28T02:39:59Z
---

# research/spine_potential/pointwise_slack/failures

***

Use the [[research/spine_potential/pointwise_slack/_index|integer-path
model and notation]]. These failures concern specific suppliers for the
uniform estimate (T). They do not refute the generalized infinite-path
exclusion, or prove that every method based on trees or linear forms fails.

## Chronological compression loses the individual deficits

For a block [s,t), the positive composed toll is

```text
C_[s,t)=sum_(i=s)^(t-1) 2^(B_i-B_s)3^(E_t-E_(i+1)) C_i.
```

Its last summand gives C_[s,t)>=2^(B_(t-1)-B_s)C_(t-1), so its binary
clock minus log toll is at most K_(t-1)-log C_(t-1).
[[theory/g1_tower/pointwise_slack/L8836_chronological_compression/_index|L8836]]
therefore bounds a row compressed to r chronological blocks by
r*K_max-log M. If r*K_max=o(N), this deficit cannot violate a
fixed-positive-delta local arithmetic estimate, since delta log X>=delta N.
The shared checker verifies the composition on all 32,896 chronological
blocks of the retained 256-edge fixture.

The missing input is a compression retaining the original pointwise
deficits without paying all internal banks again. Nonconsecutive packets
are not excluded by this lemma. Their
[[research/spine_potential/pointwise_slack/trees|exact payments and first
tests]] are separate.

## Positive subset flags are already saturated

Every zero-one form has the prefix representation

```text
sum_i a_i x_i=sum_(j<n)(a_j-a_(j+1))S_j+a_n S_n,
v2(S_j)=B_j.
```

The first nonzero prefix coefficient has absolute value one and picks
the exact binary valuation. A rank argument then gives, for independent
forms, total binary valuation at most sum B_j. The unique least ternary
phase gives the corresponding ternary bound. A nonzero permutation term
in an invertible zero-one matrix and positivity give the lower bound on
the product of its real row sums. Combining these observations gives
[[theory/g1_tower/pointwise_slack/L8838_positive_subset_flag_optimality/_index|L8838]]:
independent positive subset-sum bases at the three places cannot improve
the product M*prod C_i/2^N. The coordinate forms at infinity and three,
and prefix forms at two, attain it.

The proof is universal for this class. The finite checks use invertible
zero-one matrices at 4, 8 and 12 edges and bounded signed coefficients.
For signed coefficients |a_i|<=H with 2H<2^min K_i, the dyadic contribution
can increase by at most (n+1)log(2H). The real product argument does not
extend to signed forms. A signed repair would need to pay coefficient
heights and real cancellations; none is supplied here.

## The explicit Taylor rule expands dimension

Write E=e+2d with e in {0,1}. Then, 2-adically,

```text
3^(-E)=3^(-e)(1+8)^(-d),
(1+8)^(-d)=sum_(q>=0) (-8)^q binom(d+q-1,q).
```

For the toll at i, the tested rule retains ceil((N-B_i)/3) terms to
guarantee N-B_i bits of precision. Its complete integer coefficients
are retained; the truncations are checked against modular inverses.
On the 256-edge fixture, the first toll needs 3590 Taylor terms,
against 257 original leaves, and the largest term has 10897 bits.
Tolls 64,128,254 need 2818,1930,31 terms with largest term sizes
11844,10162,354 bits. On the 120-edge and 80-edge fixtures the first
tolls need 4959 and 4376 terms, with largest term sizes 15327 and
13676 bits.

Thus this truncation does not compress the row or pay its coefficients
within the desired fixed height slack. The obstruction is to this
three-bits-per-term rule. It does not rule out extra divisibility or
a different interpolant. A proposed divided-difference repair must
bound its actual denominators and real coefficient heights; calling
it analytic is not such a bound.

## Fixed windows: a useful consequence without bank cancellation

The fixed-dimensional specialization in
[[theory/g1_tower/pointwise_slack/L8837_subexponential_path_clocks/_proof|L8837's
proof]] gives, for every fixed r and delta>0, a finite c(r,delta) such that

```text
log m_j+delta log m_(j+r)
 >= (rho-delta)(B_(j+r)-B_j)-c(r,delta).                  (1)
```

The outside common gcd is retained before dropping its favorable term.
This is a conditional consequence of the published Evertse Theorem 2,
not a reproof of that source or a uniform assertion in r.

Nonnegative averaging of overlapping windows cannot cancel internal
banks. The coefficient of log m_j is the total weight of windows
starting there plus delta times the total weight of windows ending
there. Every coefficient is nonnegative. Vanishing at all internal
indices forces every used window to be the full [0,n] window. In
particular, if window lengths are bounded by r<n, all weights are zero.
Negative weights do not preserve these one-sided inequalities.

Using the real envelope to pay those positive coefficients does give
the genuine necessary condition log B_j=o(j). For fixed delta<rho/a,
(1) gives B_(j+r)<=Q_delta B_j+A_r with
Q_delta=1+(1+delta)theta/(rho-a*delta), independent of r. First let j
tend to infinity for fixed r, obtaining
limsup log B_j/j<=log(Q_delta+1)/r; only then let r be arbitrarily
large. The constants A_r need not be uniform. The result leaves
slow clocks and does not imply K_max=o(N).

There is also a two-endpoint small-bank consequence. Put
k_j=inf_(i>=j)K_i, which tends to infinity on a target path. For fixed
nonnegative lambda,kappa and 0<delta<rho, choose
r>lambda(1+delta*kappa)/(rho-delta). Only finitely many j can have both
log m_j<=lambda*k_j and log m_(j+r)<=lambda*kappa*k_j: substituting
these bounds into (1) would bound k_j. This does not control one
endpoint in isolation or the large-bank hard regime.

## Real-tail amplification: false guard and valid repair

When u_j has a finite real limit xi, define

```text
epsilon_j=xi*3^E_j/2^B_j-m_j
 =sum_(i>=j) C_i 2^(B_i-B_j)/3^(E_(i+1)-E_j),
epsilon_j=C_j/3^D_j+(2^K_j/3^D_j)epsilon_(j+1).             (2)
```

The condition aD_i>.951K_i+1 bounds the first term by one half but
permits an amplifier almost as large as 2^(.049K_i-1).
[[theory/g1_tower/pointwise_slack/L8839_real_tail_guard/_refutation|L8839's
exact two-edge refutation]] has D=601, K=1000, tolls 1 and 2^950-5,
both guards and floors, and the envelope with c=0. Its finite tail
already exceeds 3.2*10^13. The source is a specified ordinary CRT
integer for this finite counterexample. No admissible infinite
extension is asserted.

The pointwise rate in K_j also needs a future-clock hypothesis. A
two-edge path with D=K=(1000,30), tolls (1,2^28-5), and the source
constructed by the same modular procedure satisfies both floors and
the envelope with c=1. Its finite tail exceeds 2^951/3^1000 by a
factor greater than 7.3*10^8. The checker constructs and checks this
path directly. A constant current-clock estimate is not a consequence
of D_i=K_i alone.

A valid smaller regime assumes D_i>=K_i on the whole tail. Then
2^K_i/3^D_i<=(2/3)^K_i<=4/9 and
C_i/3^D_i<(2/3)^K_i. Summing a geometric majorant in (2) proves
epsilon_j<4/5. The corresponding series defining xi converges as
well, and m_j is its rescaled floor. More precisely,

```text
epsilon_j <= 2^(-(a-.951)k_j)/(1-2^(-(a-1)k_j)),
k_j=inf_(i>=j)K_i.
```

Replacing k_j by K_j requires control such as nondecreasing future
clocks. The original envelope becomes
a(E_j-B_j)+log(u_j/M)<=c. Hence if D_i>=K_i eventually, the integer
E_j-B_j is eventually nondecreasing and bounded above; therefore
D_i=K_i eventually. This identifies a valid special slice and does
not reformulate the whole path model as a fractional-part problem.
No exhaustive claim about classical fractional-part theorems is made.

## Exact open obligation

The failed local deductions have counterexamples or proofs of their
specific limitations. The [[theory/g1_tower/pointwise_slack/L8833_uniform_pointwise_slack/_index|uniform
supplier (T)]] is still unknown. The strongest surviving tree reduction
is to record joins with the actual internal-bank divisors retained.
There is no estimate here making their complete price sublinear in N.
Small finite gains, a positive-subtotal lower bound before gcd credits,
or a separate constant for each number of terms cannot fill that gap.
