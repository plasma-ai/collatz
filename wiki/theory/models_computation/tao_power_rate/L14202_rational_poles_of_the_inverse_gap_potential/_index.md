---
name: theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential
desc: |
  For any exponent above one, the inverse gap potential at
  a rational ternary address diverges exactly when some coding
  has an expanding periodic tail. Positive dyadic poles are
  dense in the units, yet all positive rational addresses with
  odd denominator have finite potential. The conclusion is
  pointwise in the address.
tags: []
sources: []
id: L14202
statement: |
  For k a positive integer let B_k(a)=(2^k a-1)/3 and
  F_k(z)=(1+3z)/2^k. A word w=(g_1,...,g_n) of positive
  integers is legal at a if successive B_(g_i), in order,
  stay in Z_3. Let G_j=sum_(i=1)^j g_i, M(w)=3^n/2^G_n
  and F_w=F_(g_1) composed with ... with F_(g_n), first
  letter outermost. Include the empty word with M=1 and
  F the identity. For each rational a in Z_3 and real sigma>1
  put V_sigma(a)=sum_w M(w)^sigma over all finite legal words.
  (1) V_sigma(a) is infinite iff some infinite word with all
  prefixes legal at a is eventually periodic with a nonempty
  period v satisfying M(v)>1. Equivalently a=F_w(z) for some
  finite w and negative periodic z of U(x)=(3x+1)/2^v_2(3x+1)
  on rationals in Z_3 with odd numerator and odd denominator.
  (2) For any z in the domain of U and any integer e>=0,
  V_sigma(2^e z) is infinite iff z is negative and periodic and
  the gap v_2(3u+1) from its cycle predecessor u exceeds e.
  In particular positive rational addresses with odd denominator
  have finite potential. Positive dyadic rationals of infinite
  potential are dense in the units of Z_3.
  (3) For independent gaps with Pr(g_i=k)=2/3^k set
  mu_n(a)=Pr(sum_(j=1)^n 3^(j-1) 2^(-G_j) = a mod 3^n),
  mu_0=1. For s=log_2 3 and C=3^s/2 one has
  V_s(a)=sum_(n>=0) C^n mu_n(a), while
  sum_(n>=0) C^n mu_n(a)/A_n(a) is finite for every rational
  a in Z_3, with A_n(a) the unique positive odd integer
  below 2*3^n congruent to a modulo 3^n.
  [map: inverse gaps B_k and rational odd return U]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T23:04:28Z
updated: 2026-12-22T23:09:01Z
---

# theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential/_proof|_proof]]: Bound the sum over first arrivals on each signed rational lattice.
Only negative laps expand. Shifting the first gap handles factors
of two in either the numerator or the denominator.

[[theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential/evidence/_index|evidence/]]: Exact checks of ternary word residues, cyclic gaps, the strict
cutoff on the incoming gap and the reduction of even denominators.

***

**At a rational address, divergence of the sum over all inverse
words is witnessed by one eventually periodic coding.** The same
coding works for every exponent greater than one.

## Statement

Fix $a\in\mathbb Q\cap\mathbb Z_3$. For integers $k\ge1$ put
$$
 B_k(a)=\frac{2^k a-1}{3},\qquad F_k(z)=\frac{1+3z}{2^k}.
$$
A word $w=(g_1,\ldots,g_n)$ of positive integers is legal at $a$
if applying $B_{g_1},\ldots,B_{g_n}$ in that order keeps the
address in $\mathbb Z_3$ at every step. Include all finite words
that meet this test, even those without a legal next step. A
coding of $a$ is an infinite word with all prefixes legal at $a$.

Write $G_j=\sum_{i=1}^j g_i$, $F_w=F_{g_1}\circ\cdots\circ F_{g_n}$,
and $M(w)=3^n/2^{G_n}$. For the empty word take $G_0=0$, $F_w$
the identity and $M(w)=1$. For fixed real $\sigma>1$ put
$$
 V_\sigma(a)=\sum_{w\text{ legal at }a} M(w)^\sigma .
$$
Call $a$ a pole if $V_\sigma(a)=\infty$.
On rational ternary integers with odd numerator and denominator use
the odd return $U(x)=(3x+1)/2^{v_2(3x+1)}$ and call $v_2(3x+1)$
its gap.

**(1)** The following are equivalent.

- $V_\sigma(a)=\infty$.
- Some coding of $a$ has a periodic tail with nonempty period
  $v$ satisfying $3^{|v|}>2^{\sum_i v_i}$.
- $a=F_w(z)$ for a finite word $w$, possibly empty, and a
  negative periodic point $z$ of $U$.

**(2)** For $z$ in the domain of $U$ and any integer $e\ge0$,
$2^e z$ is a pole exactly when $z$ is negative and periodic
and the gap from its cycle predecessor to $z$ is greater
than $e$. In particular $-1$ is a pole and $-2$ has finite
potential. Every positive rational address with odd denominator
has finite potential. The positive dyadic poles, including
$1/8$, are dense in $\mathbb Z_3^\times$.

**(3)** Take independent gaps with $\Pr(g_i=k)=2/3^k$ for $k\ge1$.
Put $s=\log_2 3$, $C=3^s/2$, $\mu_0(a)=1$ and
$$
 \mu_n(a)=\Pr\left(\sum_{j=1}^n3^{j-1}2^{-G_j}
                     \equiv a\pmod{3^n}\right).
$$
Let $A_n(a)$ be the unique odd integer in $(0,2\cdot3^n)$ congruent
to $a$ modulo $3^n$. At this exponent,
$$
 V_s(a)=\sum_{n\ge0}C^n\mu_n(a),\qquad
 \sum_{n\ge0}\frac{C^n\mu_n(a)}{A_n(a)}<\infty .
$$
The second conclusion holds even at a pole.

## What it says

When both numerator and denominator are odd, a fixed denominator
turns the legal words into actual paths on signed integers. The
sum over first arrivals is finite. Repeated laps can cause
divergence, and shifting a power of two into the numerator can
remove exactly the gap needed to repeat a lap. Powers of two in
the denominator allow a positive address to reach a negative
cycle under the inverse steps.

## What it does not give

The coding in (1) need only exist. There is no classification here
of irrational ternary addresses or of exponents at most one.
The sum with $A_n(a)$ fixes one rational address throughout.
There is no uniform estimate here over changing addresses or
for the sum over all targets. A positive lap contributes a
convergent geometric series. Neither escape nor another
positive cycle is excluded.

## What was on file and what is new

[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]]
gives finiteness at positive odd integers for $\sigma>1$ after
dividing its transfer by $\Lambda$ with $1-p=2^{-\sigma}$.
L9199 treats the matched powers for $1<\sigma<2$. At
$\sigma=3/2$ the odd-count expansion
of [[theory/models_computation/pair_trace/L7801_ternary_green_boundary/_index|L7801]]
includes all positive integers. The rational extension after
[[theory/models_computation/unit_return_trace/L8131_critical_green_convergence/_proof|L8131 (10)]]
restricts to paths staying positive. The full inverse sum can
include negative predecessors of a positive rational.

L903 analyzes first arrivals at the negative fixed point.
[[theory/g0_cycles/L937_haar_green_branch_concentration/_index|L937]]
gives the dense poles $-2^{1-k}$ for $1<\sigma<2$. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_renewal|inverse renewal argument]]
explains why charging only finitely many such addresses fails.
The new part here is necessity of an expanding periodic tail at
every rational pole for the full range $\sigma>1$. The dyadic
examples illustrate the boundary. L14107 studies moments under
the gap law of (3), where the representative follows the sampled
gaps.

**The search behind "new".** The search on 2026-12-22 covered
the ledger, theory and research pages and library cards for
“inverse Green”, “rational pole”, “rational address”, “negative
periodic point”, “inverse gap potential”, “(3/2^a)^s” and
“(2^a x-1)/3”. The comparison concerns this corpus. There was
no literature search or priority assessment.

## Standing

Proved at tier 0, recorded by Plasma AI. A working proof gave the
classification for the probability law of (3). A separate reader
(Astra), independent of that writer and the card author, checked
the signed first arrivals and both gap shifts for all $\sigma>1$.
The card author derived the full argument for this range, including
the fixed-address summability in (3). No independent verification
record or formal proof is filed.

**Dependency roles.** The proof is self-contained. It adapts the
counting argument for positive segments in
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]].
For positive inputs with addition one the parity bijection is
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 and Corollary 1.3]],
also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]].
These references give context only.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential/_proof|proof]]
check the two signed intervals and the last dates in (3), the
direction of the product in (4), and which gap comes first when
a repeated arrival is read backwards. Check (5) separately for
a legal step ending at zero. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential/evidence/_index|finite checks]]
test the word residues, gaps and terminal cases. Summability and
the converse require the proof.

## Roadmap

The rational classification is complete. Control of the total
contribution of all representatives at growing depths would
require a further estimate.
