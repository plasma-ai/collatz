---
name: theory/g2_divergence/L10269_changing_paid_tail_envelope/_proof
title: Changing paid-tail envelopes and moving signed directions — proof
desc: |
  Complete author proof with original-source accounting and explicit controls.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Changing paid-tail envelopes and moving signed directions — proof

Use the whole-source prefixes and root rows of
[[theory/g2_divergence/L10267_free_odd_scalar_price_envelope/_index|L10267, which identifies the free odd-scalar infimum with the rational row program]].
At a positive-depth anchor,
[[theory/g2_divergence/L10268_earliest_odd_root_image/_index|L10268 supplies the eligible odd cosets and the first rank-three endpoint]].
Write `x_t=P_t(z)>0`, `y_t=P_(t+1)(z)>0`,
`C_t=E_t/a_t`, `rho_t=2^t/a_t`, and `W_t=(z+C_t)/(1+C_t)`.
Here `C_t` increases, `1<=W_t<=z` decreases, and K_t increases.

## A changing all-future dual

On E, `y_t/x_t=3`; on C, it is `1+1/z_t` and lies in `(1,4/3]`.
Thus `|y_t-(3/2)x_t|<=y_t/2`. Since `sum c_t x_t=0`,

```
|F_1(z)| <= (1/2) sum |c_t| y_t
          <= (W_T/2) sum K_t |c_t|
          <= (W_T/2) K_U ||c||_1.
```

The middle inequality uses `y_t/K_t=W_(t+1)<=W_T`.
For output `sigma(p,-2^nu d-zp)` it bounds both certificates by
`W_T/(2d)`, with the whole scalar and row content unchanged.

For columns `(x_t,a_(t+1),y_t)`, the dual
`beta_T=(3/W_T,0,-2/W_T)` satisfies `|column dot beta_T|<=K_t`
for every t>=T. Its value at `(0,p,-2^nu)` is `2^(nu+1)/W_T`.
This is a changing feasible dual, not a claim that a finite optimal dual
remains feasible at the next level. The exact state transition is

```
E: C'=C,     rho'=2rho/3;
C: C'=C+rho, rho'=2rho;
rho_t z_t=z+C_t.
```

No consequence of the full-pd inequalities has been inserted into these
identities. They do not supply a cofinal improvement.

## The finite endpoint must be paid after rounding

If the leading output is free, optimize its value on the l1 unit ball
intersected with the one root hyperplane. A nonzero extreme point has
two nonzero coefficients of opposite signs; their ratio is fixed by
`c_i x_i+c_j x_j=0`. The exact free-direction envelopes are

```
endpoint: max_(i<j) |x_i y_j-x_j y_i|/[K_j(x_i+x_j)],
column:   max_(i<j) |x_i y_j-x_j y_i|/[K_i x_j+K_j x_i].
```

The endpoint formula cannot be transferred directly to a nearby target
with p odd: a tiny third coefficient can incur a later full K.
For each prefix endpoint u of rank three, the correctly charged value is

```
max_(T<=i<j<=u) |x_i y_j-x_j y_i|/[K_u(x_i+x_j)].
```

Maximize this over such u. It is an upper bound for high-precision target
certificates with a rank-three prefix. In a rank-two prefix, imposing the
root leaves only one output ray. Its rational leading/value ratio cannot
equal `-p/2^nu` for odd p at arbitrarily high nu: reduction fixes nu.
There are finitely many such prefixes, so they do not affect the limit.
If the window has no rank-three prefix, there is no arbitrarily high
eligible target family; the asserted maximum concerns windows that have one.

For the reverse inequality scale an optimizing pair to value -1 and
round its leading output to `p/2^nu` with p odd. A fixed right inverse
of the rank-three matrix corrects the O(2^-nu) error with columns at
or before u. Its cost tends to the pair cost, charging K_u throughout.
Every such prefix contains the earliest bank of L10268, so the odd
coset exists. L10267's rational-kernel approximation then gives the
same infimum with actual odd scalars. This proves the limiting formula;
it need not be attained at any prescribed finite precision.

## The all-tail limit under DIV

Let `C_infinity=lim C_t`, finite or infinite, and define W_infinity
as in the statement. For fixed positive-depth T let S_T be the limit,
as H tends to infinity, of the supremum of certificates over all finite
windows starting at T and all eligible pure-dyadic targets with nu>=H.
This limit exists because the suprema decrease with H. Use the same
definition for column payment. The upper bound above gives
`S_T<=W_T/2` in both cases.

An ordinary trajectory has infinitely many E-to-C transitions: an all-E
tail would eventually exhaust its finite binary valuation, while an all-C
tail reaches 2. At an adjacent E,C pair i,j=i+1 take `(3,-1)`.
Its exact endpoint value/cost ratio is

```
W_(j+1) (2z_j-1)/[4(z_j+1)].
```

Under DIV, z_j tends to infinity, so this ratio tends to W_infinity/2.
Choose such a pair after the earliest rank-three bank from T. The
rounding construction, retaining that earlier bank and the pair's actual
endpoint, approaches this ratio at arbitrarily high precisions. Thus
`S_T>=W_infinity/2`. Squeezing as T tends to infinity proves the
claimed limit. Column payment lies between this lower bound and the
same upper bound, so has the same limit.

The conclusion is a conditional geometric description. A bound valid
without H2 does not refute an as-yet-unproved contradictory consequence
of DIV+H2. In particular it neither refutes L528 nor proves that a
conditional contradiction strategy is impossible.

## Moving minimum-height originals lose their paid certificate

For a normalized row `x=c/sigma` with output `(A,B)` and last index U,
put `J=sum K_t|x_t|`. Monotonicity of C gives

```
J >= |A|(1+C_T),
|B-C_T A|(1+C_(U+1)) <= J(C_(U+1)-C_T).
```

For the first inequality use `a_(t+1)/K_t<=1/(1+C_T)`.
For the second expand `B-C_T A=sum x_t a_(t+1)(C_(t+1)-C_T)`
and use that `(C-C_T)/(1+C)` increases with C. Endpoint price is
at least J, so the same lower bounds apply to it.

For `A=p`, `|p+2^nu/z|<=1`, `|B|<=z`, one has
`|p|/2^nu -> 1/z`. If C_infinity is infinite, the first inequality
makes `2^nu/J -> 0` as T and nu tend to infinity. If C_infinity
is finite, it is positive because an ordinary source has a C step.
Then `|B-C_T p|/2^nu -> C_infinity/z>0`, while
`C_(U+1)-C_T<=C_infinity-C_T -> 0`. The second inequality
proves the same decay uniformly over all U. This does not apply to
fixed old anchors or to directions selected near the limiting C slope.

## Controls and scope

The exact depth-one full-pd control `z=2` has
`P_(2j)=(3^j,2(4^j-3^j))` and `C_(2j)=2(4/3)^j-2`.
Its signed supremum remains 2 by L10268, whereas these paid certificates
decay. H2 alone therefore cannot identify signed height with paid price.
The E/C ratio bound specifically uses the positive three-map slopes;
no native-five divergence exclusion is asserted. Signed cycles are
outside the positive-cone argument and remain intact.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/finite_witnesses|four finite endpoint repairs retain all original coefficients, contents and true endpoints]].
Their precision grows on fixed finite data, which is not cofinal
progress along one divergent source.
