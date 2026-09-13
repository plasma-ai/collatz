---
name: research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/terminal_tails
title: Attaining the terminal-tail floor
desc: |
  Interval clipping realizes a 96-object terminal-tail partition of the
  332-start h50 PINCH complement, with a matching incompatible basis.
  A scoped author argument for changing the finite certificate language.
tags: []
sources: []
created: 2026-09-13T05:15:00Z
updated: 2026-09-13T05:22:21Z
---

# Attaining the terminal-tail floor

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/_index|..]]

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/terminal_tails/evidence/_index|evidence/]]: Check every member of the retained h50 terminal-tail partition and its incompatible lower-bound witness.

***

Fixing only a lower bound on the last valuation permits a complete h50
partition with **96 objects**, compared with the fixed-word minimum 153.
The construction contains 67 singletons, 4420 exact-prefix letters and 96
terminal thresholds. Its explicit incompatible basis proves matching minima
for objects and stored valuation parameters within the language below.

This is author-recorded finite mathematics. It establishes no exclusion
beyond the interval already covered by
[[theory/g0_cycles/L369_corner_slice_2e58/_index|L369's held 2^58 result]].
It is a separate certificate format, not an accepted version of the
parent's forced-word manifest contract. There is no larger-scale tail
construction or scaling law here.

## The finite grammar and soundness

Use the constants, odd map, safe PINCH complement X and legal depth bounds
of the
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/_index|parent soundness argument]].
Write `F=floor(T')`, `U=F+2^h`, `Q=2^100`, and
`T220=floor(T' 2^220)`. A nonempty support is the full finite set

    C(a,m;l,u) = {x : l<x<=u, x==a mod 2^m},

with `F<=l<u<=U`, contained in X. A terminal-tail object supplies an
exact word `p=(a_1,...,a_(n-1))` and an integer `e>=1`. It forces p
and `a_n>=e`. If `c=sum p`, the congruence required for this tail is

    3^n a + R_n == 0 mod 2^(c+e),    m>=c+e,

in addition to the exact earlier word. Here the affine recurrence is
`R_j=3R_(j-1)+2^c_(j-1)`. Evaluating the earlier word at the canonical
residue checks its forcing; `m>=c+e>=c+1` suffices for that earlier word.
Unlike an exact last letter, the tail needs no extra bit asserting that
the final quotient is odd.

For the synthetic word `(p,e)` put `c_n=c+e` and
`W_j=3W_(j-1)+2^c_j-2^j`. Use the same two strict inequalities:

    DIP:     (2^(c+e)-3^n) x_min > R_n,
    BUDGET:  Q_(p,e) T220 > 3^(n+1) Q (x_max 2^220-T220),

where direct expansion gives

    Q_(p,e) = 3 Q W_(n-1) + (3Q-2)(2^(c+e)-2^n).

R_n is independent of e, and both left sides increase with e at positive
x. Thus the test at e implies the original DIP or BUDGET test at each
member's actual last letter. The parent's proper-prefix and remaining-tail
guards still apply. BUDGET is weakest at x_max; a possible DIP inequality
has positive coefficient and is weakest at x_min. This derives a sound
finite certificate without a Haar premise or an assumed later continuation.

## Necessary resolution and a matching lower witness

Let `n_*(x)` be the first legal pointwise firing depth. At that depth,
with the actual earlier word, let `e_*(x)` be the least positive integer
for which one of the two synthetic tests fires at x. Choose DIP if both
fire at that least e. Set

    b_tail(x)=c_(n_*(x)-1)(x)+e_*(x).

The actual last valuation is an admissible e, so e_* exists. A legal tail
containing x cannot stop before n_*: monotonicity in its last valuation
would contradict the definition of first pointwise firing. At n_* its
minimum letter is at least e_*. At a later depth its necessary exponent
is at least `c_(n_*)(x)+1>b_tail(x)`.

For two members of any tail, subtract the congruences
`3^n x+R_n==0 mod 2^(c+e)`. Since 3 is odd, their difference is divisible
by `2^(c+e)`. Hence every object is a clique for the necessary relation

    x == y mod 2^max(b_tail(x),b_tail(y)).

The greedy maximum-threshold rule in
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/clipped_partitions/_index|the fixed-word clipping argument]]
applies to any such relation: choose a remaining x with maximal b_tail,
remove its closed neighborhood, and repeat. The removed sets are cliques
and the representatives form an incompatible set I of the same cardinality.
Any complete tail family needs at least `|I|` objects and at least
`sum_(x in I) n_*(x)` stored valuation parameters (exact-prefix letters
plus one threshold per object). It also needs at least
`sum_(x in I) (n_*(x)-1)` exact-prefix letters. Extra objects cannot
lower either sum, since their contributions are nonnegative.

## Why clipping attains these bounds

The following argument applies at h50, h54 and h55 when every candidate has
a legal pointwise certificate. Only the h50 tail witness is retained here.

First consider h<=54. For a nonsingleton tail `m<=h-1<=53`. If its
minimum-letter word passes DIP, then `3^n<2^m<=2^53`, so n<=33.
Positive prefix letters give

    R_n <= 2^(m-n)(3^n-2^n)
         < 2^20 3^33 < F.

The positive integer `2^m-3^n` therefore proves DIP at every x above F
sharing that earlier word, including synthetic terminal words at this
minimum exponent. A prior exact-word DIP has an even smaller cumulative
valuation and satisfies the same bound.

At h55 the cumulative valuation could instead be 54, allowing n=34.
The PINCH restriction supplies the extra information missing from that
coarse estimate. Its cutoffs are nonincreasing with z, and exactly

    theta_31 = 11235040752160831571958
             > U_55 = 11235037719890040221269.

Consequently every candidate in these slices has `z>=32`. Put `t=z-1`:
the first t>=31 letters are ones. A synthetic DIP word cannot end before
the first non-one letter, so `k=n-t` lies in 1..3. If C is its total
valuation, C<=54, splitting the affine sum after those initial ones gives

    R_n <= 3^k(3^t-2^t) + 2^(C-k)(3^k-2^k)
         < 3^34 + 27*2^51
         = 77475776669168265 < F.

Thus DIP is uniform above F in this case too. The same argument applies
to a prior exact-word DIP. This uses the actual finite PINCH geometry,
not an assumption that an arbitrary shallow word begins with many ones.

Take a greedy representative x with `m=b_tail(x)<h`, first depth n,
and least terminal letter e. Every remaining neighbor y has the same
earlier word p and actual last letter at least e. It cannot have first
firing depth later than n: that would give
`b_tail(y)>=c_n(y)+1>=m+1`, contrary to the greedy maximum.

If x's minimum-letter test is DIP, the uniform bound already certifies
its whole in-slice tail class. Otherwise consider any neighbor y. An
earlier first DIP for y would also be an earlier DIP for x, contradicting
n. A first DIP at depth n with y's least terminal letter f also cannot
occur: `b_tail(y)<=m` gives `f<=e`, and uniform DIP would make x fire
at f. This contradicts either the minimality of e or the DIP tie rule.

Thus y first fires BUDGET. If that happens at depth n, its least letter
is at most e, so terminal monotonicity certifies it at e. If it happens
earlier, all of that earlier word is shared with x. The normalized BUDGET
bound is nondecreasing under every appended positive letter, as proved in
the fixed-word argument. Appending the rest of p and then the synthetic
letter e therefore certifies y too. In particular it certifies the largest
member u of the greedy group.

The first `z-1` letters for `z=v_2(x+1)` are ones and cannot fire either
test. At depth z a synthetic terminal e=1 cannot fire either. Therefore
`m>=z+1`, and the tail fixes z. Start with the support

    C(x mod 2^m,m; max(F,theta_z-1),u),

where theta_z is the exact safe keep cutoff. It is a certified subset of X.
When it overlaps an earlier finer support, raise that older lower clip to
u. All intersecting classes have the same initial PINCH lower endpoint,
so this removes only an initial interval. No old representative is removed:
that would put two incompatible representatives in a valid common tail.
An earlier singleton cannot overlap for the same reason.

For `m>=h`, use the representative's singleton interval `(x-1,x]`.
The same trimming induction as for words gives disjoint complete coverage,
one object per representative, with precisely its first-depth prefix and
one terminal parameter. All three lower bounds are attained.

The h55 soundness link is therefore available, but no h54 or h55 tail
construction is supplied by the h50 executable. Larger finite objects,
their exact lower witnesses and their consumer remain separate work.

## Exact finite product and the next question

The [retained h50 partition and incompatible basis](evidence/assets/tail_2e50.json)
have zero residual on the 332-start PINCH complement. The complete check
enumerates that finite complement from exact cutoffs, verifies every
support's occupancy, forcing and extremal test, and traverses every member
to check the actual earlier word and terminal tail. It independently
recomputes the basis thresholds from literal odd-map steps and verifies
pairwise incompatibility. The parent checks are author checks; they confer
no independent tier.

Run from the repository root:

```sh
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/terminal_tails/evidence/main.py
```

This concrete construction answers the question whether the tail grammar
can beat 153 fixed-word objects on h50. It does not decide whether it saves
total storage or checking work on larger inputs. The useful next question
is an exact construction and separately specified consumer on a larger
admitted finite slice, preserving occupancy and residual accounting while
measuring explicit parameters, bytes and required witness traversal.

To regenerate the h50 input, pass `--construct PATH` to the same entry
point. Discovery is deliberately a bounded quadratic routine on 332 starts;
it is not a large-input implementation. The generator and checker share
the literal first-threshold helper, while support checks replay the
unexpanded recurrences and every actual member. Their agreement is an
author check, not source-separated production review.


[[theory/g0_cycles/L722_clipped_terminal_tail_partitions/_index|L722 carries this terminal-tail soundness and attainment theorem at author tier 0]],
including only the retained h50 numerical construction. The
[combined result](../combined_result.md) compares its 96 objects and 4516
parameters with the fixed-word minima in their different cost units.
