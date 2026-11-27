---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/equal_price
title: Equal-price descent and ordinary source selection
desc: A lexicographic potential minimum admits a smaller equal-price merger as an additional contradiction; literal word families exist, while their occurrence at an unchanged minimum remains open.
tags: []
sources: []
created: 2026-10-29T03:15:00Z
updated: 2026-10-29T03:16:31Z
---

# Equal-price descent and ordinary source selection

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/equal_price/evidence/_index|evidence/]]: One deterministic entry point reconstructs literal word families, finite GE-compatible histories, complete original prices, critical-cylinder guards and the declared residue-model and digit tests.

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/equal_price/supplier_models|supplier_models]]: The formal inverse-word average has an exact tail exponent, but neither that average nor finite digit and carry tests supplies the conditional ordinary source needed at a potential minimum.

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/equal_price/templates|templates]]: Finite binary cylinders exclude three fixed translations of the critical word at every length; complete original histories delimit finite tie and translation tests.

***

Let C be the class of positive ordinary sources whose shortcut orbit
eventually follows the two blocks {1110110,1101110}. Each block has
price 243/128. A source in C diverges and satisfies the required H2
tail condition. The target GE_bin is C empty. All arguments here are
author-recorded; ordinary-source coverage and the separate extension
to arbitrary H2 remain open.

## Complete sketch

The [[theory/g2_divergence/L4706_drop_charged_occupancy/_index|distinct-integer occupancy result]]
gives finite positive Lambda(n)>=n on a divergent positive orbit.
The [[theory/g2_divergence/L4721_positive_potential_minimum/_index|potential minimum result]]
therefore attains a minimum in nonempty C. Choose the least integer n
among the minimizers. Common tails preserve C, and an ordinary source
m reaching x_t=T^t(n) with full gain Q has

    Lambda(m)=P_t Lambda(n)/Q.

There are two sufficient contradictions:

- Strict payment Q>P_t, regardless of the integer order of the sources.
- Equal payment Q=P_t and m<n, contradicting the choice within the tie.

Both are within one class of sources whose tails meet. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/source_supply|ordinary-source sketch]]
keeps the full original price in either case. Minimizing inside one
component is valid normalization; it does not prohibit a contradiction
using the arithmetic of that component.

| Link | Standing |
| --- | --- |
| Finite positive potential and attained minimum | Held at author scope by L4706 and L4721. |
| Full-price first-meeting certificate | Held by L4735; a different odd predecessor 4^r*x_j+(4^r-1)/3 requires earlier gain G>4^r*P_j. |
| Equal-price source restriction | L4738 requires at least 21 pre-entry odd steps under positive prefix prices. |
| Literal smaller equal-price sources exist | L4737 supplies the words W_r,V_r with source difference four. Its n=0 modulo 3 subclass has a strict full gain 3/2. |
| [GAP 1] Source selection at the actual minimum | Open. No theorem forces that original into these word cylinders or supplies an alternative early competitor. |
| Contradiction once an ordinary source is supplied | Held by the potential identity and common future. |
| [GAP 2] Whole L528 | Open. One may target all H2 minima directly, but that still needs an ordinary-source theorem. No acquisition of GE, E1 or E2 is proved. |

The [[theory/g2_divergence/L4737_positive_prefix_tie_family/_index|literal tie family]]
changes the feasibility question: positive prefix prices do not prohibit
equal-price mergers. It does not replace GAP 1 by a density claim.
The [[theory/g2_divergence/L4738_equal_price_entry_bound/_index|pre-entry lower bound]]
also shows why same-price words cannot repair all short entries.
Strictly paid competitors may have unrestricted odd-count mismatch.

## Constructing paired words

For the shortcut map of odd multiplier A and sign c, put

    h=odd_count(x)-odd_count(y),
    u=max(-h,0), v=max(h,0), A^u x-A^v y=D.

For next parity bits p,q and g=min(u+q,v+p), direct substitution gives

    h'=h+p-q,
    D'=[A^(p+q)D+c(A^(u+q)p-A^(v+p)q)]/(2A^g).

The parity relation is p-q=D modulo 2. Starting at (h,D)=(0,4),
free finite paths construct simultaneous source cylinders for n,n-4.
Once n is fixed its actual input bit p fixes q, so the freedom of a
word-construction search is no longer available. The claim's proof
uses literal fixed strings and algebra, not an unbounded search premise.

The repeated blocks in L4737 preserve X+7=27(Y+5). They raise both
prices by 9/8, but their exit guard fixes
v_2(59049n+69545)=16+3r. Thus a fixed n admits at most one r.
The smaller source has an initial odd run of two, and the strictly
paid predecessor has an initial run of three; the original word needs
eight. Immediate repetition of this family fails.

## GE compatibility retains the source distinction

For r fixed, let E be the common endpoint and k=21+2r. It is 2 modulo
3, and its class modulo 3^k is fixed by the word. Choose

    E=48v+41, H=(3E+1)/4=36v+31.

This fixes one v class modulo 3^(k-1). Any finite GE tape of length
K fixes v modulo 128^K. The two moduli are coprime, so positive
ordinary solutions exist, and one may also choose the source's class
modulo three. The exact entry price is (3/4)Q_r>1.

The evidence constructs six complete histories, using alternating
GE digits at (r,K)=(1,12),(2,24),(3,36), with source classes zero
and one modulo three. Their first visits to 1 occur respectively
at times (939,843), (1300,1387), (1951,2119). Each pair has its
literal equal-price merger before entry; the zero classes also have
strict gain 3/2 from the extra predecessor. These are changing finite
representatives. They are not the original hypothetical source and
are not an ordinary infinite survivor obtained by taking a limit.

No pure GE tail contains eight consecutive odd steps. The known head
predecessor 32v+27 starts with 110, so the new packet cannot simply
be placed before its 9/8 gain. If a packet applies at a later original
state of full price P_t, the local tie has full relative gain 1/P_t;
its extra predecessor has gain 3/(2P_t). More common blocks multiply
both sides equally. Copying the unchanged preceding word through a
drop of four requires 3^k to divide four when it has k odd steps,
as in [[theory/g2_divergence/L4735_full_price_first_meetings/_index|the exact prefix-copy guard]].

The [template and fixed-source tests](templates.md) preserve the finite
failures. The [supplier models](supplier_models.md) distinguish exact
averaged residue identities from the missing conditioning at a minimum.
The [evidence index](evidence/_index.md) gives one deterministic replay.

The next meaningful link is a rule that selects an ordinary competitor
from the actual early input bits, possibly with source-dependent odd
excess and unrestricted earlier words. A free-word construction, a
larger CRT representative, or another fixed inverse box supplies no
such rule by itself. The first fixed-input tests are recorded; no
general impossibility theorem for that selection is established.
