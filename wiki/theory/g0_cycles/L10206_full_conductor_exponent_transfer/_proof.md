---
name: theory/g0_cycles/L10206_full_conductor_exponent_transfer/_proof
desc: "Argument, exact inputs and scope for L10206."
tags: []
sources: []
created: 2026-10-28T05:30:00Z
updated: 2026-10-28T05:30:00Z
---

# theory/g0_cycles/L10206_full_conductor_exponent_transfer/_proof

***

## Two-position exponent transfer

Keep the notation and full ordinary source of L10205. Define
$q_D(f)=D/\gcd(D,fC)$, and use its complete $q_M(f)$.
For $i<j$ put

$$U_{ij}=\sum_{i<r\le j}w_r,\qquad
T_{ij}=\sum_{i<r\le j}\tau_rw_r.$$

For an integer $h\ge1$ transfer $h$ units from letter $j$ to letter
$i$, keeping all letters positive. Every affected prefix weight is
multiplied by $2^h$, so, if flags are retained,

$$R'=R+(2^h-1)U_{ij},\qquad K'=K+(2^h-1)T_{ij}.$$

For the opposite transfer the increments are
$-(1-2^{-h})U_{ij}$ and $-(1-2^{-h})T_{ij}$. These are integers:
the first affected prefix contains the full donor letter, which is
greater than $h$. Because both moduli are odd, and the original source
is admitted, the exact new conditions are

$$
\frac{q_D(f)}{\gcd(q_D(f),2^h-1)}\mid U_{ij},\qquad
\frac{q_M(f)}{\gcd(q_M(f),2^h-1)}\mid T_{ij}.
$$

These are sufficient and necessary with the retained flags, provided
every flagged letter still exceeds $H$. If flags change, the new signed
numerator must be tested; no flag choice can repair the unsigned test.

For the three exact complete words in L10205, every positive directed
two-position transfer fails that unsigned condition. Their full domains
are finite without an additional cutoff: a donor at position $i$ has
$\alpha_i-1$ positive amplitudes and $t-1$ possible receivers. The
number is $(t-1)(a-t)$.

| Complete word | Transfers | $q_D(f)$ bits | Unsigned passes |
| --- | ---: | ---: | ---: |
| L2373 source word | 248682 | 521 | 0 |
| L2379 mask183 word | 248682 | 521 | 0 |
| H8 repeated word | 2478 | 71 | 0 |

The evidence compares exact prefix residues at the original forcing;
these are not tests modulo the physical sum denominators 17,17,1.
This rules out the stated neighborhood even with arbitrary new flags.
It excludes no operation involving more positions.

## Repeated-block repair

For $\alpha=\gamma^2$, put $x=2^{\sum\gamma}$ and
$y=3^{|\gamma|}$. Change BOTH copies to a positive word $\gamma'$
with the same length and total. Affine composition gives

$$R_{\gamma'^2}=(x+y)R_{\gamma'}.$$

Thus its exact residual sum condition is

$$
q_{D,\mathrm{eff}}\mid R_{\gamma'},\qquad
q_{D,\mathrm{eff}}=\frac{q_D(f)}{\gcd(q_D(f),x+y)}
=\frac{x-y}{\gcd(x-y,fC)}.
$$

The last equality follows by comparing prime valuations in
$D=(x-y)(x+y)$. The complete signed modulus stays

$$q_M(f)=\frac{x^2+y^2}{\gcd(x^2+y^2,fc)}.$$

It applies to the new FULL flagged word. The old actual difference
denominator supplies no shortcut for a new pair or flag pattern.

For the H8 control, $x=2^{70}$, $y=3^{11}$ and
$q_D(f)=x+y$, so $q_{D,\mathrm{eff}}=1$ at its original forcing.
Also $q_M(f)=1$. All 590 positive two-position transfers within its
11-letter block pass the unsigned equation when applied in both copies.
Every allowed one-flag completion gives 3502 ordinary candidates in
total, of which 692 strictly lower the original rank from the fixed-word
minimum of L10205. These are counts of directed-transfer completions,
not an asserted census of distinct cycles up to rotation.

The best tested construction moves two units from block position 3 to
position 5, zero-based, in both halves:

    gamma'=(6,6,11,4,4,4,7,9,3,5,11),
    alpha'=gamma'^2, flags={2}, H=8.

The forcing is unchanged. Its literal primitive period remains 44.
Its maximum is approximately $0.13113448748276857f$, strictly less
than the old $0.29907564521683344f$. The comparison is made with exact
integers; the displayed decimals are summaries only. All inverse phases
and literal transitions are checked. Computing its own denominators
gives $(\delta,d,\Delta)=(1,5,5)$, rather than assuming they persist.

## Exact remaining gap

At forcing one the effective unsigned residue is
$(x-y)/\gcd(x-y,B+1)$, and the complete signed residue is still
$(x^2+y^2)/\gcd(x^2+y^2,B-1)$. Neither may be replaced by 1.
A new block and flags clearing both, with smaller original primitive
rank, have not been selected for every actual source. For primitive
normalized alpha the repeated-block factor is unavailable and its
simultaneous cancellation obligation remains separate.

These constructions are exact changed-forcing operation controls.
The transfer identities hold with 3 replaced by an odd multiplier $p$;
their existence and rank checks must be redone in that setting.
Negative forcing changes positivity. No control cycle or E_min source
is claimed excluded, and the failures of two-position transfers do not
constitute a barrier to all complete word changes.
