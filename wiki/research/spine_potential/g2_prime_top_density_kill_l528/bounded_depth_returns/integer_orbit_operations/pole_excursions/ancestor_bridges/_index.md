---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/ancestor_bridges
title: "Ordinary ancestors and negative-cycle bridges"
desc: "Paid no-exit returns, complete original inverse costs, and a finite conditional source-contraction mechanism."
tags: []
sources: []
created: 2026-10-27T21:49:07Z
updated: 2026-12-09T06:46:49Z
---

# Ordinary ancestors and negative-cycle bridges

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/ancestor_bridges/evidence/_index|evidence/]]: Exact finite witnesses and a replay of all retained arithmetic obligations.

***

The target remains L528: no divergent positive shortcut orbit has a
bounded-depth pd subsequence. The negative-cycle endpoint implication is conditional:
such a word would produce a strictly smaller original integer with its whole
prefix paid. [[theory/g2_divergence/pole_excursions/L8395_known_cycle_bridge_exclusion/_index|The exact endpoint hypothesis is false]]. The finite ordinary counterexamples delimit local charge methods;
they neither prove nor refute the target.

## Conventions and exact retained words

T(x)=x/2 for even x and (3x+1)/2 for odd x. Write
P_n(t)=3^{O_n(t)}/2^t, K_n(t)=(T^t(n)+1)/P_n(t), d(x)=v2(x+1),
and D_n(t)=max_{v>=0}(3d(T^{t+v}n)-2v). H2 means finite liminf D.
The paired clocks are t=s+36 and

    y_s+1=(3^J/206)(x_t-c), J=25+O_m(s)-O_n(t),
    n=6 mod103, m=-17+9(T^36(n)+17)/206,
    gamma=3^25/(206*2^36).

All symbols B0,U,EI,EO,I,ZI,W19,Z19,Wz below are the exact strings
in `../complete_excursions/evidence/assets/words.json`; B0 is that
asset's key B. Let R be its link with c0=-200, and let R_i be
R.input followed by R.close, R_o be R.output followed by
len(R.close) zeros. Define whole(p) by

    input = B0 U^(65+p) EI U^12 I W19 Wz R_i,
    output = U^(65+p) EO U^12 ZI Z19 0^47 R_o.

It ends at J=0,c=-208. For deterministic burst E(c,h), start with
J=0 and residual C=-c-207. For each output bit f, its input bit e
and new residual are

    e=1-(C mod2), J'=J+f-e,
    C'=(3^f C+206f-(1-e)3^(J+f))/2.

Emit h ones then zeros until J=0, ending at c'=-C-207. All divisions,
parity words and positive realizations used below are checked literally.
The asset `evidence/assets/cycles.json` gives the three finite recipes
A,B,C; the macro B is distinct from the original B0.

## Nonmerging companion sketch and live gaps

This branch uses nonmerging companions. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/_index|The merging branch needs only one profitable ordinary ancestor and transfers its entire future automatically]].

1. Assume a divergent H2 source and choose one of minimum positive
   completion kappa. [[theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors/_index|L8390 proves its necessary floors against every ordinary merging ancestor]].
2. [GAP] Acquire ordinary positive original companions on that actual
   source, at cofinal entrance clocks, under a common strict completion
   cap theta*kappa(n), theta<1. Binary and prime guards, positivity and
   the full original price must all occur on the fixed source.
3. Use exact finite paired transitions with the unchanged companion.
   [[theory/g2_divergence/pole_excursions/L4644_normalized_root_ledger/_index|L4644 gives the normalized completion ledger]]. Cofinal bounded J=0
   poles imply completion matching, but matching gives only a normalized
   o(P_n) statement, not bounded poles or a finite token language.
4. [GAP] Supply cofinal useful cuts and later uniformly bounded full-D_m
   exits. Bounded input depth on a subsequence does not give all-time
   shallow input, bounded J, or those exits. Local endpoint charges fail
   even on the ancestor-tested ordinary witness of
   [[theory/g2_divergence/pole_excursions/L8391_ancestor_paid_closed_return/_index|L8391]].
5. Conditional on 2 and 4, the strict entrance cap leaves finitely many m.
   One repeats at cofinal companion clocks with bounded monotone K_m.
   A nondivergent positive orbit is eventually periodic; its positive
   affine cycle carry forces multiplier below one and hence unbounded K.
   Thus the repeated m diverges. Later full-depth exits give H2 and
   kappa(m)<kappa(n), contradicting minimum completion. There is no
   additional bounded-delay or new exit-price obligation.

This unrestricted supplier is equivalent to L528 via the conditional
consumer and vacuity. It is not an independently confirmed smaller keystone.

## Results that change the next attempt

[[theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors/_index|Inherited shortening and the complete two-even inverse family]] make
the minimum-source condition stronger than the forward P>=1 floor.
[[theory/g2_divergence/pole_excursions/L8391_ancestor_paid_closed_return/_index|The paid closed-return witness]] survives these stronger finite tests,
so endpoint monotonicity is still unavailable at that scope.
[[theory/g2_divergence/pole_excursions/L8394_changing_word_core_payment/_index|The switching calculation]] shows that old binary core budgets do not bound recharge,
and that local primitive-center discounts cannot simply be added.
[[theory/g2_divergence/pole_excursions/L8393_positive_bank_source_plateau/_index|The positive-bank plateau]] identifies the precise limit of unconstrained saturation.

[[theory/g2_divergence/pole_excursions/L8392_conditional_negative_cycle_bridge/_index|The conditional negative-cycle bridge]] explains the full original payment
that an endpoint solution would provide. [[theory/g2_divergence/pole_excursions/L8395_known_cycle_bridge_exclusion/_index|All fifteen known cycle phases fail the exact endpoint equation at every length]].
[[theory/g2_divergence/pole_excursions/L8396_paid_original_carry_refill/_index|The actual original carry supplies a different paid refill beyond integer contact]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/_index|Source-conditioned finite inverses retain the live occurrence question]], with an explicit ordinary finite-quota barrier and a paid short escape.

## Cumulative charge that remains conditional

Set R_s=D_m(s)+2-D_m(s+1). Always 0<=R_s<=5. On D_m>=2,
positive R_s requires an odd output step. Without that restriction it
is false: at 16 followed by 8 both full depths are zero and R=2.
For Phi_alpha=log2 P_n-alpha D_m,

    Delta Phi_alpha=sum(e log2(3)-1-2alpha+alpha R_s).

For a J0-to-J0 block with output 1^h 0^N and alpha>=0,

    Delta Phi_alpha<=(log2(3)-1+3alpha)h-(1+2alpha)N.

On a no-exit interval D_m>=W, a step in an odd run shorter than W/3
has R_s=0; even steps also have R_s=0. A sufficient conditional
contradiction uses 0<=alpha<1/3, cofinal J0 cuts with bounded K_m,
shallow blocks of raw gain at most 2alpha times their length, and
eventually N/h>=(log2(3)-1+3alpha)/(1+2alpha) on all remaining
burst blocks, with finitely many exceptions. Then Phi_alpha is bounded
above at the cuts. The elementary bound D_m<=3log2(y+1), and at
J0 the identity y+1=P_n K_m/(206gamma), force P_n bounded, contrary
to divergence. These decomposition and clearing hypotheses are open;
the inherited poles in L8390 violate any uniform clearing ratio on
the unrestricted grammar.

The bounded 589-run reentry has expansion only for q>=157 and no-exit
at level60 only for q<=37. Its least covering next -208 burst is
h*(q)=ceil((934+22q)/3), giving h=1250 at q=128. These remain
restricted overlap identities of L4647. The ordinary replenishment
interval ending at output 23756 has full D_m=0 and is not a no-exit
counterexample. Three checked closed macros do not establish an
arbitrary-height or infinite ordinary construction.

## Verification and exact scope

All new results are author-recorded tier 0. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/ancestor_bridges/evidence/_index|The evidence contract]] retains seven ordinary pairs and reconstructs their
guards, full-depth certificates, ancestor tests, center costs, and the
exact bridge target. It imports no paper premise and no private artifact.
The signed and quinary controls are on the individual contraction
identities; transport, core arithmetic and lattice algebra have cousins.
No finite fixture is declared divergent or minimum-completion.
