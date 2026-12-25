---
name: theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor
desc: |
  The live-time coefficient price L9002 gives the same price at every
  time, at a constant factor C_1^A with 10^67 < C_1 < 10^68 from L3924.
  So L9002 is equivalent to the linear even-step floor at
  c_0 = 1 - log_3 2 and to EXC(gamma) for some gamma; for gamma >= 2,
  EXC(gamma) is L9002 with exponent gamma - 1. Each bounds every orbit.
  All four statements are open; nothing here proves one or bounds the
  number of cycles.
tags: []
sources: []
id: L15001
statement: |
  T is the shortcut map on the positive integers: T(x)=x/2 for even
  x and (3x+1)/2 for odd x. For n>=1 put x_t=T^t(n), let O_t(n) be
  the number of odd terms among x_0,...,x_(t-1), E_t(n)=t-O_t(n) and
  lambda_t(n)=3^(O_t(n))/2^t. Let sigma(m) be the least u>=1 with
  lambda_u(m)<1, or infinity if there is none; the live times of m
  are the integers u with 0<=u<sigma(m). Let b(n) be the bit length
  of n, alpha=log2 3, c_0=1-1/alpha, K=8/(1-2^(-1/40)) and
  C_1=exp(K/3). (a) For every n>=1 and t>=0 there are integers
  0<=s<=t'<=t such that lambda_t(n)<=lambda_(t')(n),
  lambda_s(n)<=1, x_s<=C_1 n lambda_s(n), t'-s is a live time of
  x_s, and lambda_(t')(n)=lambda_s(n) lambda_(t'-s)(x_s). Hence, if
  F is a positive nondecreasing function on [1,infinity) with
  lambda_u(m)<=F(m) for every m>=1 and every live time u of m, then
  lambda_t(n)<=F(C_1 n) for every n>=1 and t>=0. (b) The following
  are equivalent. (i) (L9002) There are C>=1 and A>=1 with
  lambda_u(m)<=C(m+1)^A for every m>=1 and every live time u of m.
  (ii) There are C'>=1 and A'>=1 with lambda_t(n)<=C'(n+1)^(A') for
  every n>=1 and t>=0. (iii) (The floor (LF_c) at c=c_0.) There is
  B>=0 with E_t(n)>=c_0 t-B(1+b(n)) for every n>=1 and t>=0. (iv)
  (EXC(gamma) for some gamma.) There are reals C''>0 and gamma with
  T^t(n)+1<=C''(n+1)^gamma for every n>=1 and t>=0. The constants
  transfer as follows: (i) with (C,A) gives (ii) with (C C_1^A,A);
  (ii) with (C',A') gives (i) with (C',A'), (iii) with
  B=max(log2 C',A')/alpha, and (iv) with (C_1 C'+1,A'+1); (iii)
  with B gives (ii) with (9^B,max(alpha B,1)); (iv) with
  (C'',gamma) gives (ii) with (max(C'',1),max(gamma-1,1)). In
  particular, for every real gamma>=2, EXC(gamma) holds if and only
  if (i) holds with A=gamma-1. (c) Under any of (i) to (iv) every
  positive orbit of T is bounded, so no positive orbit diverges.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L3924, L9002]
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_proof|_proof]]: Reduce a time past the first repeat to one before it by the
lap factor of the cycle, split at the last minimum of the coefficient,
bound the term there by L3924, and read the floor and the excursion
bound off the logarithm of the coefficient and the shifted orbit.

[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/evidence/_index|evidence/]]: Exact checks of the steps in the proof that the clock-free price
L9002 holds at every time and is the floor at c_0 and an excursion
bound: the cycle reduction, the split at the last minimum, the bound
of L3924 at the split, the shifted inequality, the constants, and the
constant transfers on every start up to 20000. The four statements
are open, so no instance of them is tested.

***

**The clock-free price of
[[theory/spine_potential/paid_excursion/L9002_clock_free_source_price/_index|L9002]],
which bounds the coefficient only before its first dip, bounds it at
every time; so L9002, the linear floor of the even steps at the
constant $c_0=1-\log_32$, and a polynomial excursion bound are one
open statement.**

## Statement

$T$ is the shortcut map, $T(x)=x/2$ at even $x$ and $(3x+1)/2$ at
odd $x$, on the positive integers. For $n\ge1$ put $x_t=T^t(n)$, let
$O_t(n)$ be the number of odd terms among $x_0,\dots,x_{t-1}$,
$E_t(n)=t-O_t(n)$, and

$$
\lambda_t(n)=\frac{3^{O_t(n)}}{2^t}.
$$

Let $\sigma(m)$ be the least $u\ge1$ with $\lambda_u(m)<1$, or
$\infty$ if there is none; the *live times* of $m$ are the integers
$0\le u<\sigma(m)$. Let $b(n)$ be the bit length of $n$,
$\alpha=\log_23$, $c_0=1-1/\alpha$,
$K=8/(1-2^{-1/40})$ and $C_1=e^{K/3}$.

**(a)** For every $n\ge1$ and $t\ge0$ there are integers
$0\le s\le t'\le t$ with

- $\lambda_t(n)\le\lambda_{t'}(n)$ and $\lambda_s(n)\le1$;

- $x_s\le C_1\,n\,\lambda_s(n)$;

- $t'-s$ a live time of $x_s$, and
  $\lambda_{t'}(n)=\lambda_s(n)\,\lambda_{t'-s}(x_s)$.

Hence, if $F$ is a positive nondecreasing function on $[1,\infty)$
with $\lambda_u(m)\le F(m)$ for every $m\ge1$ and every live time $u$
of $m$, then $\lambda_t(n)\le F(C_1n)$ for every $n\ge1$ and $t\ge0$.

**(b)** The following are equivalent.

- **(i)** (L9002) There are $C\ge1$ and $A\ge1$ with
  $\lambda_u(m)\le C(m+1)^A$ for every $m\ge1$ and every live time
  $u$ of $m$.

- **(ii)** There are $C'\ge1$ and $A'\ge1$ with
  $\lambda_t(n)\le C'(n+1)^{A'}$ for every $n\ge1$ and $t\ge0$.

- **(iii)** (The floor (LF$_c$) at $c=c_0$.) There is $B\ge0$ with
  $E_t(n)\ge c_0t-B\,(1+b(n))$ for every $n\ge1$ and $t\ge0$.

- **(iv)** (EXC$(\gamma)$ for some $\gamma$.) There are reals
  $C''>0$ and $\gamma$ with $T^t(n)+1\le C''(n+1)^\gamma$ for every
  $n\ge1$ and $t\ge0$.

The constants transfer as follows.

| From | To | Constants obtained |
| --- | --- | --- |
| (i) with $(C,A)$ | (ii) | $(C\,C_1^A,\ A)$ |
| (ii) with $(C',A')$ | (i) | $(C',\ A')$ |
| (ii) with $(C',A')$ | (iii) | $B=\max(\log_2C',A')/\alpha$ |
| (iii) with $B$ | (ii) | $(9^B,\ \max(\alpha B,1))$ |
| (ii) with $(C',A')$ | (iv) | $(C_1C'+1,\ A'+1)$ |
| (iv) with $(C'',\gamma)$ | (ii) | $(\max(C'',1),\ \max(\gamma-1,1))$ |

In particular, for every real $\gamma\ge2$, EXC$(\gamma)$ holds if
and only if (i) holds with $A=\gamma-1$.

**(c)** Under any of (i) to (iv) every positive orbit of $T$ is
bounded, so no positive orbit diverges.

## What it says

**The clock in L9002 costs nothing.** L9002 bounds the coefficient of
a start only at its live times, before the coefficient first falls
below one. Clause (a) shows that any bound of that kind, of any
growth $F$, bounds the coefficient at every time, with the start
enlarged by the fixed factor $C_1$. Deleting whole laps first
takes $t$ to a time $t'$ before repetition without decreasing
the coefficient. At the last minimum up to $t'$, the coefficient
is at most one. The remaining factor is a live-time coefficient
at the site of this minimum. By
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924, whose all-length comparison of a distinct segment bounds that term by C_1 n times the coefficient]],
the term is at most $C_1n$. The factor is large but fixed:
$10^{67}<C_1<10^{68}$, by Section 5 of the proof.

**L9002 is the floor at $c_0$.** Since
$\log_2\lambda_t(n)=\alpha\,(c_0t-E_t(n))$, a polynomial bound on
the coefficient at every time is the floor (LF$_c$) of
[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553]]
at the constant $c=c_0$, the boundary of that claim's hypothesis
$c>c_0$. And a polynomial bound on the coefficient is a polynomial
bound on the orbit, the statement EXC$(\gamma)$ named on
[[theory/spine_potential/L8951_packet_excursion_implications/_index|L8951]],
with the exponent raised by one. For exponents $\gamma\ge2$ the match
is exact: EXC$(\gamma)$ is L9002 with exponent $\gamma-1$. So
EXC$(55/2)$ and EXC$(180)$, the two ends of the packet implications of
L8951, are L9002 with $A=53/2$ and with $A=179$.

**A second route from L9002 to no divergence.** Clause (c) gives the
implication from L9002 to
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
through L3924, which rests on L6000. The card of L9002 records a route
through the stopping bridge L6001, which also rests on L6000, and the
bounded-coefficient exclusion L9001.

**Other prices that reach the floor.** The companion claim
[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_index|L15002 (tier 0) derives L9002 from each of the open prices L8989, L8995, L8996 and L9005]].
With clause (b), each of these prices would also give (ii) to (iv).

**A polynomial envelope for cycles.** Under (iv), a positive cycle
with least element $M$ and largest element $X$ has
$X+1\le C''(M+1)^\gamma$, by (iv) at the start $M$. Under L9002 with
$(C,A)$ this reads $X+1\le(C_1^{A+1}C+1)(M+1)^{A+1}$, with no lap
coefficient or period in the constant.

**On the starts checked.** Over the starts $n\le20000$, the largest
value of $\lambda_t(n)/(n+1)$ is
$3^{33}/(2^{45}\cdot28)=5.6427...$, at $n=27$, $t=45$, and the
largest value of $\lambda_u(m)/(m+1)$ over the live times of every
term of those orbits is the same number, at $m=27$, $u=45$. The ratio
$x_t/(n\lambda_t(n))$ before the first repeat never exceeds $4/3$
there, far below $C_1$.

## What it does not give

- **None of (i) to (iv) is proved.** They are one open statement.
  The claim moves no statement from open to proved.

- **No converse from L529.** Whether no divergent orbit implies L9002,
  or any of (ii) to (iv), is open.

- **Nothing on cycles beyond the envelope.** (i) to (iv) give no bound
  on the number of cycles and do not touch
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
  Every cycle has even steps of density above $c_0$, so each cycle by
  itself satisfies the floor at $c_0$ for some $B$; the finiteness of
  clause (a2) of L13553 is proved only for $c>c_0$.

- **Large constants.** Going from (i) to (ii) multiplies the constant
  by $C_1^A$, which lies between $10^{67A}$ and $10^{68A}$. Going from
  (ii) to (iv) multiplies it by $C_1$, between $10^{67}$ and
  $10^{68}$, and adds one. The size comes from L3924 and is not
  claimed to be needed:
  [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150 (tier 0) counts at most 10 X^(1-eta) terms up to X on a segment of distinct terms, with 10/eta < 200]],
  so by partial summation the reciprocals of the terms sum to at most
  $10/\eta$, and $e^{200/3}<10^{29}$ would serve in place of $C_1$.
  Nothing here uses this.

- **The floor does not keep the exponent.** The exponent is kept from
  (i) to (ii) and raised by one from (ii) to (iv). From (ii) through
  (iii) and back, the exponent returned depends on $C'$ as well.

- **No exact exponent below 2.** For $1\le\gamma<2$, the arrows here
  take EXC$(\gamma)$ only to (i) with $A=1$, the least exponent that
  L9002 allows, and take (i) with $A=1$ back only to EXC$(2)$.

## What was on file and what is new

- [[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page of equivalent forms reports, in its clause (d), that (LF) at c_0 is equivalent to a polynomial bound T^t(n)+1 <= C(n+1)^k]],
  through L3924 and L980, and that each of the two bounds every orbit;
  that is (iii) if and only if (iv) here, and (c) for these two. The
  report has no tier, but it argues both directions with constants.
  From the floor with constant $B$ it bounds the coefficient by
  $2^{\alpha B(1+b(n))}$, and L3924 on a distinct segment then bounds
  the term by $C_1\,4^{\alpha B}n^{1+\alpha B}$. That is the step from
  (ii) to (iv) here: the exponent of the coefficient bound is raised
  by one, at the same constant $C_1$. This card records the equivalence
  as a proof and takes it through (ii), which joins it to (i).
- [[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553 covers the constants c > c_0 only]],
  and its card cites this report for the case $c=c_0$. Clauses (b) and
  (c) give a derivation of that case, from L3924.
- [[research/kills_and_linear_floor/targets|The page of targets for the linear floor names that polynomial bound EXC(gamma) of L8951]],
  in its paragraph "The polynomial bound is the excursion bound".
- [[research/spine_potential/late_source_green/excursion_bounds|The page on excursion bounds reduces EXC(gamma) to times before the first return to at most the start]],
  with the same constant, and has the implication from EXC(180) to
  L529. The reduction is the analogue of (a) for heights; (a) is the
  analogue for coefficients, where a dip of the coefficient is not a
  return of the height, and the size of the term at the dip needs
  L3924.
- [[theory/spine_potential/paid_excursion/L9016_rank_price_cycle_envelope/_proof|The proof of L9016 makes the same split inside one lap of a cycle]]:
  it takes the least coefficient between the minimum $M$ of the cycle
  and its maximum $X$, and the segment from there to $X$ is live. The
  cycle equation bounds the term $x$ at that place by
  $x+1\le(M+1)/l$, with $l$ the lap coefficient, and L9002 gives
  $X+1\le C\,((M+1)/l)^{A+1}$.
  [[research/spine_potential/paid_excursion/primitive_rank/supplier_forms|The page on supplier forms]]
  repeats the split and the bound. Clause (a) makes the split at every
  time of every orbit, with L3924 in place of the cycle equation, and
  the envelope above has no $l$.
- [[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_proof|The proof of L6001 splits a divergent orbit at the global minimum of its coefficient]],
  and the coefficient has no dip from there on. It gives no bound on
  the term at the minimum, and it uses that the coefficient of such an
  orbit tends to infinity.
- [[theory/spine_potential/L8952_finite_norm_excursion_consumer/_proof|The proof of L8952 turns a bound of the coefficient at every time into a height bound]]:
  from $\lambda_t(m)\le B(m)$ for all $t$ it gets that the orbit of $m$
  is at most $6^{1/5}(m\,B(m))^{6/5}$, through
  [[theory/spine_potential/L13350_distinct_prefix_carry_bound/_index|L13350, which bounds the carry factor of a distinct prefix by a sixth root of its length]].
  With $B(m)=C'(m+1)^{A'}$ that is the step from (ii) to (iv) with
  the exponent $6(A'+1)/5$ and no factor $C_1$. The step here has the
  exponent $A'+1$ and the factor $C_1$, as in the report above.
- [[theory/spine_potential/L8951_packet_excursion_implications/_proof|The proof of L8951 has the shifted inequality and the bound lambda <= C(n+1)^(gamma-1) under EXC(gamma)]],
  which is the step from (iv) to (ii).
  [[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|Clause (a) of L13535 (tier 0) has the same shifted inequality in logarithms]]:
  its lower bound
  $\log_2(n+1)+(\alpha-1)t-\alpha E_t(n)\le\log_2(T^t(n)+1)$ is
  display (2) of the proof read through display (5).
- [[theory/spine_potential/paid_excursion/L11378_primitive_new_low_decomposition/_index|L11378 splits a primitive word at its new coefficient lows]];
  that is a split of a forward word whose final coefficient is above
  one and below that of every proper nonempty prefix. It cuts at every
  new low after the first letter, into complete stopping excursions.
  The split here cuts once, at the last minimum, where the coefficient
  is at most one, and the segment after it is live.
- [[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_proof|The proof of L9003 cuts a live prefix at its successive last minima]]:
  each cut is at the least coefficient among the times after the cut
  before it, up to the end of the prefix. All these coefficients are
  above one, and the pieces are primitive words.
- The card of L9002 calls L9002 sufficient for L529 and leaves its
  necessity and its strictness open. What it says of the floor and of
  polynomial excursion bounds is taken from this claim.

So the split at a least coefficient is not new, and neither is the
step from (ii) to (iv) with the exponent $A'+1$, nor the equivalence
of (iii) and (iv) as a report. Clause (c) is on file in substance:
for (i) on the card of L9002, for (ii) in the proof of L8952, and for
(iii) and (iv) in the report. New are:

- clause (a): the split at every time of every orbit, with a bound on
  the term at the minimum whose constant does not depend on the start;

- the implication from (i) to (ii), which keeps the exponent, and
  with it the place of L9002 beside the floor at $c_0$ and EXC;

- as a consequence of that implication and the steps on file, the
  exact match of EXC$(\gamma)$ with L9002 at $A=\gamma-1$ for
  $\gamma\ge2$.

**The search behind "new".** Run on 2026-12-24 over the ledger
`wiki/lemmas.md`, the research pages, the theory pages and the
library cards, by fixed strings without regard to case: `L9002`,
`clock-free`, `EXC(`, `EXC(gamma)`, `(n+1)^A`, `lambda_t(n)<=C`,
`lambda_t(n) <= C`, `polynomial bound`, `excursion bound`,
`linear floor at`, `at c_0`, `c = c_0`, `coefficient dip`,
`first coefficient dip`, `live time`, `running minimum`,
`last minimi`, `last minimum`, `minimize lambda`, `global minimum`,
`all-times`, `all-time coefficient` and `lambda_t(m)<=B`; and the
ledger by a regular expression for a bound of a coefficient by a power
of the start. Every page that cites L9002 or `EXC(gamma)` was read at
the matching lines. No page or ledger row relates L9002 to the floor
at $c_0$ or to EXC, or bounds the coefficient at every time from a
bound at live times. No search of the literature was run; the
statement is about claims of the corpus.

## Standing

Proved at tier 0. The card's author derived the argument from the
statements of the cited claims; no review under
`docs/verification.md` is
filed. Clause (a), the direction from (i) to (ii), the direction from
(ii) to (iv), clause (c) under (i), (ii) or (iii), and the envelope
for cycles under L9002 rest on L3924, an unreviewed tier-0 claim. The
other directions, and clause (c) under (iv), use no claim.

**Dependency roles.**
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924 (tier 0) supplies the comparison u/v <= P <= C_M u/v for a segment of distinct terms all at least M]],
used with $M=1$ for the bound $x_s\le C_1n\lambda_s(n)$ of (a) and
for $x_t=x_{t'}\le C_1n\lambda_{t'}(n)$ in the step from (ii)
to (iv), after deleting whole laps if needed. L3924
rests on the tier-0 reciprocal bound L6000; its Lean declaration
exists, with no fidelity audit, so it stands at tier 0.
[[theory/spine_potential/paid_excursion/L9002_clock_free_source_price/_index|L9002 (open) is the statement (i)]]:
its "first native shortcut-three coefficient dip" of the orbit of $m$
is the time $\sigma(m)$ here, so its statement is (i) word for word.
It is the hypothesis of the directions out of (i), and nothing here
assumes it is true.

## How to verify

Read the [proof](_proof.md). Then run the evidence from the
repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/evidence/main.py

The [evidence](evidence/_index.md) checks the steps of the proof on
every start up to 20000 and every time up to two laps past the first
repeat, the bounds for $K$ and $C_1$, and the constant transfers of
(b) on that data. The statements are universal and (i) to (iv) are
open, so no instance of them is tested.

## Roadmap

- [ ] Review under the verification contract.
- [ ] Prove or refute (i) to (iv), one open target; a proof gives
  [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]].
- [ ] Whether L529 implies any of (i) to (iv).
