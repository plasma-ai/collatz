---
name: research/models_computation/source_arithmetic_tools/mahler/contact_continuation
title: "Complete contact continuation and the specialized-pencil gap"
desc: "Uniform formal degree and short-pair bounds leave a precise specialization test; complete integer updates and local repairs retain their whole source prices."
tags: []
sources: []
created: 2026-10-30T11:42:00Z
updated: 2026-12-09T06:46:49Z
---

# Complete contact continuation and the specialized-pencil gap

The full triangular-exponent source has a uniform formal continuation and
two independent formal contacts of subexponential coefficient height.
These author-recorded conclusions are
[[theory/models_computation/L13127_thue_contact_continuation/_index|L13127]].
They do not yet exclude one fixed positive ordinary source: independence
can disappear at the actual parameter, and rational continuation does not
pay an integer lift.

## Whole source and two end-to-end routes

Use exactly

```text
q=2^10/3^8, c=2^11/3^7, C(l)=l(l-1)/2,
epsilon_l=popcount(l) mod2, E_l=sum_(i=0..l)epsilon_i,
M_l=(7*2^(28+5l)-51*3^(15+3l))/5,
h_l=2^(38l+E_l)M_l/3^(30l+E_l+15),
G(Q)=sum_(l>=0)h_l Q^C(l), xi=-(35+cG(q))/27 in Q_2.
```

Both deposits h_0,h_1 at exponent zero remain. For integers D,R,
P_(D,R) is the entire integral lattice of pairs (A,B), both degrees at
most D, satisfying AG-B=0 mod Q^R.

The [[research/models_computation/source_arithmetic_tools/mahler/cone_lifting|whole-cone route]]
is:

1. Retain the full lattice P_(D,R) and a strict real section with
   constant coefficient one.
2. Pay an odd constant g and integral zero-constant corrections of total
   half-norm E. If the section norms are alpha<4 and beta, the complete
   rounded contact costs less than beta(E/(4-alpha)+2g)+E.
3. At R=3D/2+O(1), bound this cost by 2^(eta D+o(D)) with
   eta<15-8log2(3). The useful cone gives a same-sign original pair,
   so one fixed hypothesis xi=N>0 contradicts its integer size and
   binary divisibility.
4. Supply each unchanged-original native encoding and all its prices.

**[GAP 1]** The joint integer lifting price and strict section are not
bounded at that rate. L13127 supplies the complete rational update
underlying a possible induction, not this estimate. **[GAP 3]** The
native encodings in step 4 remain open.

There is a second route that does not need a full basis or the cone. Fix
1/2<a<1. By L13127 there are integral contacts (A_1,B_1),(A_2,B_2),
of degree d=ceil(R/2+R^a) and common coefficient height H=exp(o(R)),
such that

```text
A_1 B_2-A_2 B_1=Q^R S(Q),
0!=S in Z[Q], deg S<=2d-R, log||S||=o(R).             (1)
```

**[GAP 2]** Obtain such a pencil cofinally with S(q)!=0. This is a
source-sensitive specialization condition, not formal independence.
One sufficient test, when S_0 is nonzero, is

```text
v2(S_0)<min_(j>=1,S_j!=0)(v2(S_j)+10j).              (2)
```

The unique least-valued term cannot cancel. An odd number of least-valued
terms is also sufficient, because every odd denominator is one modulo 2.
The proposed tool is a bounded-price choice of a two-row pencil with this
complete residual parity condition, using the actual numerator recurrence.
Its first tests below pass. Uniform selection is not proved.

Here is the whole consumer of [GAP 2]. Specialize both contacts and clear
the entire original pair by the odd integer 3^(8d+7):

```text
(a_i,b_i)=3^(8d+7)(27A_i(q),35A_i(q)+cB_i(q)).       (3)
```

These coordinates are integers, each has magnitude at most
43 H 3^(8d+7), and v2(a_i xi+b_i)>=11+10R. The height bound uses
q<1 and both coefficient norms; it discards no denominator or content.
If S(q)!=0 the two pairs in (3) are linearly independent. Under one
fixed hypothesis xi=N in Z, at least one integer a_i N+b_i is nonzero.
It must obey

```text
2^(11+10R)<=43(|N|+1)H3^(8d+7),                    (4)
```

which is impossible cofinally, because the right side has binary logarithm
4log2(3)R+o(R)<10R. A fixed rational N is treated by multiplying
its fixed denominator, adding only a constant to these prices. Thus the
pencil supplier would prove irrationality of this particular xi. It is
not yet a theorem about arbitrary orbit classes.

Dividing the entire pair by primitive content is optional in (3)--(4).
Any binary content removes the same amount from height and guaranteed
precision. The proof does not require A_i(0) odd. A zero pair or a
zero value is never called useful, and no real value of the infinite
series is identified with its binary value.

## Why the formal theorem is insufficient

The [[research/models_computation/source_arithmetic_tools/mahler/cone_lifting|exact-denominator control]]
has one unchanged positive integer N*=692223836235623, the same support,
the same v2(h_l), the same exact denominator 3^(30l+E_l+15), and
the same ternary Newton profile. Its coefficient logarithmic heights
are O(l), although its actual real decay and numerator recurrence differ.
The degree and counting proofs therefore also give short formal pencils
for this control. For all sufficiently large R, every contact in the
above subexponential height range has a_i N*+b_i=0: otherwise (4)
would be a contradiction. Hence every such control pencil has S(q)=0.
This is an exact failure of the implication from formal shortness to
specialized independence, at one fixed positive ordinary original.

There is also a direct finite obstruction to an arbitrary-pencil rule.
Multiplying both rows of any independent formal pencil by
6561Q-1024 preserves formal independence and contact order but makes
both specialized coordinates zero. The replay checks this construction
on all four retained pencils. It does not refute existential selection
of a different pencil.

For one prescribed N, cofinal cheap-contact escape from aN+b=0 is
equivalent to xi!=N after the height construction. Here are both
directions, including possible zero specialized pairs. If a short contact
has A(q)=B(q)=0, divide both polynomials by 6561Q-1024. The quotient
is integral by primitive polynomial divisibility, retains order R
because the divisor has nonzero constant, and its norm is at most
H/(6561-1024): solve its coefficients backwards from the leading term
and sum the geometric series of ratio 1024/6561. Repetition gives a
nonzero specialized pair without increasing degree or height.

If xi=N, (4) forces every sufficiently cheap pair to vanish at N.
Conversely, if xi!=N and aN+b=0 for such a nonzero pair, then a!=0 and
v2(a(xi-N))>=11+10R. But v2(a)<=log2|a|<=4log2(3)R+o(R), whereas
v2(xi-N) is fixed, a contradiction for large R. Thus the escape
formulation alone is not a weaker theorem. There is no independently confirmed
strict weakening of the program target here. Specialized pencil
independence is a concrete sufficient tool with no proved converse.
The actual recurrence and real decay, which the fixed-positive control
does not preserve jointly, are available for proving its residual parity
or another escape condition.

## Complete three-row updates

The six-index Newton bound gives reduced contact-generator degrees
R/2+O(sqrt(R)). When the larger degree is at most D, the three shifts
1,Q,Q^2 of P_(D,R) span the entire enlarged rational space. Their
integer span W must still be saturated. The exact update is

```text
Sat(W)=P_(D+2,R),
ker(coefficients R,R+1,R+2 on Sat(W))=P_(D+2,R+3).
```

All earlier equations, both polynomial coordinates and the entire
integer lattice are retained. Three finite certificates reconstruct
the old, saturated and continued lattices by full contact equations,
rational dimension and ambient Smith invariants equal to one. They
also retain the coordinate kernel of the border and the whole odd
rounding decomposition.

| Old (D,R) | New (D,R) | [Sat(W):W] | Saturated-basis bits | Border-kernel coordinate bits | Rounding-bound bits | Guaranteed K | Primitive pair bits |
| --- | --- | --- | --- | --- | --- | --- | --- |
| (16,24) | (18,27) | 2^39 3^18 | 231 | 55 | 292 | 281 | 533 |
| (18,27) | (20,30) | 2^3 3^18 | 247 | 56 | 313 | 311 | 579 |
| (20,30) | (22,33) | 2^75 | 262 | 58 | 327 | 341 | 619 |

The exact valuations of the three primitive original forms are
515,580,610. Their guaranteed margins are -252,-268,-278.
The small coordinate kernel is not the cost of its lifted vector;
the displayed rounding payer includes the whole enlarged basis.
No binary part of a shift index is treated as free conductor credit.
Each test begins with the entire old lattice, not a selected earlier
useful row. These are complete updates, not a cofinal rate estimate.

## Exact numerator repair and its global failure

The actual numerator identities are

```text
M_(l+1)-32M_l=17*3^(16+3l),
M_(l+2)=59M_(l+1)-864M_l, gcd(M_l,M_(l+1))=1.
```

The gcd follows because M_l is prime to 3 and 17. If
c_l is its inverse modulo 17 and t_l=(1-c_l M_l)/17, then

```text
(c_l-32t_l/3^(16+3l))M_l+(t_l/3^(16+3l))M_(l+1)=1.  (5)
```

This explicitly localized Bezout repair removes adjacent numerator
factors. It does not make crossed minors powers of 2 and 3. The actual
rows 33,42 and columns 27,32 at (D,R)=(32,48) have determinant

```text
h_4 h_5-h_2 h_6=-2^309 T/3^306,
T=3^31 M_2 M_6-2^39 M_4 M_5
 =57754718299502404738797676463741520461316707.
```

This T is coprime to 2*3*17*product_(l=0..16)M_l. The statement is
about precisely that finite numerator bank, not every later numerator.
Adding column 30 gives the projected matrix

```text
[[h_4,h_3,h_2],[h_6,0,h_5]].
```

After full clearing by 3^198 its Smith invariants are
2^78 and 2^231 3^90, so the prime-to-six local obstruction disappears.
But its retained primitive null head has nonzero residuals in exactly
the global high rows 35,36,37,38,40,45,47. Thus this local repair
cannot substitute for a whole contact. The complete three-row update
is a tested repair of that failure; its cost, rather than its rank,
is still [GAP 1].

## Selected whole prices and pencil tests

Two complete rational elimination orders, with the constant variable
last, give these integral useful rows. Both entire polynomial coordinates
are cleared together and checked against all contact equations.

| (D,R) | Coefficient bits, forward/reverse | Primitive pair bits, forward/reverse | Guaranteed K |
| --- | --- | --- | --- |
| (8,12) | 271 / 266 | 371 / 381 | 131 |
| (16,24) | 378 / 471 | 594 / 687 | 251 |
| (32,48) | 1164 / 1449 | 1583 / 1867 | 491 |
| (48,72) | 2072 / 2302 | 2693 / 2920 | 731 |
| (64,96) | 3314 / 3320 | 4134 / 4144 | 971 |

Every full original pair in this table has primitive content one after
minimal denominator clearing. All have odd constants and the useful
coefficient cone. Their failing guaranteed margins describe these
particular constructions; they are not lower bounds for the lattice.

The four retained short formal pencils have the following complete
residuals S after removing Q^R. Every one passes (2), with the unique
least term at j=0.

| (D,R) | Largest row coefficient bits | deg S | v2(S(q)) | Primitive pair bits for the two rows | Guaranteed K after content |
| --- | --- | --- | --- | --- | --- |
| (16,24) | 271 | 8 | 232 | 479,477 | 250,249 |
| (32,48) | 375 | 16 | 310 | 786,789 | 490,491 |
| (48,72) | 451 | 24 | 385 | 1070,1072 | 731,731 |
| (64,96) | 514 | 32 | 464 | 1337,1335 | 971,970 |

These tests provide actual-source specialized independence at four
cuts and a concrete parity condition to attack. They do not supply a
cofinal height rate for a selected family. In particular their guaranteed
K is smaller than every displayed primitive height; larger measured
valuations do not replace the promised uniform native conductor.
The contents of the two raw pairs are respectively (2,4), (2,1),
(1,1), (1,2); their binary valuations are subtracted in the last column.

## Controls, remaining interfaces and reproducibility

The fixed-positive controls distinguish the source-price problem from
formal normality, a q-adic survivor set or a moving family of integer
lifts. The whole lattice certificates keep every prefix equation at
the same G and every original coordinate at the same xi. No density
or mixed-source stabilization is used.

The native cycle controls remain the exact 3x-1 cycles through 5 and
17 and the 5x+1 cycles through 13 and 17. No encoding from those
native systems into this particular G, nor a useful paid escaping
pencil for them, is asserted. Their zero original defects would fail
the nonvanishing step of (4). The coefficient ratio, sign and native
guard assumptions therefore cannot be suppressed to infer their
termination. The existing fixtures also retain all three positive
zero evaluations, the full growing-term reset endpoint and all 8190
GE words; the present formal theorem supplies no missing native guard.

The open consumers remain: the GE_bin R_* rate; the three-ratio
languages including (9,8) and (2187,2048); mixed-block phase;
the full Thue reset with growing sum and nonunit endpoint; fixed-u0
residue stabilization; native re-entry; and common-endpoint tails.
Arbitrary H1 tapes, cofinal selection, same-source stabilization and
universal occurrence of primitive an+b at an unchanged positive n
are still required. None is supplied by the finite tables or L13127.

| Native interface | Exact remaining transfer from this formal tool |
| --- | --- |
| GE_bin R_* | An arbitrary actual inverse history has no supplied representation by this Thue series; root credit, switches and both native endpoints remain unpaid. |
| Three ratios | The ratios (9,8), (243,128), (2187,2048) retain different kernels and original charts. A nonzero formal residual at this q is not their source nonresonance. |
| Mixed-block phase | Scalar polynomial contact does not represent the full cumulative graph integral, intervening shallow blocks or phase-retuning price. |
| Thue reset | Both components of the quadratic calibration are retained, but its useful specialized selection is open; the full growing reset sum, nonunit endpoint and arbitrary H1 consumers remain separate obligations. |
| Fixed-u0 residues | No actual binary-phase stabilization or ordinary-integral thin-spike exclusion follows from formal contact rank. |
| Native re-entry | No representation or originally affordable post-departure source/donor merger is supplied; all native guards and donor endpoints remain. |
| Common-endpoint tail | The result does not supply a time-, switch- and term-uniform estimate for two original endpoints or universal occurrence of its selected contact. |

Run the command on the
[[theory/models_computation/L13127_thue_contact_continuation/_index|claim card]]
for the complete finite replay. Its retained inputs are
`evidence/assets/contact_continuation/`. The three bordered files hold
all bases, integer coordinate kernels, real sections and rounded rows;
`elimination.json` holds ten complete selected rows; `pencils.json`
holds both rows of each pencil; `local_exchange.json` holds the complete
failed local head and residuals. Exact integer, rational, rank and
Smith checks remain active under optimized Python. The universal
edge, degree and counting arguments are proved separately in L13127.
