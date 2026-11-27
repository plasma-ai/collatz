---
name: research/g2_original_source_carry/shadow_accounting
title: The open positive-shadow accounting step
desc: Exact rational shadow tests expose the failed universal-growth charge and locate the
  missing correlation with actual input growth.
tags: []
sources: []
created: '2026-10-27T18:00:00Z'
updated: 2026-10-27T21:26:31Z
---

# The open positive-shadow accounting step

***

All proofs and computations on these pages are author-recorded, tier 0.
No independent review or formal verification is asserted. A theorem whose
hypotheses include a carry-return condition proves the conditional implication
only; none of these pages supplies that condition for every divergent H2 orbit.

For the positive shortcut map $T$, write $x_t=T^t(n)$,
$y_t=T^t(y_0)$, $z_x(t)=x_t+1$ and $z_y(t)=y_t+1$. Let $O_x(t)$ and
$O_y(t)$ count odd steps before clock $t$, and put $\Delta_t=O_y(t)-O_x(t)$.
For any fixed $a_0>0$ define the actual coordinates

$$
a_t=a_0 3^{\Delta_t},\qquad z_y(t)=a_tz_x(t)+b_t.
$$

These coordinates always refer to the same two ordinary positive integers.
With their actual parities $\epsilon_t,\eta_t$, substitution into
$z'=3^\epsilon z/2+(1-\epsilon)/2$ gives

$$
a_{t+1}=a_t3^{\eta_t-\epsilon_t},\qquad
b_{t+1}=\frac{3^{\eta_t}b_t+1-\eta_t-a_{t+1}(1-\epsilon_t)}2.
$$

Set $d(x)=v_2(x+1)$, $J(x)=2^{d(x)}\operatorname{oddpart}(x+1)^9$, and
$D(x)=\sup_{s\ge0}(3d(T^s(x))-2s)$. The last supremum is finite:
$z(T^sx)\le(3/2)^sz(x)$ and $27<32$. H2 means cofinal pd clocks of
bounded depth; a clock at $x$ is pd when $D(x)=3d(x)$.

## The normalized carry identity

For `P_x(t)=3^O_x(t)/2^t` and the analogous P_y, put

    L_x(t)=z_x(t)/P_x(t)
          =z_x(0)+sum_(s<t,epsilon_s=0) 2^s/3^O_x(s).

The exact identity is

    b_t=P_y(t)*(L_y(t)-a0 L_x(t)).

It follows directly by substituting the two coordinates. Bounded b implies
an `O(1/P_y(t))` difference; if P_y tends to infinity and both L limits
exist, it implies `L_y(infinity)=a0 L_x(infinity)`.

[[theory/g2_divergence/L4676_completed_carry_excess/_index|Reciprocal summability supplies these finite limits and multiplier growth on every divergent ordinary source]].
Equality of two limits without the displayed rate still does not bound b,
or its odd-count defect. It also does not select a paid original source.
The [[research/g2_original_source_carry/signed_tails|signed-tail account separates these unresolved inputs]]
and records an exact failure of simple monotone return charges. No density
or entropy measurement proves an integer exceptional set empty.

## Charging output odd runs

There is an exact positive-shadow description of a proposed deep output
run. At a negative carry state, put `q=-b/a-1`. Its image under that
affine state is -1. Following q's rational input itinerary therefore
keeps the rational output all odd. Positive actual inputs with a sufficiently
long matching prefix give the corresponding finite all-odd output segment.
This observation keeps the original pair and does not assert a rational
shadow to be a positive integer source.

For the original three graph states, the translated original state and
the translated source's restored depth-three state, the five q values are

    73/43, 77/43, 37/43, 21157/43, 1374157/43.

Their exact rational orbits have respective transient lengths
22,67,68,163,113 and then the same positive 11-cycle, with parity word
10001000001. The cycle ranges from 1/43 to 56/43 and has multiplier
`mu=27/2048`. These are five completely checked shadows, not a theorem
about all positive rationals of denominator 43.

They show why the zero-shadow estimate cannot simply be reused. If
`gamma=(1/11)log(2048/27)`, a price-floor argument during a long visit to
one of these contracting shadow itineraries gives an output-run bound of
the form

    run length <= log(input size at entrance / original floor)/gamma + O(1).

Using only the universal prior growth bound `(3/2)^u`, its coefficient
would make `3 run length-2u` uniformly bounded only if

    gamma >= (3/2)log(3/2).

For this actual cycle that comparison is false: after clearing powers it
would require `3^39<=2^55`, whereas the strict reverse holds. This is
an exact failure of that proposed **bound**, not a constructed global
minimum with such a burst.

The smaller prior growth rate of a constant-three input prefix would
make the comparison valid (`3^123<2^220`). Arbitrary H2 does not give
that rate. Thus a viable repair must correlate the **actual accumulated
input growth** with the particular shadow reached by the original
carry process. A worst-case growth estimate plus separate rational
cycle classification is insufficient. The coupled accounting needed
to prove that correlation, and coverage of all changing-count states,
remain open.

The proposed charge must correlate actual accumulated growth with the
specific input shadow $q=-b/a-1$, including its full transient. The
[[research/g2_original_source_carry/finite_repairs|literal return circuits have expanding transients and include a positive integer shadow reaching 1,2]],
so the five-cycle calculation does not classify later shadows. The
[[research/g2_original_source_carry/center_accounting|variable-center arithmetic instrument]]
retains the missing primitive height and count-defect costs. The original
global $J_9$ floor would have to pay their accumulation to force a paid
common future or negative-interval returns with a complete gap bound.
The zero-shadow charge is proved in
[[theory/g2_divergence/L4675_paid_translate_full_depth_escape/_index|L4675; it excludes that particular full-D trap]].
The five positive-shadow first tests above show why the universal prior
growth estimate alone fails. They do not establish a universal rational
orbit classification. In this slope family the odd denominator of $q$
divides $43\cdot3^{\max(0,\Delta)}$; a denominator-43 reduction itself
requires $\Delta\le0$. Coverage of all actual states and the required
coupled growth inequality remain open.

## Controls and ordinary integrality

The divergence lemma uses the **positive** even deposit in z=x+1. The
signed map's homogeneous coordinate z=x-1 instead has even branch
`(z-1)/2`. Its native positive cycles at 1,5,17 have multipliers greater
than one, not less; the cycle at 1 also has z=0. The key exponential
decay step of the negative-carry divergence lemma therefore fails on those signed cycles. This is
an explicit sign/positivity distinction, not a claim that a general
carry identity distinguishes the maps.

For 5x+1, z=3x+1 has the positive even deposit, so the elementary
negative-carry divergence lemma has the same analogue. Its native cycles
at 1,13,17 were replayed and do not satisfy the divergent-input premise.
The ternary graph prices and the original full-envelope/minimum arguments
still require the literal ternary arithmetic, including 27<32. No
quinary divergent orbit is excluded by a supplied price or continuation
theorem here.

All negative cycles used as *shadows* in these finite examples are explicitly
rational bookkeeping for finite positive realizers. They are not ordinary
positive suppliers. Every ordinary source remains in its originally paid
bank, both affine coordinates are retained, the binary guards are complete,
and both ternary input classes are checked. No new initial coverage of the
deep Mersennes is supplied; the obstruction and half-source interface in
the Mersenne box theorem retain their stated scope.

For $5x+1$, substituting five into the first graph tile changes its
required deposit from 4 to 33. The displayed output deposit stays 4.
Also $125>32$, so the ternary universal full-envelope estimate does not
transfer. These are literal arithmetic distinctions, alongside the
positive-deposit step of the divergence lemma. The failed cutoff does
not imply infinite quinary D: with depth $v_2(3x+1)$ the native cycle
1,3,8,4,2 has full $D_5(1)=6$.
