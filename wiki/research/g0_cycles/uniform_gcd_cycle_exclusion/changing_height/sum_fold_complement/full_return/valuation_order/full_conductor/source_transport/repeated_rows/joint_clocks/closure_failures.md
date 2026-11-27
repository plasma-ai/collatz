---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/closure_failures
desc: "Exact failures of closing a local ordinary lift by exponent padding, moving common reversals, and replacing word numerators by a free conductor lattice."
tags: []
sources: []
created: 2026-10-27T15:44:50Z
updated: 2026-10-27T15:44:50Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/closure_failures

***

The [current sketch](_index.md) retains two full source conductors. The
following failures identify specific missing inputs; none is a positive
ordinary forcing-one countercycle.

## A complete exponent clock still lacks both numerators

Start with the finite lift in L2358 and append two differing columns
and common letters. In six exact controls one can choose a primitive
complete word $\gamma$ of length $n$ and total $b$, with
$n\log_2 3<b<2n$ and

$$
3^n2^{-b}=r_{\rm initial}\pmod d.
$$

There is one differing end before the central cut, so
$r_{\rm initial}=-r_{\rm central}$; using the central sign here would
not repair the complete clock. The chosen clock makes
$d\mid2^{2b}+3^{2n}$ but does not clear the word-produced numerators.

A compact control has $H=1$, $f=25$, prescribed $d=25$, central root
seven and initial root 18. Use

$$
\gamma=(1,2,1,1,1,2,2,5,1,1,1,1,2,2),\qquad(n,b)=(14,23).
$$

The first half has normal flags; the second differs at zero-based
columns $\{1,5,6,12,13\}$. The exact complete clock is
$3^{14}2^{-23}=18\pmod{25}$. The unique closed rational planes are

$$
S=\frac{2266094175}{3605639},\quad
W_0=-\frac{19784932660907}{3729821465305},\quad
W_n=-\frac{347138200405051}{3729821465305}.
$$

The actual normalized difference denominator is $93245536632625$,
not 25. Both initial inverse values have denominator
$13448389738340854895$. The first inverse pair is positive in the
cone. All six controls pass the complete clock and primitive sum-word
test, and all six fail actual difference cancellation and ordinary sum
integrality. This refutes automatic padding in the changed-forcing domain.
No forcing-one selection theorem is refuted.

With $X=2^b$, $Y=3^n$, $C=f(B-1)$, positive word numerator $P$ and
signed second-half numerator $R_1$, the remaining equations are

$$
(X-Y)S=f(B+1)P,\qquad
(X^2+Y^2)W_0=C(XR_1+YP).
$$

The same word must produce both $P$ and $R_1$. The local CRT lift does
not enforce these equations; choosing their rational fixed point discards
the previously chosen local mean event. This is the precise failure of
that repair, not a restriction on all possible closing constructions.

## Common reversals

[[theory/g0_cycles/L2359_common_reversal_relocation/_index|The complete relocation counterexample]] preserves $S$ and literal primitive rank 12,
yet changes the first inverse pair from $(6010127597,128317817)$ to
$(4089636737/5,3886714241/5)$. The missing input is a complete
conductor-preserving surgery or a direct signed-path bound. Ordinary
normal-seed reachability after common reversals remains unproved.
Invoking eligible-output U to rule out a first high positive reset
would reuse the still-open sufficient supplier, not establish a new one.

## The free conductor lattice in the primitive-sum branch

Let $g_D=\gcd(D,B+1)$ and $g_M=\gcd(M,B-1)$. Put
$C_+=(B+1)/g_D$ and $W=(B-1)/g_M$. Choose an odd integer $Z$ with

$$
C_+Z=W+2B\pmod{4B},\qquad Z=1\pmod{g_D},
$$

and increase it by multiples of $4Bg_D$. Then $S=C_+Z$ has positive
odd inverse values, and the actual normalized coordinate denominators
are $g_D$ and $g_M$. The artificial numerators

$$
P_+=DZ/g_D,\quad P_-=M/g_M,\quad
E=(P_++P_-)/2,\quad O=(P_+-P_-)/2
$$

pass both complete *free-numerator* conductor tests. For large enough
$Z$, $E,O$ are positive, with $E$ odd and $O$ even. This provides only
one phase and artificial numerators, not weighted sums from the word.

At $H=42$, $t=819$, $a=1617$, the exact control has
$g_D=5$, $g_M=6223$, $Z=39585952302741$, $W=706740561$ and

$$
S=34820171882767799155687761,\quad
(l,\sigma)=(17410085941383899931214161,3958595230275).
$$

The word $(1^{800},43^{19})$ has these totals and 19 high positions,
but its actual numerator differs from $P_+$. Thus this test only
refutes the free-lattice relaxation; it does not refute actual-difference-conditioned sum noncancellation. Gap A still needs word-sensitive
arithmetic or a valid ordinary rank decrease.
