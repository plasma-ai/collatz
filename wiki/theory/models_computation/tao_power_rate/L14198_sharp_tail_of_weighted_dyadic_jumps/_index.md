---
name: theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps
desc: |
  The weighted dyadic jumps on odd targets x>X have total
  mass of order X^(-gamma), even after taking a separate
  supremum over depths at each target. The positive root
  of 3+3^k=4 times 2^k gives gamma=k+1-log_2 3.
  Stopping after observing the bits can violate the bound.
tags: []
sources: []
id: L14198
statement: |
  For independent bits w_i with Pr(w_i=1)=1/4 let U_0=0,
  U_(i+1)=(3^(w_i) U_i+w_i)/2. Set alpha=log_2(4/3),
  p=1-alpha and phi(t)=t^(-alpha) for t>0, zero otherwise.
  Write kappa for the unique positive solution of
  3+3^kappa=4 times 2^kappa and gamma=kappa-p.
  For positive odd x and integers d>=1 let
  D_d(x)=E[1_(w_0=1) phi(U_d-x)] and D(x)=lim_d D_d(x)
  as in L13868. All sums below use positive odd x.
  There are absolute c,C>0 such that for every real X>=1,
  c X^(-gamma) <= sum_(x>X) D(x)
  <= sup_(d>=1) sum_(x>X) D_d(x)
  <= sum_(x>X) sup_(d>=1) D_d(x) <= C X^(-gamma).
  For X>=4 the first d>=1 with U_d>2X is
  almost surely finite and, writing tau for that depth,
  E[1_(w_0=1) sum_(X<x<=2X) phi(U_tau-x)] >= c X^p.
  [map: affine offsets of shortcut T]
status: proved
tier: 0
depends_on: [L13868]
created: 2026-12-22T23:02:54Z
updated: 2026-12-22T23:06:51Z
---

# theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps/_proof|_proof]]: Count suffixes across all targets near the singularity.
For larger distances integrate the kernel at the first
crossing of each level. A change of measure on products
supplies the matching lower bound.

[[theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps/evidence/_index|evidence/]]: Exhaust all words through length 16 and every cut to check
the residue, uniqueness across targets and probability of
a suffix near an integer.

***

**Allowing a different depth for each odd target leaves the
order of the limiting tail unchanged.**

## Statement

Take the affine branches of the shortcut map $T(2u)=u$,
$T(2u+1)=3u+2$. Choose the branches by independent bits
$w_i$, with $\Pr(w_i=1)=1/4$. Their composition from zero
gives the real offset
$$
 U_0=0,\qquad U_{i+1}=(3^{w_i}U_i+w_i)/2 .
$$
Put $\alpha=\log_2(4/3)$, $p=1-\alpha=\log_2 3-1$, and
$\phi(t)=t^{-\alpha}$ for $t>0$, zero otherwise. Define
$$
 \rho_s=\frac{3+3^s}{4\cdot 2^s},\qquad
 \rho_\kappa=1,\qquad \kappa>0,\qquad \gamma=\kappa-p .
$$
The positive root is unique. For positive odd integers $x$
and integers $d\ge1$ take the weights of
[[theory/models_computation/tao_power_rate/L13868_weighted_jumps_at_one_denominator/_index|L13868 (1) and (2)]],
$$
 D_d(x)=\mathbb E\big([w_0=1]\phi(U_d-x)\big),\qquad
 D(x)=\lim_{d\to\infty}D_d(x).
$$
Brackets denote indicators. Throughout, $x$ runs over positive
odd integers. For every real $X\ge1$,
$$
 X^{-\gamma}\ll\sum_{x>X}D(x)
 \le\sup_{d\ge1}\sum_{x>X}D_d(x)
 \le\sum_{x>X}\sup_{d\ge1}D_d(x)\ll X^{-\gamma}.             \tag{1}
$$
Both suprema act on expectations. On the original sequence of
updates let $\tau=\min\{d\ge1\mid U_d>2X\}$. For every $X\ge4$,
this stopping time is finite almost surely and
$$
 \mathbb E\left([w_0=1]\sum_{X<x\le2X}\phi(U_\tau-x)\right)
       \gg X^p .                                             \tag{2}
$$
All implied constants are absolute.

## What it says

At denominator $2^d$, $D_d(x)$ sums the normalized right
jumps at $x+N/2^d$ with weight $N^{-\alpha}$ over positive
odd $N$. Truncating to $x\le X$ costs at most a constant
times $X^{-\gamma}$ even for depths depending on $x$.
For the limiting law the truncation error is also bounded
below by a positive constant times $X^{-\gamma}$. Observing
the updates before choosing a common depth can produce the
growing lower bound (2).

## What it does not give

The bounds give no leading constant. Even one fixed odd
integer missing the ordinary cycle would contribute positive
limiting weight. The estimate does not prove that the full
weight in L13868 comes from starts reaching one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13868_weighted_jumps_at_one_denominator/_proof|L13868, proof §2]]
gives $D_d(x)\ll x^{-3/2}$ uniformly, so the sum of the
separate suprema already has tail $O(X^{-1/2})$.
[[theory/models_computation/tao_power_rate/L13867_dyadic_jumps_of_the_offset_density/_proof|L13867, proof §2]]
decodes a word of fixed weight from a residue. The proof here
applies the decoding across all targets at once near an integer.
Farther away, integrating over first crossings of increasing
partial sums gives the sharp power in (1).

**The search behind "new".** A search on 2026-12-22 covered
the ledger, theory and research pages and library cards for
“L13868”, “weighted dyadic jumps”, “weighted jumps”,
“perpetuity tail”, “2.625697”, “3.210660”, $D_d(x)$
and $U_d-x$. The comparison concerns these estimates.
There was no literature search or priority assessment.

## Standing

Proved, tier 0, recorded by Plasma AI. A working argument on
the real offset series gave the sharp exponent and the
comparison across depths. A separate Astra reading of the
argument checked the conditioning, the two recursions, the
depth cutoff, the lower bound and the stopping example.
The author derived these steps for the card from the input
below. No independent verification record or formal proof
is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13868_weighted_jumps_at_one_denominator/_index|L13868 (1) and (2)]]
supplies the jump interpretation, the limiting integral
and summability. Its
[[theory/models_computation/tao_power_rate/L13868_weighted_jumps_at_one_denominator/_proof|proof (11) and (13)]]
gives the separation of a suffix offset from positive integers
and the uniform error at large depths. These estimates are
used at tier 0 without rederiving them.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps/_proof|proof]],
check the suffix mass with only the prefix given, the sign
in the comparison for both recursions and the law used at
the first product crossing. Check that the factor counting
small depths applies only to distances at most one. From
the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps/evidence/_index|finite checks]]
test the suffix arithmetic through length 16. The estimates
for unbounded depths require the proof.

## Roadmap

The order of both tails is determined. The contribution of
a fixed possible exception to convergence remains uncontrolled
by truncation at large $X$.
