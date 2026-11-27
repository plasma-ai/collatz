---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/donor_separation
title: "A paid merge without a delayed donor"
desc: "An ordinary signed-gap contraction with all prefix multiplier floors, but no delayed-template event at any of those targets for any future time."
tags: []
sources: []
created: 2026-10-28T07:40:00Z
updated: 2026-10-28T07:40:00Z
---

# A paid merge without a delayed donor

***

This is the author proof and finite certificate for
[[theory/g2_divergence/pole_excursions/L8408_paid_merge_donor_separation/_index|L8408's separation of a paid merge from actual future templates]].
All numerical sources here converge. None refutes an occurrence theorem
whose hypotheses require divergence.

## A signed gap trade before floor loss

Use the exact carry equation from
[[theory/g2_divergence/pole_excursions/L8407_gap_surgery_accounting/_index|L8407's guarded gap surgery]].
The words

```text
W=1111111101101010110110100110100101
V=11111101111010111111100011001100
```

have lengths $34,32$, the same odd count $22$, and
$4C_V-C_W=3\cdot3^{22}$.
Thus on the actual $W$-cylinder the identity gives $m=(n-3)/4$.
For its least positive representative,

$$
n=15818159871,\quad m=3954539967,\quad
T^{34}(n)=T^{32}(m)=28893736766.
$$

Every original multiplier through clock $34$ is at least one, and the
full original price ratio is $1/4$. The first even run of $W$ has length
one; a head requiring two consecutive even inputs is unavailable.
The first floor loss is at $35$. The complete orbit first reaches $1$
at $218$, and its full depth at the original is $D_n(0)=24$.
These assertions are exact finite checks of the retained words and orbit.

Two further retained words give the same ratio and formula at originals
$2380354495$ and $14049157759$, with companions $595088623$ and
$3512289439$. Their complete orbits first reach $1$ at clocks $144$ and
$224$, with full original depths $18$ and $21$.
No shortest-word or novelty assertion is made.

## All-future absence of the delayed selector

For the displayed original, at every target $0\le t\le34$ there is no
strict delayed template at any future endpoint. The exact criterion is
[[theory/g2_divergence/pole_excursions/L8406_delayed_template_criterion/_index|L8406's joint valuation-gain maximum $G_t(u)$]].
For all $t<u\le218$, the checker enumerates the actual odd-start suffixes,
tests their guarded inverses at $z_t$, and separately evaluates $G_t(u)$.
Both enumerations have no strict event. Exhausting this prefix alone would
not prove the all-future assertion. The remaining reduction is as follows.

A donor starting at $z_s\ge3$ and ending in the eventual $\{1,2\}$ cycle
has multiplier at most
$(z_u+1)/(z_s+1)\le3/4$, by positivity of the $x+1$ deposits.
A donor starting at $2$ has multiplier at most one. Neither can beat
$P_t\ge1$. A donor starting at $1$ has an alternating parity word.
For even length its gain is $(3/4)^r\le1$; for odd length it is
$(3/2)(3/4)^r$. The latter exceeds one only when $r=0,1$, giving words
$1$ and $101$. Neither supplies a paid integral inverse at any of the
specified targets. This exhausts all future endpoints and starting cuts.
Leading zeroes may be removed because doing so only improves the inverse
gain and leaves a later starting cut.

In particular the exhibited $32$-bit word $V$ never occurs after target
$34$. An independent binary check finds
$\max_{s>34}v_2(z_s-m)=10$, attained at $s=170$, $z_s=2495$; both eventual
cycle phases are included. The other two retained signed-gap words are
also absent after their targets, although their originals do have other
delayed-selector events near floor loss.

The false implication is therefore precise: a paid early merge, all
preceding multiplier floors, and bounded full depth at the ordinary
original do not by themselves provide a delayed donor before floor loss.
The divergent H2 implication remains open.

## All lengths of the recurrent cycle factors

For every target $t=0,\ldots,34$ of the displayed original, no inverse
factor of $(110)^\infty$ beats $P_t$. The same holds for source $27$
at targets $0,\ldots,58$, before its first floor loss at $59$.
These assertions concern all factor lengths, via a finite exact reduction.

The negative integer phases are $-5,-7,-10$. A factor $U$ of length $L$
and odd count $a$ from phase $p_0$ to phase $p$ has inverse at $x$

$$
m=p_0+2^L(x-p)/3^a.
$$

It is integral exactly when $a\le v_3(x-p)$. The two odd inputs in each
three-letter period make this a finite length budget. Every factor through
that budget is checked for each phase and target; the largest ratio
$P_U/P_t$, including the empty word, is one in each of the stated domains.
For the positive control $n=31$, the maximum is $9/8$, attained at targets
$0,1,2$ with $U=110,1101,11011$, all giving $m=27$.

Consequently any paid inverse-word bank on either excluded target set,
even allowing words of arbitrary length, is avoided by $(110)^\infty$.
That word has period multiplier $9/8$ and formal depth bound six. It
prevents the low-gain coverage certificate of
[[theory/g2_divergence/pole_excursions/L8409_inverse_bank_recurrence/_index|L8409's recurrence consumer]]
from succeeding on those fixed target sets. Its infinite realization is
negative, so this is not a positive divergent avoidance orbit.

## Controls and verification record

For the same $W,V,n,m$, the unchanged $3x-1$ formal endpoint residual is
$-94143178827/8589934592$; the unchanged $5x+1$ residual is
$-2377576226157257/8589934592$.
The general gap equation has cousins with their own carries, but the
specific positive contraction is not unchanged under these controls.
The whole target still needs a multiplier-three occurrence argument.

The proof is author-recorded, tier 0. The retained evidence recomputes the
ordinary paths and the finite obligations of both all-future reductions.
It does not infer a divergent theorem from a convergent trajectory.
