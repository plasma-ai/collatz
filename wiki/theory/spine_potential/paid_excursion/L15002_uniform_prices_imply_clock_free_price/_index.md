---
name: theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price
desc: |
  A uniform polynomial coefficient price that also grows with
  the clock implies the clock-free price L9002 when the clock
  exponent is below 20/19 explicitly, or at most 10/9 with
  ineffective constants. So L8989, L8995 and L8996 each imply
  L9002, and so does L9005. None of these prices is proved.
tags: []
sources: []
id: L15002
statement: |
  Use T(n)=n/2 for even n and (3n+1)/2 for odd n on positive
  integers. For m>=1 put x_u=T^u(m), let o_u count odd x_i with
  i<u and lambda_u=3^o_u/2^u. Let sigma(m) be the least u>=1 with
  lambda_u<1 and rho(m) the least u>=1 with x_u in
  {x_0,...,x_(u-1)}, each infinite if there is no such u.
  Call (c,beta) with c>=1, 0<beta<1 an occupation pair if, for
  every real X>=1, every finite segment of pairwise distinct
  T-states contained in [1,X] has at most c X^beta states.
  Put Q=exp(200/3).
  (a) Let (c,beta) be an occupation pair, 0<=theta<1/beta and
  e=1-beta theta. Fix m>=1 and P>=1 with
  lambda_v<=P(v+1)^theta for every v<sigma(m) divisible by 4.
  Then sigma(m) is finite,
  min(sigma(m),rho(m))<=[c(27QPm/8)^beta]^(1/e), and
  lambda_u<=[c^theta (Qm)^(beta theta) 27P/8]^(1/e)
  for every 0<=u<sigma(m).
  (b) Let (c,beta) be an occupation pair, C>0, B>=0,
  0<=theta<1/beta and e=1-beta theta. If the hypothesis of (a)
  holds at every m>=1 with P=C(m+1)^B, then lambda_u<=C'(m+1)^A
  for every m>=1 and 0<=u<sigma(m), with A=(B+beta theta)/e and
  C'=[c^theta Q^(beta theta) 27C/8]^(1/e). Hence L9002 holds
  with exponent max(1,A).
  (c) (10,19/20) is an occupation pair, so (b) applies for
  0<=theta<20/19. In particular L8989, L8996 and L8995 each imply
  L9002, with exponents 39, 1579/21 and 533/7.
  (d) Use the finite-place rational Subspace Theorem and the
  order-six four-point bound of L14098, as L14393 does. Then
  (c,0.89926) is an occupation pair for some ineffective c, so
  (b) applies for 0<=theta<=10/9. L8989, L8996 and L8995 then
  imply L9002 with exponents 19, 25 and 25 and ineffective
  constants.
  (e) Let D be the primitive predecessor rank of L9003. If q>3/2
  and C>=1 satisfy q^D(z)<=C(z+1) for every integer z>=1, then
  lambda_u<=[CQ(m+1)]^r for every m>=1 and 0<=u<sigma(m), where
  r=ln(3/2)/ln(2q/3). Hence L9005 implies L9002 with exponent
  ln(3/2)/ln(16/15), which lies between 6.28 and 6.29.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L8989
  - L8995
  - L8996
  - L9003
  - L9005
  - L14150
  - L14393
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_proof|_proof]]: Before a repeat a clocked price bounds every state by a power
of the length. The occupation bound turns this into a bound on
the length by the source. Whole laps of a cycle are removed.

[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/evidence/_index|evidence/]]: Exact exponents, and the steps of the argument on orbits with
constants measured on each orbit.

***

**A uniform coefficient price that is polynomial in the source
stays polynomial in the source alone after its clock factor is
removed, if the clock exponent is below the reciprocal of an
occupation exponent.**

## Statement

Use $T(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$ on the
positive integers. For $m\ge1$ put $x_u=T^u(m)$, let $o_u$ count
the odd $x_i$ with $i<u$, and put $\lambda_u=3^{o_u}/2^u$. Let
$\sigma(m)$ be the least $u\ge1$ with $\lambda_u<1$ and $\rho(m)$
the least $u\ge1$ with $x_u\in\{x_0,\ldots,x_{u-1}\}$. Each is
infinite if there is no such $u$. A time $u$ is *live* if
$0\le u<\sigma(m)$.

Call $(c,\beta)$ with $c\ge1$ and $0<\beta<1$ an *occupation pair*
if for every real $X\ge1$ every finite segment of pairwise distinct
$T$-states contained in $[1,X]$ has at most $cX^\beta$ states.
Put $Q=e^{200/3}$.

**(a) One source.** Let $(c,\beta)$ be an occupation pair,
$0\le\theta<1/\beta$ and $e=1-\beta\theta$. Fix $m\ge1$ and
$P\ge1$ with
$$
 \lambda_v\le P(v+1)^\theta\qquad
 (0\le v<\sigma(m),\ 4\mid v).
$$
Then $\sigma(m)$ is finite and
$$
 \min(\sigma(m),\rho(m))\le
   \Big[c\,\big(\tfrac{27}{8}QPm\big)^{\beta}\Big]^{1/e},\qquad
 \lambda_u\le
   \Big[c^\theta(Qm)^{\beta\theta}\,\tfrac{27}{8}P\Big]^{1/e}
 \quad(0\le u<\sigma(m)).
$$

**(b) All sources.** Let $(c,\beta)$ be an occupation pair, $C>0$,
$B\ge0$, $0\le\theta<1/\beta$ and $e=1-\beta\theta$. Suppose the
hypothesis of (a) holds at every $m\ge1$ with $P=C(m+1)^B$.
Then for every $m\ge1$ and every live $u$
$$
 \lambda_u\le C'(m+1)^A,\qquad
 A=\frac{B+\beta\theta}{1-\beta\theta},\qquad
 C'=\Big[c^\theta Q^{\beta\theta}\,\tfrac{27}{8}C\Big]^{1/e}.
$$
Hence [[theory/spine_potential/paid_excursion/L9002_clock_free_source_price/_index|L9002, the clock-free price]],
holds with exponent $\max(1,A)$.

**(c) Explicit pair.** $(10,19/20)$ is an occupation pair, so (b)
applies for $0\le\theta<20/19$. In particular each of the open
prices in the first column implies L9002.

**(d) Ineffective pair.** Use the finite-place rational Subspace
Theorem and the order-six four-point bound of L14098, as L14393
does. Then $(c,0.89926)$ is an occupation pair for some ineffective
$c$, and (b) applies for $0\le\theta\le10/9$. The constants in the
resulting implications are ineffective.

| Price | $B$ | $\theta$ | Exponent by (c) | Exponent by (d) |
| --- | --- | --- | --- | --- |
| L8989 | $1$ | $1$ | $39$ | $19$ |
| L8996 | $1$ | $41/40$ | $1579/21<76$ | $25$ |
| L8995 | $41/40$ | $41/40$ | $533/7<77$ | $25$ |

**(e) Rank price.** Let $D$ be the primitive predecessor rank of
L9003. If $q>3/2$ and $C\ge1$ satisfy $q^{D(z)}\le C(z+1)$ for every
integer $z\ge1$, then for every $m\ge1$ and every live $u$
$$
 \lambda_u\le\big[CQ(m+1)\big]^r,\qquad
 r=\frac{\ln(3/2)}{\ln(2q/3)} .
$$
Hence L9005, the case $q=8/5$, implies L9002 with exponent
$\ln(3/2)/\ln(16/15)$, which lies between $6.28$ and $6.29$.

## What it says

L9002 is itself a uniform price, with $\theta=0$ and $B=A$. So by (d)
all uniform polynomial prices with clock exponent at most $10/9$ are
one statement, up to the exponent and the constant. Below $20/19$
part (c) gives this with explicit constants. A proof of L8989, L8995,
L8996 or L9005 would prove L9002, and a refutation of L9002 would
refute all four.

Part (a) concerns one source and needs no estimate at any other.
It bounds the coefficient and the number of distinct initial
live sites, $\min(\sigma,\rho)$.
Under L8996, for example, the pair $(10,19/20)$ bounds the length
of a live prefix without a repeat by a constant multiple of
$(m+1)^{1520/21}$.

## What it does not give

* **No price is proved.** L8989, L8995, L8996, L9002 and L9005
  remain open. The implications supply no premise for L9002. They
  only place the other four at least as high.
* **Clock range.** The argument needs $\beta\theta<1$. Under (c) it
  stops at $\theta=20/19$, and with the exponent $0.89926$ it says
  nothing for $\theta\ge1/0.89926$, a number between $10/9$ and
  $9/8$. A price with a larger clock exponent is not covered.
* **Constants.** The exponents grow without bound as $\beta\theta$
  tends to one. Under L8996 the constant $C'$ from the pair
  $(10,19/20)$ exceeds $10^{1000}$, whatever $C$ is.
* **No converse.** Nothing here derives L8989, L8995, L8996 or L9005
  from L9002, or L9002 from the absence of divergent orbits.
* **Cycles.** Finite $\sigma(m)$ does not exclude a cycle. Nothing
  here bears on L526, the absence of nontrivial cycles.

## What was on file and what is new

The comparison of a clock exponent with an occupation exponent is on
file in two research pages, for one source at a time.

* The
  [[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/records|pointwise record argument]]
  uses the occupation exponent $39/40$. Its lower bound for
  $\max_{u\le H}\lambda_u$ is $((H+1)/4)^{40/39}/(2B_m)$, with
  $B_m=m\exp((K/3)m^{-1/40})$ and $K=8/(1-2^{-1/40})$. This is
  explicit in the source, and $B_m$ is at most a constant multiple
  of $m$. The page assumes an infinite $\sigma(m)$, but the
  calculation uses only that the states through time $H$ are live
  and distinct.

* The
  [[research/spine_potential/paid_excursion/consumer|maximum consumer]]
  uses $39/40$ and then the exponent $24/25$ of
  [[theory/spine_potential/paid_excursion/L8993_reinjected_finite_orbit_census/_index|L8993]].
  It notes that the same argument holds for a finite distinct live
  prefix, with the largest value of $(x_u+1)/\lambda_u$ on the prefix
  as its constant. The proof of
  [[theory/models_computation/pair_trace/L7756_logarithmic_abel_consumer/_index|L7756]]
  makes the same remark for an average of $\log\lambda_u$. The
  consumer page also sketches occupation bounds, with constants
  uniform in the segment, for every exponent above
  $h(\log_3 2)=0.9499...$, where $h$ is the binary entropy.

Together with a clocked price these lower bounds give the argument of
(a) and (b) before a repeat, for $\theta<40/39$ with the constant of
the first page. Both pages use the comparison only to exclude an
infinite $\sigma(m)$. The sketched exponents already reach every
$\theta<20/19$. For that range L14150 supplies a proof and the
explicit constant ten.

A carry bound with a constant independent of the source is on file as
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924 (tier 0, on L6000), the comparison of a state with its coefficient on distinct segments]].
In the notation of the first page it gives
$x_j\le e^{K/3}m\lambda_j$ before a repeat. The proof here takes the
smaller constant $Q=e^{200/3}$ from L14150 instead. The companion claim
[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001]]
notes that this constant would serve.

Solving a clocked bound for the length is also on file, from another
hypothesis. The proof of
[[theory/spine_potential/L8951_packet_excursion_implications/_index|L8951]]
bounds the states of a distinct prefix by a constant multiple of
$(m+1)^{30}(t+1)^{5/6}$ under its packet bound, and obtains a
polynomial bound on the length because the states are distinct.

Other pages concern the prices themselves.

* The
  [[research/spine_potential/paid_excursion/source_budget|source-budget page]]
  records that L8989 implies L8996.

* [[theory/spine_potential/paid_excursion/L9016_rank_price_cycle_envelope/_index|L9016]]
  bounds the maximum of a cycle under L9005. Its proof also applies
  L8995 and L8996 on one lap, where the period remains in the bound.

* For (e) the uniform bound is on file in substance. Before a repeat
  the proof of
  [[theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/_index|L9030]]
  bounds the coefficient by $[C(B_m+1)]^r$ and the state by
  $H_m=B_m[C(B_m+1)]^r$. The
  [[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/run_payments|run-payment page]]
  notes that every live state is then at most $H_m$, since later
  states repeat earlier ones. As $\lambda_u\le x_u/m$, this already
  gives a polynomial bound with exponent $r$ at every live time.
  [[theory/spine_potential/paid_excursion/L9006_primitive_rank_price_consumer/_index|L9006]]
  has the bound at one orbit, and its proof records the clocked bound
  $[C(m+1+u)]^r$ at every live $u$. Clause (e) removes this clock.
  None of these pages draws the conclusion L9002.

Whole laps are also removed in the proof of clause (a) of the
companion claim
[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001, which reduces every time past a repeat to one before it]].
In (a) this step is a sharper form of the remark on the run-payment
page. At a live time after a repeat $x_u=x_j$ for some $j$ before it,
so $\lambda_u\le x_u/m=x_j/m\le Q\lambda_j$. This gives the second
bound of (a) at $u$ with an extra factor $Q$ and the same exponent.
Removing laps keeps the constant unchanged.

Three points are new here.

* A general uniform price is solved for the length and for the
  coefficient, which gives the two bounds of (a) and the exponent
  in (b).

* The range of $\theta$ is proved up to $20/19$ from L14150 with
  explicit constants, and up to $10/9$ from L14393.

* Each of L8989, L8995, L8996 and L9005 implies L9002. The research
  pages list L9002, L8995 and L8996 as alternative suppliers, and
  record an implication from L8995 or L8996 to L9002 only by citing
  this claim.

**The search behind "new".** On 2026-12-24 the ledger
`wiki/lemmas.md`, `wiki/theory`, `wiki/research` and the library
cards were searched for the identifiers L8989, L8995, L8996, L9002
and L9005, and for "clock exponent", "clock-free", "source price",
"coefficient price", "uniform price", "polynomial price",
"polynomial source bound", "nonrepeating live", "finite distinct",
"largest Gamma", "B_m", "41/40", "10/9" and "(m+1)^A". No literature
search was made.

## Standing

Proved at tier 0. The card's author derived the argument from the
cited claims. No review under
`docs/verification.md` is
filed. Clauses (a) to (c) rest on the explicit part of L14150, an
unreviewed tier-0 claim. Clause (d) also rests on L14393, and clause
(e) on L14150 and L9003, all at tier 0.

**Dependency roles.**
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150 (tier 0) supplies the occupation bound with constant ten]].
It gives the pair in (c), and by partial summation the factor $Q$
used in every clause. Only its explicit bound is used, not its
estimate from the Subspace Theorem.
[[theory/g2_divergence/L14393_dense_visits_with_capped_corrections/_index|L14393 (tier 0) supplies the exponent 0.89926]]
for segments contained in $[1,V]$, used only in (d). It rests on the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
in dimensions two to seven, whose statement the library records as
checked, and on the order-six four-point bound of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098 (tier 0), whose proof of that bound rests on an integer vector check]].
Both inputs enter only through L14393.
[[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003 (tier 0) defines the rank D and bounds the coefficient by a power of 3/2]]
in (e).

The following are open hypotheses, each used in one implication.
[[theory/spine_potential/paid_excursion/L8989_linear_original_source_price/_index|L8989 is the price with clock exponent one]],
[[theory/spine_potential/paid_excursion/L8996_calibrated_linear_source_price/_index|L8996 has clock exponent 41/40 and is linear in the source]],
and
[[theory/spine_potential/paid_excursion/L8995_calibrated_source_core_price/_index|L8995 replaces the source by its core]]
in (c) and (d).
[[theory/spine_potential/paid_excursion/L9005_primitive_rank_height_price/_index|L9005 is the rank price at 8/5]]
in (e).

## How to verify

Read the [proof](_proof.md). Check that the occupation bound is
applied only before the first repeat, and that the carry factor $Q$
uses distinct states. Check the solution for the length in section 3 and
the power of $27P/8$ that remains. Then check the reduction of L8995
to a power of $m+1$.

From the repository root run
`nice -n 19 uv run --no-sync python wiki/theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/evidence/main.py`.
The [evidence](evidence/_index.md) compares the exponents exactly and
tests the steps on orbits.

## Roadmap

The implications are complete. Their conclusion is the open
[[theory/spine_potential/paid_excursion/L9002_clock_free_source_price/_index|L9002]],
which would give
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529, the absence of divergent orbits]],
as its card records. The companion claim
[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001 relates L9002 to the linear floor at the critical rate and to the polynomial excursion bound]].

* A smaller occupation exponent would widen the range of clock
  exponents and lower the exponents in the table.
* Whether a uniform price with some larger clock exponent implies
  L9002 is not decided here.
