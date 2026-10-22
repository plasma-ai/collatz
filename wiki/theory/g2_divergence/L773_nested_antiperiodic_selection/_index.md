---
name: theory/g2_divergence/L773_nested_antiperiodic_selection
desc: |
  L773: a nested two-channel construction gives a computable aperiodic
  sign source and an uncountable class with bounded signed-agreement
  scores. At unbounded actual full and untrapped jumps, four-term
  integral kernel polynomials have height one and sum four.
tags: []
sources: []
id: L773
statement: |
  Use the nested sign-source construction and good-stage conditions
  specified below. Set alpha=128/243, beta=log_2(243/128), a_0=1,
  F(X)=sum_{j>=0} a_j X^j, and
  M_r[i,k]=a_(2r+1+i-k), 0<=i<r, 0<=k<=2r.
  Let E_r be the maximum of 7R-beta(i+k) over i,k,R>=1 and both
  signs sigma with a_(i+j)=sigma*a_(i+k+j) for 0<=j<R and
  i+k+R-1<=3r. Linear complexity L_g(N) is over F_5 on the first
  N terms g_2,...,g_(N+1), where g_j=a_j-a_(j-1).
  (a) Every output of the construction has, at each stage n with
  s_n=L_n+M_n, the integer polynomial
  Q_n=(1+X^(2L_n))(1+X^(2M_n)) in ker_Z M_r for every
  s_n<=r<=2s_n. Its degree is 2s_n, height is one, and Q_n(1)=4.
  (b) At each good stage, let D_n be the reduced denominator degree
  over F_5 of its anti-periodic reference series, and let m_n be the
  first input length at which its difference complexity reaches D_n.
  Then 2s_n<m_n<=4s_n; this is a jump of the actual source.
  The level r_n=ceil(m_n/2) is full and untrapped over F_5, and
  Q_n supplies integral escape modulo both 5 and 23 at that level.
  (c) Under independent fair choices of all fresh seed signs, almost
  surely E_r is bounded over all r, and every sufficiently late
  stage is good. Thus almost surely a is not eventually periodic
  and the same unbounded levels r_n eventually satisfy E_(r_n)<r_n/10.
  (d) Put N_cut=47775744. The set G of seed assignments for which
  every stage is good and no signed agreement with endpoint
  N>=N_cut satisfies 9R>N+1 has positive probability and gives
  uncountably many distinct sources. It contains the computable
  source specified by the conditional-expectation algorithm in
  _proof.md. Every source in G has E_r<=7(N_cut-1) for all r,
  and r_n is qualifying whenever r_n>70N_cut, in particular for
  n>=3. (e) Every output that is not eventually periodic has
  F(alpha) irrational in Q_2.
  These are statements about the specified source class, not all
  sources with eventual E_r<r/10.
status: proved
tier: 0
lean:
depends_on: [L797]
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T18:19:12Z
---

# theory/g2_divergence/L773_nested_antiperiodic_selection

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L773_nested_antiperiodic_selection/_proof|_proof]]: Proof of L773: nested anti-periods give literal integral selectors;
finite-field denominator degrees place actual jumps, a graph on
independent seed labels bounds every long signed agreement, and
effective summable tails yield a computable source.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The infinite
construction is proved in [_proof.md](_proof.md). Its arithmetic,
probability and computability conclusions have no independent review.
The finite evidence tests one literal qualifying window; it is not the
proof of the infinite assertions.

**Significance.** The construction supplies the height, actual jump,
fullness, nontrapping and escape properties together for a class inside
the signed low-collision residual. It gives both an explicit computable
member and an uncountable family. The general selector-height problem
and L528 remain open.

**Conventions and construction.** A source is *aperiodic* here when it is
not eventually periodic. Indices of the interleaved source start at one:

```text
a_(2j+1)=b_j,   a_(2j+2)=c_j,   j>=0;   a_0=1.
```

Start with retained length K=0. At stage n>=1, take the first pair of
positive integers (A,B), ordered by increasing A+B and then increasing A,
such that, with L=11^A, M=2*7^B and u=min(L,M),

```text
5L>=4M,   4L<=5M,   u>=max(1000K,49^n).
```

Set s=L+M and T_old=K/2. Keep both old channel prefixes of length
T_old. Extend the b seed to length L and the c seed to length M with
fresh signs. Fill both channels to length 3s using

```text
b_j=(-1)^floor(j/L) b_(j mod L),
c_j=(-1)^floor(j/M) c_(j mod M).
```

Retain the resulting interleaved prefix of length K=6s. This defines
one source from any infinite assignment of fresh signs. The primitive
signs are ordered by stage, b before c, then by increasing seed position.
The probability in the statement is the product probability on these
signs, not the usual independent-sign probability on output coordinates.

Let B(Y) and C(Y) be the stage's seed polynomials, and let Phi denote
the ordinary cyclotomic polynomial reduced modulo five. A stage is
*good* precisely when

```text
gcd(B(Y),Phi_(2L)(Y))=1,   gcd(C(Y),Phi_(2M)(Y))=1  over F_5,
L_g(2u-1)>t,              t=2(L/11+M/7).
```

Its reference series, with the stage's anti-periodic rule continued
forever, starts at a_1:

```text
H(X)=B(X^2)/(1+X^(2L)) + X C(X^2)/(1+X^(2M)).
```

D_n is the degree of its reduced denominator over F_5. Its difference
series is `((1-X)H(X)-a_1)/X`; the proof shows that this is proper with
the same reduced denominator degree. Linear complexity means the least
order of a constant-coefficient recurrence valid at every position after
the initial terms of that order, including the finite-prefix convention
in the statement.

**Dependency roles.** The valuation and growth inequality of
[[theory/g2_divergence/L797_sign_run_rational_bound/_index|L797 for finite
weighted relation runs]] proves clause (e), at its independently verified tier 1.
Clauses (a)--(d) use elementary counting and the finite-field
linear-complexity jump law, derived in the proof with exact conventions
and source attribution. L798 is a comparison, not a dependency.

**Area frame.** The
[[theory/g2_divergence/_index|g2_divergence area]] contains the arithmetic
realization problem to which this source construction contributes.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic/_index|research
sketch]] composes this selector with the existing candidate seed and
forcing identities, and separates the remaining universal and
non-pair-balanced obligations.

**How to verify.** Read the proof, then run the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic/evidence/_index|literal
window evidence]]. Its full command, exact coverage and failure controls
are stated there. The exhaustive conditional-expectation algorithm is a
computability proof, not an assertion of practical running time.

## Roadmap

The stated construction is proved at author standing. Extending selection
to every source in the low-collision residual, and extending the
realization exclusion beyond pair balance toward P5 and L528, remain
separate research obligations.
