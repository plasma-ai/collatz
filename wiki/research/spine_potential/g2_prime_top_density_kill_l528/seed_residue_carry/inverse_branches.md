---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/inverse_branches
title: Inverse branch phases and source-dependent run budgets
desc: Exact branch phases and ordinary-source height remove power and length cutoffs at a fixed run count; local tail and valuation inventories fail, while infinite acceptance remains open.
tags: []
sources: []
created: 2026-10-28T04:31:12Z
updated: 2026-10-28T04:31:12Z
---

# Inverse branch phases and source-dependent run budgets

The target is L528. If n is the least positive divergent source with
cofinal bounded-depth pd times, any positive smaller ancestor of an
actual endpoint contradicts that minimality: divergence and H2 pass
to a finite attachment of the same tail. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/word_acceptance|word-dependent acceptance construction]]
retains n and every original-prefix cost. Its infinite acceptance
supplier remains open. This page makes a further finite interface
complete without assuming termination of every canonical inverse ray.

## Canonical chains and genuine branches

Write I_e(y)=(2^e y-1)/3. If 3 divides y there is no inverse step.
Otherwise the least allowed exponent is e_0=1 for y=2 modulo 3
and e_0=2 for y=1 modulo 3. Every possible exponent is e_0+2j,
j>=0, and

$$I_{e_0+2j}(y)=4^j I_{e_0}(y)+(4^j-1)/3.$$

Let G(y)=I_e_0(y). Every finite inverse path decomposes uniquely
into canonical G segments separated by choices j>0, called genuine
branches. A mandatory exponent two is not a genuine branch. Repeated
vertices close a finite cycle; unrestricted G termination is not a
premise. On an F prefix, with F={110,1110}, the original reversed
odd history uses only exponents one and two, so G retraces it.

For (a,b)=(3,-1) or (5,1), use I_e(y)=(2^e y-b)/a. The same
decomposition has e_0 the least solution of 2^e y=b modulo a,
p=ord_a(2), and branch multiplier 2^(p j). Here p=2 or 4.
These identities themselves distinguish no divergent orbit.

## Eliminating one branch parameter exactly

Fix a branch input y and a following inverse word e_1,...,e_r.
Let E be its exponent sum, and compute its offset by
D_0=0, D_(i+1)=2^e_(i+1) D_i+b a^i. With s=r+1, set

$$A=2^{E+e_0}y,\qquad C=b2^E+aD_r,\qquad B=2^p.$$

The final source is

$$m_j=\frac{AB^j-C}{a^s}.$$

The accepting branch powers are exactly the ordinary integers j>=1
satisfying both

$$C<AB^j<C+n a^s,\qquad B^j=CA^{-1}\pmod {a^s}.$$

A and C are units and their ratio is one modulo a. For a=3,
v_3(4^(3^h)-1)=h+1: the base case is 4-1=3, and cubing
1+3^k u with 3 not dividing u increases the valuation by one.
Thus the powers of 4 exhaust the subgroup congruent to one modulo
3, giving exactly one phase j modulo 3^r. Its digits lift uniquely
by testing the three possibilities at each level. For a=5, the
same binomial argument gives v_5(16^(5^h)-1)=h+1 and a unique
phase modulo 5^r. The strict size interval is finite in both cases.

Final divisibility implies divisibility at every intermediate inverse
step, since the remaining coefficients are powers of two and hence
units modulo a. Reading forwards from the final positive integer
shows positivity of every intermediate state for the three maps.
This proves exact elimination of j for a fixed suffix. It does not
exhaust all suffixes.

The [[theory/g2_divergence/L4720_inverse_height_envelope/_index|positive-source height envelope]]
also bounds all powers j when only a maximum remaining length R is
specified. Each candidate then has a single canonical continuation.
At depth r the phase is one class modulo 3^r; once that modulus
exceeds the allowed power range, at most one ordinary j occupies
each class. This is exact enumeration, without a distributional
assumption on phases.

## Full original-source prices

Retain the actual original prefix

$$2^L y=3^o n+B_0.$$

For a full alternate inverse word of length r, exponent sum E and
offset D, the source and its true excess costs are

$$m=\frac{2^E(3^o n+B_0)-2^L D}{2^L3^r},\qquad
\Delta o=r-o,\quad\Delta L=E-L.$$

Canonical compression changes none of these quantities. The asset
`evidence/assets/inverse_path_witnesses.json` gives the complete words.
An all-exponent inverse search through radius 32 proves the minimum
odd count in each row; m is a witness, not asserted the least source.

| n | F word | Endpoint | Smaller m | Minimum inverse odd count | True excess (odd, twos) |
| ---: | --- | ---: | ---: | ---: | --- |
| 188629308582567 | 32 | 358100953012219 | 176640523080519 | 12 | (7,11) |
| 753147 | 222 | 1072354 | 705279 | 13 | (7,11) |
| 619468888059 | 2223222 | 2119231573150 | 580097065727 | 22 | (7,11) |
| 1275 | 22 | 1615 | 1007 | 8 | (4,6) |

The first path has one genuine branch; the next two have two. The
common seven-step excess is not a universal minimum, even after
excluding descents using G alone. At n=1275 the G chain terminates
without descent, but the inverse word

$$(2,3,1,1,2,1,1,1)$$

gives m=(64n-33)/81=1007. Its full count is eight and its exponent
sum is twelve, against four and six originally. This is the existing
universal state 2n+1 followed by the tail (2,1,1,1). The joint phases
are n=59 modulo 64 and n=60 modulo 81, with least positive solution
1275. It is a counterexample to the proposed seven-step pattern,
not a new universal bank.

## Local continuation and no-refill bounds fail

Let h=6q+3, q>=0, and n=3^h. This ordinary positive source starts
with F block 2. Its first odd endpoint is y=(3n+1)/2, whose least
inverse exponent is one. The genuine branch j=1 gives

$$z=I_3(y)=4n+1.$$

Its canonical continuation has h exponents two and then one exponent
one. Indeed, during the initial run
G_2^k(z)-1=4^(k+1)3^(h-k), and therefore

$$G_2^h(z)=4^{h+1}+1,\qquad
G_1G_2^h(z)=(2\cdot4^{h+1}+1)/3.$$

The last value is divisible by 3 and exceeds z. Every vertex exceeds
n. Thus a fixed branch power and fixed local F depth allow arbitrarily
long canonical tails without descent.

For a different family, let h=16q+2 and n=(3^(h+1)+1)/4. Now
n=7 modulo 16, so its actual history starts with F block 3. With
the same first endpoint and j=1 branch,

$$z=3^{h+1}+2,\qquad v_3(z+1)=1,\quad v_3(z-1)=0,$$
$$G_1(z)=2\cdot3^h+1,\qquad v_3(G_1(z)-1)=h.$$

One step replenishes a ternary valuation to arbitrary height. The
following h exponent-two steps terminate at 2*4^h+1, a multiple
of 3 greater than z; all vertices remain above n. Hence the two
initial valuations are not a no-refill inventory.

Each example keeps its own original positive source throughout.
Varying h does not supply one positive integer realizing an infinite
F tape. These are counterexamples to the local bounds, not to a
statement assuming actual divergence and H2; global pd at the initial
positions is not asserted.

## Amortized repair and its exact remaining gap

The [[theory/g2_divergence/L4719_expanding_run_budget/_index|source-height run theorem]]
charges the whole prospective forward path from m<n. A fixed number
K of maximal exponent-one runs bounds both the length of those runs
and all intervening strings of arbitrary exponents at least two.
It yields a total inverse radius R_K(n)+1. Together with L4720 this
decides acceptance at fixed K, with every branch power included.
No global termination premise for G is needed.

The following complete queries restrict the whole inverse word to
at most one genuine branch and K=4 expanding runs. Prefix and tail
lengths are both charged to the displayed derived radius.

| n | Derived radius | Accepting m in this class |
| ---: | ---: | --- |
| 188629308582567 | 2128 | 176640523080519 |
| 753147 | 841 | none |
| 619468888059 | 1750 | none |
| 1275 | 412 | 1007 |
| 39 | 182 | none |
| 16324603 | 1033 | none |
| 5, signed map | 36 | none |

The two known two-branch witnesses are consistent with the negative
one-branch rows. General finite-radius enumeration can remove that
restriction at a greater computational cost. A negative fixed-K
result is not an unrestricted negative certificate.

**Open occurrence link.** Actual divergence and H2 at this same n
must supply an actual endpoint and a positive smaller ancestor in
some finite run class, with its ternary phase and full original
price. K and the number of genuine branches may depend on the source
and history. The finite construction does not show that any class
contains such a witness. H2 controls original pd depths, not the
competing source's expanding runs. The separate passage from general
H2 to a successful endpoint construction is also open: F is only a
test instance.

The local tail and valuation attempts fail at their explicit families.
Charging complete paths to source height repairs those finite bounds,
but an increased enumeration radius alone cannot repair the infinite
supplier. The next construction must couple the increasing run classes
to actual return phases at the retained source. The complementary
primitive-quality supplier remains open as well. None of these finite
failures proves exhaustion of the arithmetic-carry approach.
