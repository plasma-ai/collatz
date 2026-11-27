---
name: research/g2_original_source_carry/finite_repairs
title: Literal return repairs and their finite scope
desc: Exact original-source fixtures repair immediate reset failures, expose expanding shadow transients, and bound the conclusions of finite continuation and periodic-partner tests.
tags: []
sources: []
created: 2026-10-27T21:20:00Z
updated: 2026-10-27T21:20:00Z
---

# Literal return repairs and their finite scope

***

All fixtures use the same original formula
$m=(43n-21221)/64$, initial slope $43/64$ and carry $-1325/4$.
Each fixture retains its own two positive integers throughout. The
[[theory/g2_divergence/L4678_fixed_formula_shadow_bursts/evidence/_index|exact evidence retains the input words, both ternary completions, and literal witnesses]].
The conclusions are author-recorded finite statements, not global minimum
or divergence certificates.

## Resets and repeated returns

For six long fast bursts, an immediate output-even reset returns the
carry to $[-400,-1/1024]$ after respectively 47,63,74,91,146,284
steps. Every such completion violates the original input floor, first at
clocks 204,335,408,568,675,909, in both ternary classes. The first and
last return states are $(\Delta,b)=(0,-214)$ and $(5,-16305/64)$.
The finite return exists; its price-floor preservation fails.

Preserving the lookahead and adding growth repairs particular failures.
After the second burst, eight extra depth-eight blocks and a 50-step
reset give a floor-preserving return at clock 403, defect $-17$.
Thirty-two such blocks and a five-step reset give one at clock 574,
defect $-76$, with full return depths 1 and 13. Shortening the first
burst to each of 4,8,12,16,24,32,40,48,56,64,72,80 also gives
floor-preserving resets. Some full output depths at their returns are
large: 647 or 641 for length 56, and 801 or 795 for length 72.
Those future depths need not lie within the verified floor interval.

A greedy two-circuit menu can fail while another finite continuation
succeeds. The retained six-circuit word has these returns:

| Clock | Defect | Carry | Full input D | Full output D |
| --- | --- | --- | --- | --- |
| 84 | -9 | $-8338327/26244$ | 12 | 76 |
| 146 | -14 | $-2724701407/11337408$ | 7 | 120 |
| 230 | -20 | $-222612284525/1033121304$ | 9 | 146 |
| 349 | -21 | $-17061170704561/55788550416$ | 22 | 124 |
| 632 | -36 | $-11993432800028873357/44472484532444184$ | 22 | 179 |
| 785 | -36 | $-213662222769548547641/1067339628778660416$ | 1 | 21 |

The two originals have 2072 and 2073 bits, $D(n)=12$, $D(m)=29$,
strict source payment, and the forward floor through clock 785.
There are 407 pd clocks with full input $D\le39$ in that window.
The whole output envelope has minimum 27 over clocks 20 through 664.
Six finite returns do not bound the complete future return envelope.

The selected output odd runs start at 36,99,158,253,460,665 and have
lengths 32,32,48,64,112,80. Their actual positive shadows have
transients 257,220,377,310,500,404, all longer than the selected runs.
The first three input runs expand, with multipliers
$3^{22}/2^{32}$, $3^{23}/2^{32}$, $3^{34}/2^{48}>1$.
At clock 460 the shadow is the positive integer
56892500057120636633150911; it reaches the cycle 1,2, whose multiplier
is $3/4$, rather than the eleven-cycle multiplier $27/2048$ reached
by the other five. Even constant-three growth fails the former rate
comparison, by $3^{26}>2^{40}$. Actual transients and the reached cycle
must both be charged.

## Raised margin targets and a bounded menu

A second word realizes increasing **targets** 32,64,96,128,160.
Its actual margins are not monotone:

| Return clock | Burst | Reset | Actual margin | Defect |
| --- | --- | --- | --- | --- |
| 129 | 48 | 18 | 58 | -7 |
| 319 | 112 | 63 | 270 | -16 |
| 527 | 112 | 63 | 144 | -12 |
| 729 | 112 | 57 | 144 | -9 |
| 962 | 128 | 72 | 204 | -10 |

Both originals have 2452 bits, $D(n)=12$, the forward floor through
962, and 496 pd cuts with full input $D\le39$. The final full output
depths are 4332 and 4326, caused beyond the checked floor interval.
These are not minimum-preserving infinite covering examples.

From the last state, the retained broader menu allows growth depths
2,3,4,6,8,12,16; repetition counts 1,2,4,8,16,32; and bursts 32
through 640 in increments of 32. It retains the six input guard bits,
one zero, and two additional depth blocks beyond the growth cut, then
requires the next margin to exceed 204 by at least 32. There are 611
eligible candidates. Twenty growth states have nonnegative carry, so
that regime is included. Of 509 negative burst endpoints, 27 fail the
specified reset and 482 violate the literal original floor; none passes.
The other 102 endpoints are nonnegative. This is only the declared menu.

The floor exclusions are exact, not homogeneous approximations. If a
word has $O(t)$ input odds before $t$, then

$$
\frac{z_x(t)}{P_x(t)}\le z_x(0)+2^t-1.
$$

The positive completion has $z_x(0)\ge2^\ell$, so its actual $J_9$
ratio is at most its homogeneous ratio times
$(1+2^{t-\ell})^9$. Each of the 482 exclusions passes the resulting
strict integer inequality. One certificate occurs at clock 1054, depth
six, with 665 input odds, for a proposed return at 1270. No all-state
barrier follows from these finite failures.

## Rational periodic partners

The 224 input template has odd modulus $M=4513$; the depth-eight
template has $M=6049$. For the rational original pulled back through
$P$, integer translates of the output have residue $43/64$ times
the input residue after multiplying by $M$ and reducing modulo $M$.
The input residue is a unit. A shortcut step multiplies it by $1/2$
or $3/2$. Exact group calculations give:

| M | Order of 3 | Exponent giving 2 | 43 in the group generated by 3 |
| --- | --- | --- | --- |
| 4513 | 376 | 240 | no |
| 6049 | 1441 | 161 | no |

Thus no integer translate of either rational template has a common
future with its rational input. This excludes no common future for a
positive finite lift after it leaves the template.

For same-density periodic partners the necessary lattice equation is
$43\,3^\Delta E_{\rm input}=64 E_{\rm output}\pmod M$.
Enumeration gives no partner in lengths 11 and 22 with weights 8 and
16 for the 224 template, nor in lengths 9,18,27,36 with weights
8,16,24,32 for depth eight. Only 165 words in the length-22 domain
meet its denominator condition; in each depth-eight domain only the
nine repeated one-period words do. These finite domains do not classify
arbitrary-period or changing-density partners.

The stronger
[[theory/g2_divergence/L4678_fixed_formula_shadow_bursts/_index|fixed-formula expanding-burst family]]
and the [[research/g2_original_source_carry/defect_bursts|fixed-negative-carry family with varying initial depth]]
isolate which original costs these tests leave unpaid.
