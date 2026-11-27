---
name: theory/g0_cycles/nonlinear_supported_generation/L9121_guarded_binary_packet_descent/_proof
desc: "Three explicit binary source packets generate closed integral targets with strictly smaller complete maxima."
tags: []
sources: []
created: 2026-10-29T00:19:34Z
updated: 2026-10-29T00:19:34Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9121_guarded_binary_packet_descent/_proof

***

For a word $u$, use $T_u(x)=(3^{|u|}x+C_u)/2^{A_u}$ and
$D_u=2^{A_u}-3^{|u|}$. The exact local data are:

| Source | Target | Length | Sum | $D_u$ | $C_u$ | $C_v$ |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1222 | 2131 | 4 | 7 | 47 | 101 | 151 |
| 12211121122 | 11211321211 | 11 | 16 | -111611 | 394135 | 414083 |
| 1222122 | 2131131 | 7 | 12 | 1909 | 5671 | 8045 |

Each row obeys $32C_v=39C_u+19D_u$, hence
$$
T_vH=HT_u,\qquad H(x)=\frac{39x+19}{32}.
$$
The negative local $D_E$ denotes an expanding packet, not a positive
cycle by itself. The complete source has positive conductor.

Every source tile starts with 12. At its input,
$$
H(x)=\tfrac14x_1+\tfrac34x_2,\qquad
x_1=(3x+1)/2,\quad x_2=(9x+5)/8.
$$
This is a positive mixture of actual source phases. At the endpoint the
next source tile starts with 12 again, giving the identical representation.
For the common-length donor blocks beginning at phases 1 and 2 in $u12$,
both exponent sums equal $A_u$, and their carries satisfy
$C_{u_1}+3C_{u_2}=4C_v$. These finite identities, checked directly
from the displayed words, give both the literal packet moment and carry
conditions. The weights return as $1/4,3/4$. Thus occupation, literal
decoding, and boundary matching are all supplied by these actual packets.

Here are complete peak certificates, valid for every input $x\ge17$.
Phases are numbered starting at zero, and include both packet endpoints.

| Tile | Source peak | Target peak after $H$ | Source minus target |
| --- | --- | --- | --- |
| F or S | phase 1: $(3x+1)/2$ | phase 2: $(351x+395)/256$ | $(33x-267)/256$ |
| E | phase 9: $(19683x+40607)/4096$ | phase 5: $(9477x+12649)/2048$ | $(729x+15309)/4096$ |

To verify completeness, form every prefix affine map by
$(a,b)\mapsto(3a/2^e,(3b+1)/2^e)$, starting with $(1,0)$
for the source and $(39/32,19/32)$ for the target. Subtract each prefix
from the stated peak. Every difference has nonnegative slope and
nonnegative value at 17. The two final source-minus-target differences
have positive slope and positive value at 17. The evidence reconstructs
this finite rational certificate, rather than sampling large inputs.

Replace the tiles in an actual cyclic tiling. The functional identities
give exact scalar joins and closure. Total source and target clocks agree.
The initial boundary is dyadic in ordinary source states, so
[[theory/g0_cycles/nonlinear_supported_generation/L9120_single_anchor_packet_integrality/_index|L9120's single-anchor integrality]]
applies. It makes every target phase an odd integer with its exact
valuation. Boundaries are positive source means and at least 17; positive
branches keep all interiors positive. The table bounds every interior
and boundary strictly below some source state and hence below the source
maximum. Primitive reduction preserves the strict bound and nontriviality.
This contradicts least maximum when that additional hypothesis holds.

The guard on $S=F122$ matters. The bare substitution $122\mapsto131$
has the same $H$ identity, but its target phase 1 is
$(117x+89)/64$, larger than the source block maximum for $x\ge1$.
Three preceding exponent-2 contractions give an earlier source state
$(64x-37)/27$; its excess over that target peak is
$(937x-4771)/1728>0$ for $x\ge17$. The suffix 222 of F provides this
guard. At offset 5, unguarded source $23,37,29$ instead maps to
$31,49,19$, increasing the maximum from 37 to 49.

The theorem covers an infinite specified language, not every possible
binary word. Its target may leave that language, so it excludes it from
a least-maximum countercycle rather than proving an unconditional
nonexistence theorem for all cycles of those words. Frozen support remains
a separate obligation.
