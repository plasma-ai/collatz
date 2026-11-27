---
name: theory/models_computation/L5846_zero_head_coverage_failure/_proof
desc: "Complete-prefix and terminal-signature exclusion, followed by a retained-offset capture cylinder."
created: 2026-10-27T22:57:11Z
updated: 2026-10-27T22:57:11Z
---

# theory/models_computation/L5846_zero_head_coverage_failure/_proof

***

The excluded language is precisely the unshifted production
H0 V^(t-e) J of
[[theory/models_computation/L5844_long_odd_head_normal_form/_index|L5844 with residual s=0]],
where H0 first sends g(0) to zero, a_H0=a_g+e and J strictly pays
from 2^(1-e). It is not the complete inverse language.

## A completed input that the compiler never captures

Original 13 takes one ou packet to boundary 15 and four o steps
to peak 80. Thus t=4, K=2 and B=(3^2-1)/2^3=1. The only possible
productive excesses have 2<=e<=4; their s=0 finishers meet the
reserve condition. For every prefix g of the peak's literal path
to 0, the complete count decoder finds no zero head of count
a_g+e, for e=2,3,4. This is a finite exact decision using
[[theory/models_computation/L5843_affine_count_decoder/_index|L5843's complete recursion]],
not a truncated inverse search. The path and all offsets are
recomputed by `terminal_complement.py`.

All subsequent tails are u extensions at 0. To exclude them without
a time cutoff, define sigma=2a-b on a completed literal path to 0.
Appending u preserves sigma. A zero-head excess e would require the
scaled companion 3^(t-e)B-1 to meet the peak at the same binary
clock, with ternary count a+e. Once both paths are at zero, this
requires sigma(companion)=sigma(peak)+2e.

The exact completed paths give:

| Input | (a,b) to 0 | sigma | Required sigma |
| --- | --- | --- | --- |
| Peak 80 | (34,61) | 7 | -- |
| Companion 8, e=2 | (2,7) | -3 | 11 |
| Companion 2, e=3 | (0,2) | -2 | 13 |
| Companion 0, e=4 | (0,0) | 0 | 15 |

Every companion finishes before the peak. Thus the finite prefix
test and these three unequal signatures exclude every later tail.
The executable proof also treats h=2,3 with their completed paths,
checking intervening u clocks if a companion finishes later. No
unresolved trajectory is assigned a terminal label.

This is an all-tail counterexample to the specified compiler's
universal coverage. Original 13 itself converges and is not a
counterexample to the target.

## Asynchronous meeting and its entire cylinder

Peak 80 reaches 6 with counts (33,56), while companion 8 reaches
6 by u, with counts (1,2). This yields the literal certificate

    f = ouoooouuouoouoooupooououooooopoooopuuupupooop,
    G = UVVPV,
    f(13)=6,  G(6)=9.

The full counts are (39,63) and (4,7). Exact affine composition
and the forward binary guard give, for every integer k>=0,

    n=13+2^63 k,   m=9+2^7*3^35 k.

All forward guards persist because the original shift is a multiple
of 2^63. All inverse guards persist because the meeting shift has
a factor 3^39, exceeding the four inverse ternary divisions.
The owner is nonnegative, and m<n since 3^35<2^56. Reversing G by
the literal S branches checks the common future again.

## Exact limit of the fixed suffix

Starting this same suffix at boundary x instead of at original 13
gives

    end+3=R(x+3)+D,
    R=3^33/2^53,
    D=6(2^54-3^34)/2^53 > 0.

For x+3=2w3^(2r), relative to the canonical original its linear
term alone has ratio R(9/8)^r. This is at least one for r>=5,
so the positive offset prevents payment. For r>=1 its shifted
endpoint has ternary valuation exactly one: the offset has that
valuation, while the linear term has larger valuation. There is
therefore no additional UV-pair reserve to restore descent.

This excludes that fixed suffix on long packets. It leaves variable
count heads, residual heads, actual-unit crossings and the complete
smaller-orbit grammar available. `asynchronous_repair.py` checks
the word, affine identity, lifted integer guards and the exact
packet cutoff with rational arithmetic.
