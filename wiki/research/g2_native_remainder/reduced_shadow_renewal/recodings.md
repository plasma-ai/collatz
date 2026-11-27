---
name: research/g2_native_remainder/reduced_shadow_renewal/recodings
title: Recoding repairs and their complete initial prices
desc: Known literal phases pay one output, while universal self-maps and the fixed remainder slope meet all-depth obstructions; arbitrary shrinking consistency is open.
tags: []
sources: []
created: 2026-10-28T23:20:00Z
updated: 2026-10-28T23:20:00Z
---

# Recoding repairs and their complete initial prices

For a binary source $128z_{i+1}=243z_i+c_{s_i}$, the known
[[theory/g2_divergence/native_remainder/L9158_anticipating_native_recoding/_index|ordinary recoding]]
is $W_i=(17z_i-60+20s_i)/32$. It gives one initially smaller output,
with five even branches per seven-letter block. The
[[theory/g2_divergence/native_remainder/L9166_recoding_consecutive_windows/_index|explicit window construction]]
pays the same $b=c=2$, $C=92$ from every literal anchor, waits for height
using $27/32<1$, and has product gain from length 77 onward. Every reset
is paid on that output. This is not the upper estimate for
$R=(13r-c_0)/128$.

## The partial trackers are literal phases

On an initial source-symbol-zero cylinder the advertised affine formulas
are exactly
$$
\frac{34r-56}{128}=S(W_0),\quad
\frac{51r-84}{128}=S^2(W_0),\quad
\frac{78r-8}{128}=S^2(U_0),\quad
\frac{117r-12}{128}=S^3(U_0),
$$
where $U_0=(13r-12)/16$. Its two intercepts are $-3/4,-1/2$ and
its transition words are $1011110,1011101,1110110,1110101$.
Exact affine substitution verifies all four phase identities for both
following symbols. These are phases of known recodings, not four new
recurrent constructions. A search with a restricted intercept range
cannot classify all such outputs; in particular a range omitting the
intercept of $W_0$ omits the known slope $17/32$ itself.

One can select a tail of $W$ once from the first two source symbols:

| Source pair | Selected literal clock | Output as $\alpha r+\beta$ |
| --- | --- | --- |
| $00,01$ | $1$ | $(17/64)r-7/16$ |
| $10$ | $8$ | $(4131/8192)r-159/1024$ |
| $11$ | $5$ | $(459/1024)r-39/128$ |

After this initial choice it is one fixed ordinary output, so the window
construction applies to its whole tail. For a later binary entry $z_T$,
however, the output must be below the original $r$, not merely below
$z_T$. The sufficient uniform price is
$$
z_T<\frac{8192}{4131}r;
$$
each row's exact negative intercept gives its slightly less restrictive
individual inequality $\alpha z_T+\beta<r$. No theorem supplies that
entry price. A tail of a known shrinking recoding gives neither a scale
tending to zero nor arbitrary-H2 extraction.

## Two all-depth obstructions and their precise limits

The
[[theory/g2_divergence/native_remainder/L9163_affine_self_recoding_barrier/_index|self-recoding obstruction]]
rules out a universal same-clock, same-two-deposit affine contraction
with bounded dyadic intercepts. Its late-pulse argument allows bounded
history memory; it is not restricted to one intercept per future context.
It applies to the length-three and length-eleven dictionaries too.
Its two-endpoint proof does not apply when 21 output deposits are allowed.

At the designated slope $13/128$, the separate
[[theory/g2_divergence/native_remainder/L9164_fixed_remainder_recoding_barrier/_index|five-one obstruction]]
does allow all 21 deposits. Constant rational inputs force the initial
remainder intercept; an arbitrarily late source switch forces a four-one
block. Positive ordinary finite guards realize that failure at every
finite anticipation depth. This is not an obstruction to variable-count
windows or a construction using only the unknown ordinary source.

Both results use rational inputs because universality requires them.
Neither negative rational test inputs nor changing positive finite lifts
exclude an ordinary infinite language. Unbounded intercepts, variable
slopes or clocks, and source-specific constructions need new positive
output and original-price arguments; none is supplied merely by lying
outside the two theorems.

## The larger-alphabet common-state first test

For slope $\alpha=A/128^d$, an intercept state is $\beta=B/128^d$.
All bounded universal strategies into the 21 deposits satisfy
$$
-\frac{729}{115}+\frac{136}{115}\alpha
\le\beta\le
-\frac{96}{115}+\frac{172}{115}\alpha.
$$
For every future source context $w$ of length $d$, let $r_w$ be its
ordinary residue modulo $128^d$. Integrality requires
$B\equiv-Ar_w\pmod{128^d}$. Retain **all** such $B$ in the interval,
allowing history-dependent carry. A transition to context $w'$ must obey
$$
E=\alpha c_{w_0}+128\beta'-243\beta,
$$
with $E$ an actual five-one deposit. For each next input symbol the
output's native residue gives at most one successor. Iteratively deleting
a state with a missing successor computes the greatest finite safe set.
A universal strategy exists in this finite grid exactly when every
initial context has a surviving state.

The complete bounded-history tests are:

| Anticipation $d$ | Slopes $A/128^d$ tested | Surviving slopes |
| --- | --- | --- |
| $1$ | all $127$ with $0<A<128$ | $17/32,13/16$ |
| $2$ | all $16383$ with $0<A<16384$ | $17/32,13/16,459/512$ |

The third slope is $(17/32)(27/16)$, a fourth literal phase of the known
output, not a smaller family. The designated $13/128$ fails through
$d=8$, consistent with its independent all-depth proof. The finite
constant-input graph on $n/115$, $-729\le n\le-96$, has 31 surviving
states: 21 fixed points and ten states entering one in one block.
This is not a classification of rational Collatz trajectories.

These grids give neither a uniform floor $\alpha\ge17/32$ nor a
construction below that floor at arbitrary depth. The
[[theory/g2_divergence/native_remainder/L9159_finite_period_scale_barrier/_index|finite-period compatibility theorem]]
supplies isolated periodic compatibilities, not a common strategy on
overlapping contexts. A shrinking universally bounded family would
prove standalone GE_bin through L9158's explicit price $\alpha<1/r$;
its common-state consistency remains the missing input.

The first meaningful successor test is to turn those isolated periodic
compatibilities into one history-dependent invariant set, verifying every
successor and the original price, or prove a new all-depth lower bound
for the 21-deposit set. The depth-one and depth-two games above are the
finite baseline. Enlarging that baseline alone does not provide either
argument. No unblocked construction of this repair is held.
