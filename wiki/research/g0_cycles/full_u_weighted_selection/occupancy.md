---
name: research/g0_cycles/full_u_weighted_selection/occupancy
desc: "Reciprocal occupancy and context packing restrict ordinary block orders, while an exact full-U family blocks the inference to few valleys."
tags: []
sources: []
created: 2026-10-28T23:40:00Z
updated: 2026-10-29T03:02:13Z
---

# research/g0_cycles/full_u_weighted_selection/occupancy

***

The [source-to-half-target sketch](_index.md) remains open. For its literal
A/B branch, all-period least-source descent follows from L11059. Exclusion
of every ordinary source without leastness remains open at unbounded
period. The finite exclusions include
[[theory/g0_cycles/L11061_block_context_threshold/_index|an exact occupancy/Farey threshold without a minimum upper premise]].
The [local-context estimate](local_contexts.md) has a finite ceiling when
it uses only a uniform growth factor. Reciprocal occupancy measures the
source's actual distribution of small boundary values.

## Exact closure and context packing

For $S_{k+1}=\lambda_k S_k+\mu_k$ with positive coefficients and positive
cyclic source, set $s=\min S_k$, $O=\sum s/S_k$ and
$\Lambda=\prod\lambda_k<1$.
[[theory/g0_cycles/L11057_weighted_context_occupancy/_index|L11057 gives the positive-affine occupancy bounds and ordinary context packing]].
Its estimates are

$$
\frac{s(1-\Lambda)}{\mu_{\max}}\le O
\le\frac{s(1-\Lambda)}{\Lambda\mu_{\min}},
\qquad
O\le2^L\left(1+\frac{sH_{J-1}}{G3^{27L}}\right),     \tag{1}
$$

where the second inequality requires a primitive ordinary source in the
literal alphabet, $G=2^{17}3^{31}$, and $H_n=\sum_{j=1}^n1/j$.
It holds for every nonnegative integer L. The first follows from positive
affine closure; the second uses the nonzero integer spacing of distinct S
values in each common-context class.

Choosing the least $L\ge0$ with $G3^{27L}\ge sH_{J-1}$ gives

$$
s(1-\Lambda)\le4\mu_{\max}
\max\left(1,\left(\frac{sH_{J-1}}G\right)^\eta\right),
\qquad \eta=\frac{\log2}{\log(3^{27})}.               \tag{2}
$$

This is a necessary restriction on a surviving ordinary order. It does
not exclude the remaining small-occupancy case.

A direct band version is useful for comparison. For
$W_c=\{k:S_k\le2^c s\}$, one has $|W_c|\ge O-J2^{-c}$.
More than $2^L$ such positions force a repeated context of length L.
If $G3^{27L}\ge2^c s$, its nonzero ordinary S difference is both at
least the divisor and strictly below it. Taking $2^c=2J$ yields the
sufficient condition $O>2^L+1/2$, with L the least nonnegative integer
satisfying $G3^{27L}\ge2Js$. The harmonic estimate in (1) avoids this
coarse factor J by packing all values within each context class.

The nine retained rational controls in L11056 pass both first tests.
All have threshold length zero and fail ordinary S; their small boundary
values already put a difference below G. The wide-excursion cases at
$J=1003,3001$ therefore do not test the remaining regime of large
minimum and small weighted occupancy. L11056's stronger all-root
coefficient certificates retain their separate warrant. A rational
strict difference alone is not a new universal coefficient bound.

The [compressed controls](discriminating_controls.md) do reach large
minimum with $sH_{J-1}>G$ and small O. They meet every harmonic inequality,
and one also meets all real run-size bounds. Actual repeated-word contexts
nevertheless give strict all-root majorants below $2^{-341}$ and
$2^{-521}$. Both still omit ordinary S.

## Why few weighted valleys is not few valleys

[[theory/g0_cycles/L11058_bounded_occupancy_many_valleys/_index|L11058 constructs a rational full-U family with bounded O and unbounded valley count]].
Its word is $(AB)^kA^d$, with d chosen so the block product slope
stays between two fixed numbers below one. The k expanding AB pairs
have k local minima, while their reciprocal contributions form a
convergent geometric sum. The final contracting run has a second bounded
reciprocal sum.

The exact tests at $k=10,100,1000$ give block lengths $31,287,2843$ and
exactly k strict valleys. Their certified occupancy bounds are all below
$563/20$. Each omits ordinary S. Thus a bound on O cannot be substituted
for an unweighted number-of-minima hypothesis using the real affine
geometry and full U alone. An argument using the ordinary conductor is
outside this counterexample's scope, but that additional input must be
supplied. A resemblance to few-minima cycle arguments establishes
no implication to a recognized published open problem.

## The remaining arithmetic input

The strongest retained ordinary-minimum estimates do not close (2).
For example, if a positive logarithmic-form estimate supplied
$1-\Lambda\ge cJ^{-133/10}$ in the near-one regime, (2) would give only

$$
s\le C J^{(133/10)/(1-\eta)}
H_{J-1}^{\eta/(1-\eta)}                              \tag{3}
$$

when $sH_{J-1}/G\ge1$. This conditional exponent comparison is weaker
than the retained global upper bound of order $J^{17/3}$. It is not
an invocation or verification of an additional logarithmic-form theorem.
The stronger quadratic minimum estimate has its finite-range restriction
$n<2^{65536}$ and cannot be extended to all J without another input.
Neither estimate conflicts with a fixed lower bound at unbounded period.

Likewise, context packing can force a large maximum, but no consumed
premise bounds the global maximum polynomially in J. Large excursions
remain possible in rational closed words.

The live continuation retains the actual word's context divisors and
mixed-form masses, together with the full ordinary S conductor. It needs
an arithmetic restriction on which small-occupancy orders can satisfy
that conductor, or a strict mixed form on every surviving order. The
retained excursion and large-minimum tests have strict all-root repairs,
but do not supply this assertion. A decomposition covering arbitrary physical sources is a
separate missing step. For the least-source target on the literal alphabet,
[[theory/g0_cycles/L11059_affine_anticycle_half_targets/_index|a common affine factor supplies the admitted boxed half word for every order]],
independently of these occupancy bounds. This consumes global leastness
after admission and is not an exclusion of all ordinary block orders.
The [legal half-target construction](target_admission.md) remains open
for arbitrary same-source paths.

## Controls

The native accelerated $5x+1$ cycle $13\to33\to83\to13$ has positive
offsets and $\Lambda=125/128<1$. The positive-affine part of (1)
therefore transports to this control and provides no multiplier
separation. Positive $3x-1$ cycles have negative forcing and do not
satisfy its positive-offset hypothesis. Neither control inherits the
literal A/B congruence. Absence from this alphabet or absence of a
primitive even-even antecedent is not sign or multiplier separation.

The existing $(10,16)$, $(23,37)$, L1077/L1078 and changed-forcing
controls retain their own hypotheses. No rational source is admitted as
an ordinary nonfixed competitor, and primitive-period leastness is not
used before that admission.
