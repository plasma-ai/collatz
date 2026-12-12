---
name: theory/models_computation/tao_power_rate/L13793_extra_ternary_digits
desc: |
  Extra high ternary digits of a sum with independent geometric
  gaps become uniform up to the entropy threshold, jointly with
  the gap total. This gives a sharp threshold for comparing
  a pair of observations on individual progressions.
tags: []
sources: []
id: L13793
statement: |
  Let theta=log_2 3, alpha=theta/2, nu=1-alpha, r=nu/(1+nu).
  Take d independent positive gaps of masses 2^(-g), partial
  sums H_i and Y=sum_(i=1)^d 3^(i-1) 2^(-H_i). For b>=d>=1
  let D(b,d) be the summed absolute mass distance between
  (H_d,Y mod 3^b) and its uniform lift from level d. For every
  fixed eta>0 it is O_eta(b^(-1/5)) if d>=(alpha+eta)b.
  It tends to 2 if d<=(alpha-eta)b. At d=alpha b+t sqrt(b)
  +o(sqrt(b)) its lower limit is at least 2 Phi(-2t/sqrt(theta))
  with Phi the standard normal cdf. For uniform positive odd
  input in any interval of length X in the positive half-line
  compare the total halvings and odd endpoint at step
  d=floor((n-m)/2-n^.6) with and without prescribing any class
  mod 3^e, where n=log_2 X and m=e theta<=(1-eta)n. This
  distance equals D(d+e,d)+o(1), is O_eta(n^(-1/5)) if
  m<=(r-eta)n and tends to 2 if m>=r n.
  The two inverse power bounds assume the finite-place
  rational Subspace Theorem.
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: []
created: 2026-12-12T10:35:03Z
updated: 2026-12-12T10:35:03Z
---

# theory/models_computation/tao_power_rate/L13793_extra_ternary_digits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13793_extra_ternary_digits/_proof|_proof]]: Binary cuts separate frequencies according to where a
last-bit sign gives cancellation. The Subspace Theorem
bounds how closely the remaining frequencies can approach
one another. Counting inputs transfers the result to integers.

***

**A gap list of length $d$ produces nearly uniform extra digits
up to any fixed ratio $b/d<2/\log_2 3$. This holds even when
the gap total and the low $d$ digits are retained.**

## Statement

Set $\theta=\log_2 3$, $\alpha=\theta/2$, $\nu=1-\alpha$ and
$r=\nu/(1+\nu)$. For independent gaps of masses
$\Pr(g_i=k)=2^{-k}$ at $k\ge1$ put
$$
 H_i=\sum_{j=1}^i g_j,\qquad Y_d=\sum_{i=1}^d3^{i-1}2^{-H_i}.
$$
For $b\ge d\ge1$ compare two laws.

- Keep $(H_d,Y_d\bmod 3^b)$, using modular inverses of two.
- Keep $(H_d,Y_d\bmod 3^d)$ and fill the remaining $b-d$
  ternary digits independently and uniformly.

Write $D(b,d)$ for the sum of the absolute mass differences,
twice the total variation distance. For each fixed $\eta>0$,
as $b$ tends to infinity,
$$
 \begin{aligned}
 d\ge(\alpha+\eta)b&\ \Longrightarrow\ D(b,d)\ll_\eta b^{-1/5},\\
 d\le(\alpha-\eta)b&\ \Longrightarrow\ D(b,d)\longrightarrow2.
 \end{aligned}                                                    \tag{1}
$$
With $\Phi$ the standard normal distribution function, for
$d=\alpha b+t\sqrt b+o(\sqrt b)$ one has
$$
             \liminf D(b,d)\ge 2\Phi(-2t/\sqrt\theta).            \tag{2}
$$

## Comparison on an arithmetic progression

Let $S$ take an odd positive integer $x$ to the odd part of
$3x+1$ and $G_d(x)$ be the total number of halvings in the
first $d$ such steps. Take uniform odd integers in any interval
$(v,v+X]$ with $v\ge0$, and separately in the same interval
with any prescribed residue modulo $3^e$, $e\ge0$.
For a fixed $\eta>0$, take
$$
 n=\log_2 X,\quad m=\theta e\le(1-\eta)n,\quad
 d=\lfloor (n-m)/2-n^{.6}\rfloor .
$$
The distance in the same convention between the laws of
$(G_d(x),S^d x)$ in these experiments equals
$$
                       D(d+e,d)+O_\eta(\exp(-c n^{.02}))           \tag{3}
$$
for some $c>0$ as $X\to\infty$. This is uniform in the position
of the interval and in the class. In particular the distance
is $O_\eta(n^{-1/5})$ for $m\le(r-\eta)n$ and tends to two
for $m\ge rn$. The behavior at $rn$ uses the stated choice of $d$.

For every set $E$ of odd integers with $S^{-1}E=E$, the two
fractions in $E$ therefore differ by $O_\eta(n^{-1/5})$
throughout the smaller range. This holds for all such sets
simultaneously. The separation in the larger range concerns
the observed pair. It gives no separating invariant set.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]]
compares the law at level $d$ with a lift from fewer digits.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
uses a comparison beyond level $d$ for a small positive
proportion of extra digits. The result here locates the
threshold at every fixed margin and gives (3) for individual
classes, with ineffective constants.

**The search behind the comparison.** Searches of the ledger,
theory, research and library covered additional ternary digits,
composition windows and entropy thresholds. The comparison
is confined to this corpus. The last-bit calculation follows
Rahil Banthia's
[Binary cancellation in the Collatz inverse tree](https://github.com/anotb/collatz-density/blob/a0496a7108e65be857dc2e69d7c692f1d4758ba1/additive-routing/collatz-routing.tex#L143-L211).
We give the needed argument in the proof.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
supplies the spacing in Section 4 for the upper bound in (1)
and hence the inverse power estimate for progressions.
Use dimension two, the forms $X,X-Y$ at infinity and $X,Y$
at each of 2 and 3, with a fixed positive exponent for each
margin. The library checked the statement against the page
image and imports the classical theorem. The lower bounds
and (3) itself are independent of this input.

## How to verify

Check the same selection is used at every frequency, the
simultaneous binary and ternary divisibilities in the spacing
argument, and recovery of the residue from the endpoint in (3).

## Roadmap

- [x] Locate the transition at fixed proportional margins.
- [x] Transfer the distance to individual progressions.
- [ ] Independent adversarial verification for tier 1.
- [ ] Find the matching upper bound for (2).
