---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/interfaces
desc: "Exact failures and conditional repairs for cluster amplitudes, overlapping prime cylinders and noncanonical content."
tags: []
sources: []
created: "2026-10-27T20:10:00Z"
updated: 2026-10-27T20:15:13Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/interfaces

***

### Response and the closure term

With reference before X, P_j the multiplier to block endpoint j, R the
whole leading coefficient, and rho the full multiplier, a block j in the
unused arc from X to Y has exact response

```text
Delta Z = (Delta beta_j/P_(j+1))
          * [sum_(t in Y) gamma_t P_t + rho R/(1-rho)].
```

This is the [[theory/g0_cycles/L2321_ps_response_small_ball/_index|L2321]] formula with its whole closure term. For a close gap,
|R|*x_ref<=|C|+2. Since P_(j+1)*x_ref>=x_(j+1)/2 and
xmin>=rho/[3(1-rho)], the absolute closure response before Delta beta is
at most

    6*(|C|+2) <= 9600 B*2^W+12.

The factor B cannot be dropped. With canonical coefficients this can be
O(2^(2W)), not the asserted O(2^W). The offset differences are at least
15/16 for the selected climb bits and 3/16 on descent. A sufficient safe
cutoff such as |Q_j|>=64+2*|closure_j| pays these sizes and the four-unit
gap window. The unadjusted cutoff eight does not suffice for descent.
Separate the number of usable blocks from the number selected at stride
seven. A numerical summed decay rate has not been rederived with
these losses and the actual branch count.

### Branch measurability is weaker than a product tail

For a fixed original vector, DT modulo 2^(s+1) depends only on future
parity prefixes of length s+1 at its labels. DT modulo 3^(t+1) depends
only on the previous t+1 rows at its labels, by backward iteration of
the literal recurrence. Trimming these neighborhoods from a free arc
makes membership in a fixed branch measurable outside the middle offsets.
This remains true for formal-constant pieces.

Multiplying prime tails and a real small-ball factor additionally requires
DISJOINT fresh block sets for the two prime tails, with unit coefficients
after their content removal. Marginal bounds alone do not suffice. For
m independent descent blocks, a specified future residue modulo 2^(6m)
at their start and the matching past residue modulo 3^(2m) at their end
both specify the SAME m choices. Joint mass is 2^-m, whereas multiplying
even the safe rates gives 2^-m*2^(-m/2). No constant repairs this discrepancy
uniformly in m. This refutes unlicensed multiplication, not a theorem
with genuinely disjoint fresh sets.

The single-prime cylinder repair uses a union over single tails. For the separated-cluster method one must either
construct a disjoint layout with the needed conditional unit congruences,
or first combine one paid tail with the real-response bound. Middle-arc
branch measurability alone does not prove that conditional probability
estimate. This is a separate remaining assembly gap.

### Amplitude test and original-form legality

All cuts of the 1691 retained gaps were tested: 8076 in total, of which
704 belong to the 152 leading-relation gaps.

- 2707 Y restrictions contain labels of only one form; only 264 contain
  that WHOLE original form. Within the leading-relation subset the counts
  are 190 and seven. None of the 264 whole forms meets width >r+7 using
  the retained certificates r=15 or 18.
- Sixteen Y amplitudes vanish. In three cases both individual Y parts
  have zero leading coefficient. Other zeros cancel nonzero leading parts.
- Every nonzero amplitude passes its exact denominator bound. Some cuts
  attain that bound exactly. The measured excess ranges from zero to
  roughly 97 bits; it supplies no uniform improved amplitude bound.

[[theory/g0_cycles/L2319_wide_height_scaled_margin/_index|L2319]] is about whole original forms, not arbitrary restrictions of one.
A one-label restriction, for example, is not even a zero-sum original
vector. Moreover a real-value bound is not automatically a homogeneous
coefficient bound: retain and subtract the affine constant. Thus the
proposed direct repair lacks its hypotheses on most cuts. A theorem for
arbitrary cluster restrictions with their constants is a genuinely new
input, still open here.

### Retain constant pieces and move the reference

The terminal reading of the proposed implication "if both parts are constant,
Z is an alias" is false. If ALL active cluster parts are constant the
alias conclusion holds; two terminal constant parts alone do not suffice.
An exact counterexample is K=15601,E=24727,seed=5:

    T1=x15-3*x58+2*x59,       branch (1,7),
    T2=-x4+3*x31-2*x42,      branch (3,1),
    Y={58,59}.

The row at 58 has exponent one, so -3*x58+2*x59=1. Thus the Y pieces
are 1 and 0. Nevertheless the whole distinct norm gap is approximately
1.8690797677594362, and the positive orientation of that gap has leading coefficient at reference 4
11663370683047/3458764513820540928, nonzero. Two further exact instances
are in the exact replay output.

Repair: an integer-coefficient formal-constant piece lies in Z[1/6] and
D^-1 Z, hence is an integer. Keep that integer and collapse the remaining
nonconstant part at its own endpoint. Here T1=x15+1. Generally write
T=T_X+c_Y. The right-reference leading integer is that of T_X; c_Y only
changes the cleared constant. Excess 2-adic valuation uses the fresh
future at X after paying v2(R2_X), not automatically a cost proportional
to the separating exponent span. The reverse statement applies at three.
This algebraic repair is proved. Its neighborhoods can consume the
separating arc, so their lengths and the remaining response still need
probabilistic accounting.

## A primitive noncanonical counterfamily

The coefficient-sensitive conclusion is false for arbitrary primitive
zero-sum vectors with bounded coefficients. In a PS law having at least
m+1 climb blocks, force its first m+1 blocks to be (1,1,1,3), whose map
is (81x+65)/64. Periods with arbitrarily many climb blocks allow m to
grow. Take

    T=17*x0-81*x_(4m)+64*x_(4m+4)=17*x0+65.

For the right reference at 4m+4, exactly

    R2=17*2^(6(m+1)),       C2=65*2^(6(m+1)).

Both are divisible by the same arbitrarily large power of two. The vector
has gcd one, coefficient sum zero and B=81. Its active width is
(m+1)*log2(81/64)+O(1), while the dynamic content is 6(m+1). The vector is
not canonical: its constant pair would require the excluded repunit 81.
This is not claimed as a counterexample to original bounded extensions.

Exact modified PS words at m=8,16,32,64 give widths 3,5,11,22 and dynamic
contents 54,102,198,390. This refutes both an arbitrary-vector O(log B)
content bound and an arbitrary-vector W+O(log W) repair. The improved
argument must keep the actual original coefficient family. The previous
h/700 argument remains valid because it paid an arc-length bound instead.

## One-prime conditioning with a middle response

A scoped conditioning argument is available. Fix a coefficient recipe,
label blocks, and a proposed valuation branch (and signs for the normalized
linear combination). Partition a separating arc into A,B,C. A contains all
needed future binary prefixes after X; C contains all needed ternary pasts
before Y; B is the middle. Fix the outside O, including the corresponding
neighborhoods on the other cyclic arc, so those neighborhoods do not wrap
back into B. Drop sign and height realization from the probability upper
bound; actual valuation membership remains measurable in (A,O,C), outside B.

If a selected X-part of an original form is nonconstant, collapse it at the
common right block boundary r of X, just before A. This includes transport
from that form's own last label to r; the intervening exponent sum is added
to its binary content. Suppose the resulting leading coefficient has 2-adic content k and
that the selected full-form branch s gives p=s-k>0. If all other pieces'
residues at that precision are fixed outside A and B, the branch solves one
unit congruence on A. Its probability is at most C_a*2^(-p/6), up to the
specified endpoint loss. If m stride-separated B responses have absolute
value at least eight, [[theory/g0_cycles/L2321_ps_response_small_ball/_index|L2321]] gives the uniform conditional small-ball bound
2^-m for the length-four window. By conditioning first on (O,C), then A,

    Pr(branch and close gap) <= C_a*2^(-p/6)*2^-m.

No second prime atom is multiplied. This is a conditional lemma with its
layout and amplitude hypotheses displayed; it is not a uniform branch sum.
The exact response coefficient is fixed by the recipe and label blocks,
even though its affine constant changes with A and B. The actual signs and
heights need not be measurable outside B because their realization events
were dropped.

First test on the 8076 retained cuts: using complete climb blocks, trim
ceil((s_max+1)/6) blocks at the X end and ceil((t_max+1)/4) at the Y end.
There are 935 nonempty middle layouts; 292 have positive selected excess
precision after transport to the common block boundary. None has a
certified response of size eight. The largest response with the 60/64
offset is approximately 2.00549; allowing the larger 90/64 pair still gives
a maximum below four (approximately 3.00823, with the exact rational bound
checked). This is a failure of that sufficient amplitude test, not proof
that every stronger conditional small-ball analysis fails. It
agrees with the finite stable-cylinder obstruction: fresh entropy by itself
cannot smear a close gap. The exact leading amplitude remains the missing
input after this layout repair.

The counterexamples, exact rational response bounds and literal controls are recomputed by [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/evidence/_index|the exact finite replay]]. The conditional layout is not a uniform probability estimate.
