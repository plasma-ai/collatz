---
name: theory/wall/wallb/d4_d5/L302_tao_mechanism/_proof
title: L302 -- proof
desc: |
  Proof of L302: the one-odd-class identity behind the exact
  geometric nu2 law and its (q, c)-free census counts, the E[a] = 2
  partial-sum identity giving the mean L_q - 2 of the
  multiplier-and-valuation part, the conjugation identity, the
  black-box reading of the propagation core, and the two-leg
  classification -- fuel inversion at q = 5 on the family leg,
  twin-identical declared inputs on the sigma leg, with
  sigma-blindness not proved.
tags: []
sources: []
created: 2026-07-24T03:21:11Z
updated: 2026-10-07T21:52:08Z
---

# L302 -- proof

***

The claim has two layers: the exact facts of the reconstruction
M1-M5 (proved below), and the classification verdict assembled from
them (the two-leg argument at the end). Throughout, q is odd,
c = +-1, and on odd n the Syracuse step is
Syr_{q,c}(n) = (q n + c)/2^a(n) with a(n) = v_2(q n + c).

## M2: the exact geometric nu2 law

**One-odd-class identity.** Fix i >= 1. For odd n,

a(n) = i iff q n + c == 2^i (mod 2^(i+1)).

Since q is odd, n -> q n + c is a bijection on residues mod 2^(i+1),
so the condition picks out exactly one residue class
n == q^(-1)(2^i - c) (mod 2^(i+1)); that class is odd because with
i >= 1 the value q n + c is even, and q, c odd then force n odd.

**Census counts.** Over the 2^(A+1) odd residues mod 2^(A+2), one
class mod 2^(i+1) contains exactly 2^(A+2)/2^(i+1) = 2^(A+1-i)
elements, for each i = 1..A. Hence the count of odd
n in (0, 2^(A+2)) with a(n) = i is EXACTLY 2^(A+1-i): the geometric
law is an exact census fact at every finite level, with 2 residual
classes (the bucket a(n) > A) as the only boundary. The class
depends on (q, c), but the COUNT does not -- so the six census
tables at (q, c) in {3, 5, 9} x {+-1} are identical. That equality
is the sigma leg's distributional input: the twin's nu2 statistics
are not merely similar, they are the same finite tables.

## M3: drift

Under the geometric law, sum_{i=1}^{K} i 2^-i = 2 - (K + 2) 2^-K
(exact Fraction identity; induction on K, or telescoping the sum of
tails), so E[a] = 2 in the limit and the multiplier-and-valuation
part log2 q - a(n) of log2(Syr(n)/n) has mean

E[log2 q - a(n)] = log2 q - E[a] = L_q - 2.

The step identity's remaining term log2(1 + c/(q n)) is not dropped
exactly, and no limiting drift equality is claimed (adjudication note
below).

The sign of the drift is decided by a pure integer comparison:
L_q - 2 > 0 iff q > 2^2. Hence sign(L_q - 2) = sign(q - 4):
negative at q = 3 (the mechanism's fuel), positive at q = 5 and
q = 9. The discriminator reads the MULTIPLIER q only -- c does not
appear.

(Adjudication note: the exact step identity is log2(Syr(n)/n) =
log2 q - a(n) + log2(1 + c/(q n)); the geometric law fixes the
distribution of a(n) only, and the omitted last term's census product
is strictly greater than 1 at c = +1 and strictly inside (0, 1) at
c = -1, so the displayed drift is not an exact equality of the actual
logarithmic ratio without a limiting formulation, which this row
neither states nor proves -- the card's verification record. The
partial-sum identity and the sign discriminator above survive
unconditionally.)

## M5: the conjugation identity

As integers, q(-n) + 1 = -(q n - 1). Since v_2(-y) = v_2(y),

v_2(q n - 1) = v_2(q(-n) + 1) for every odd n.

So the 3x-1 map's nu2 datum at n equals the 3x+1 map's at -n: the
twin's entire nu2 profile is the original's under the relabeling
x -> -x.

## M4 as a black box

The propagation core (offset equidistribution mod 3^k feeding a
first-passage argument below a slowly-shrinking barrier) is consumed
as a black box. What the classification uses is only its interface:
the declared inputs are (i) nu2 statistics, (ii) value magnitudes,
(iii) 3-adic offsets. This is the honest reading of the mechanism --
the classification never opens the box, and the verdict below quantifies
over the interface, not the interior.

## The classification (two-leg verdict)

**Family leg (q in {5, 9}) -- PASSES.** By M3's sign fact the drift
fuel inverts at q = 5 (integer witness 5 > 2^2): the first-passage
argument runs toward decrease only because L_3 - 2 < 0, and with
L_5 - 2 > 0 its direction reverses. The mechanism therefore does not
transport to the 5x+1 family. This is fuel inversion at mechanism
level and nothing more: the 5x+1 analog STATEMENT (almost-sure
attainment of almost bounded values) is expected-false but is NOT
disproven here -- no theorem about that statement is claimed.

**Sigma leg (twin 3x-1) -- declared inputs twin-identical;
sigma-blindness NOT proved.** Each ingredient is twin-identical as a
marginal:

- M2: the six census tables are equal as finite tables (exact
  counts; machine-checked at level 18), so the nu2 statistics the
  mechanism reads are (q, c)-free.
- M3: the drift reads L_q - 2, multiplier only.
- M5: the conjugation identity makes the twin's nu2 data pointwise
  equal to the original's under x -> -x.
- M4's interface: nu2 statistics (twin-identical by M2/M5), value
  magnitudes (|x| is negation-blind), and 3-adic offsets -- under
  the twin conjugation every window constant negates (C_k -> -C_k,
  linear in c: the finite-depth affine collapse, L571 (i)), and
  equidistribution targets
  among units are negation-symmetric, so the offset statistics the
  box declares are twin-identical as well.

With M4 black-boxed, what this proves is that each declared input
is twin-identical as a marginal. Sigma-blindness at mechanism level
needs more: a joint-invariance bridge, showing that every joint
reader of the declared data commutes with negation, which neither
this proof nor L571 (i) supplies. So the statement records
sigma-blindness, and the mechanism's verbatim transport to 3x-1, as
not proved. Whether the full argument's exceptional-set fine
structure could host a sigma reader is not decided either, and is
fenced in the statement (see
[doors/sigma_variant_refinement/](../../../../../research/wall/wallb/d4_d5/tao_mechanism_l302/doors/sigma_variant_refinement/_index.md)).

(Adjudication note: twin-identical declared inputs do not by
themselves entail that every joint reader of valuation, magnitude,
and offset data commutes with negation -- an exact counter-model
preserves every named marginal while an admitted joint reader changes
sign, and the finite-window fence of L571 (i) supplies no
infinite-horizon bridge to the propagation core -- so the sigma leg's
"transports verbatim" conclusion awaits that joint-invariance bridge;
the card's verification record holds the counter-model and the
surviving legs.)

**Consequence for the door.** Whether the strongest known
measure-relaxed decrease consumes sign-of-c content at mechanism
level is not proved here: its declared inputs are twin-identical as
marginals, and the remaining step is the joint-invariance bridge
(adjudication note above). Family
discrimination enters only through the multiplier port
sign(L_q - 2) = sign(q - 4) -- the same port that fuels the Terras
instrument's budget arithmetic
([[theory/wall/wallb/d4_d5/L205_terras_instrument/_index|L205]]) and gf1's
margin arithmetic (L174/L180). That a sigma-variant refinement of
the theorem, if one exists, must read order-coupled value data
absent from this reconstruction awaits the same bridge;
residue-alphabet refinements collapse by the finite-depth affine
collapse (L571 (i)), at finite depth with explicit windows only.
