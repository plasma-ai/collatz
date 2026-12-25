---
name: theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound
desc: |
  An explicit count in each prescribed ternary class gives a
  first visit to any odd positive target prime to three within
  both logarithmic time bounds. For target one the denominator
  in the iterated exponential convention has K equal to five.
tags: []
sources: []
id: L13795
statement: |
  Let z be any positive odd integer prime to three and
  m=log_2(X/z). Set H=3750000000. For real X with m>=H+2^27,
  each integer 0<=e<=(m-H)/2048 and every class modulo 3^e,
  at least X/(2^H z 3^e) odd integers x in (X/4,X) in that
  class first reach z within ln(x/z)/ln(4/3) Syracuse steps
  and within 3ln(x/z)/ln(4/3) ordinary steps. In particular,
  for every positive integer N at least floor(N/2^(2^32))
  odd x in (N/4,N) first reach one within both bounds.
  [map: odd Syracuse and ordinary Collatz]
status: proved
tier: 0
depends_on: []
created: 2026-12-12T11:53:36Z
updated: 2026-12-24T10:51:36Z
---

# theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_proof|_proof]]: A set of residue classes supplies many starts. An inverse
  path into this set controls both times to the target.

[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/counting|counting]]: Binary cancellation with the gap total retained gives a
  large set of residues with an explicit first-visit count.

[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/routing|routing]]: A sumset bound, an entropy gain for binary marks and a
  finite schedule give a path to prescribed residues.

***

**For every positive integer $N$, at least
$\lfloor N/2^{2^{32}}\rfloor$ odd starts between $N/4$ and $N$
reach one within both time bounds below.** In the convention
$2^{2^{2^K}}$ for the denominator this gives $K=5$.

## Statement

One ordinary step halves an even integer or sends an odd integer
$x$ to $3x+1$. One Syracuse step takes an odd integer to the
odd part of $3x+1$. For any positive odd integer $z$ prime to
three and real $X>0$ put
$$
     H=3750000000,\qquad m=\log_2(X/z).
$$
Suppose $m\ge H+2^{27}$ and $0\le e\le(m-H)/2048$ is integral.
In every prescribed residue class modulo $3^e$, at least
$$
                    \frac{X}{2^H z3^e}
$$
odd integers $x\in(X/4,X)$ first visit $z$ within
$$
 \left\lfloor\frac{\ln(x/z)}{\ln(4/3)}\right\rfloor
 \quad\text{Syracuse steps and}\quad
 \left\lfloor\frac{3\ln(x/z)}{\ln(4/3)}\right\rfloor
 \quad\text{ordinary steps}.
$$
The same starts satisfy both bounds. In particular when
$m\ge2^{32}$ one may take $e\le m/16384$. For all $X>0$,
taking just $e=0$ gives the count $\lfloor X/(Dz)\rfloor$
with $D=2^{H+2^{27}}$, which is smaller than $2^{2^{32}}$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
gives the same two time bounds with denominator factor
$2^{2^{256}}$ and $e\le 2^{-36}m$. Rahil Banthia's
[Binary cancellation in the Collatz inverse tree](https://github.com/anotb/collatz-density/blob/a0496a7108e65be857dc2e69d7c692f1d4758ba1/additive-routing/collatz-routing.tex#L54-L74)
gives $\lfloor N/2^{2^{64}}\rfloor$ for target one in
$(N/5,N)$ with coefficients $3.47606$ and $10.42818$.
Both numerical coefficients there are larger than the
corresponding coefficients here.

Two ideas from that paper enter the proof. A
[binary cut](https://github.com/anotb/collatz-density/blob/a0496a7108e65be857dc2e69d7c692f1d4758ba1/additive-routing/collatz-routing.tex#L124-L292)
gives a sign change at a prescribed bit, and
[sumsets of translations](https://github.com/anotb/collatz-density/blob/a0496a7108e65be857dc2e69d7c692f1d4758ba1/additive-routing/collatz-routing.tex#L748-L1065)
control how many classes can reach a set by inverse paths.
The [remark on the gap total](https://github.com/anotb/collatz-density/blob/a0496a7108e65be857dc2e69d7c692f1d4758ba1/additive-routing/collatz-routing.tex#L284-L290)
already allows a bounded test of that total in the Fourier
estimate. L13782 keeps it in the comparison between precisions.
Here a stronger joint estimate gives usable constants at
300000 digits and leads to the stated count. In the inverse
construction we assign powers to several paths at
once and control the entropy increase from changing bits.
The proof derives the needed estimates, including the finite
bounds, on the two linked pages.

**The search behind the comparison.** Searches of the ledger,
theory, research and library covered explicit first visits,
binary cancellation, inverse blocks, valuation budgets and
the growth of sumsets. The comparison concerns this corpus
and the cited version of the paper.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.** The two linked arguments are independent
until the final choice of the intermediate site. The cited
results supply comparisons and ideas. The theorem uses no
external density estimate or formalization.

**Scope.** The conclusion is compatible with two disjoint
basins, each of positive density. It gives neither convergence
of every start nor a lower bound tending to one.

**Consumer.**
[[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000 (tier 0) uses the count at $e=0$, with the bound on Syracuse steps, for its clause (b)]]:
an exponent below $1/2$ for one count of odd starts gives L527.

## How to verify

In the count, check the comparison on the joint law with the
total still present, the selection recurrence and the last
conversion of weight to distinct starts. In the inverse
construction check the order of the binary decisions, the
assignment of the correction powers and every row of the
finite schedule. Then check the height and time margins on
the same path in the proof.

## Roadmap

- [x] Give both first-visit bounds on one set of starts.
- [x] Give the integer bound $K=5$.
- [ ] Independent adversarial verification for tier 1.
- [ ] Reach the denominator $2^{65536}$ for target one.
