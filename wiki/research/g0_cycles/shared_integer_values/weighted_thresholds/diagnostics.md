---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/diagnostics
desc: >-
  Exact controls, carry counterexamples, switch-chain limitations and
  residue-weight failures for the weighted threshold supplier.
tags: []
sources: []
created: 2026-10-27T09:07:01Z
updated: 2026-10-27T09:07:01Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/diagnostics

***

These comparisons test the open supplier in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/_index|weighted
threshold sketch]]. They retain failed hypotheses at their exact scope.
They do not exclude a nontrivial ordinary cycle. The named finite cases
are reproducible through the shared evidence entry point.

## Crossing endpoints do not supply the small detector

On the retained seventeen-state rational fixture, enumerate all proper
cuts. A cut-sum core, an opposite crossing-source pair core, and a
consecutive drop core all have normalized minimum greater than one.
Even allowing two distinct positive crossing endpoints above the cut
and two distinct negative crossing endpoints below it gives minimum
16582003/5077565, greater than 3.26. The unrestricted separated four-value detector
has core below 0.069. Restricting the selection to crossing endpoints
therefore loses a detector present in the same ordered source.

The determinant n_i*n_(j+1)-n_j*n_(i+1) of two opposite edges sharing
a cut is quadratic and has normalization q^2. Its normalized core
minimum on this fixture lies between 3.95 and 3.96. Thus this particular
nonlinear repair also misses the fixture. These are exact finite
counterexamples to the corresponding universal rational-source suppliers,
not a classification of all nonlinear functionals.

## History agreement and the extra carries

If two values share L forward exponents of total S, their difference
is multiplied by 3^L/2^S, so its core is unchanged. If their first
unmatched exponents are a!=b, oddness gives
v2(n_i-n_j)=S+min(a,b). Shared backward history gives a lower bound
on v3. For a binary alphabet {1,2}, the first unequal backward labels
give unequal residues modulo three, so v3 equals that history length.
For general alphabets that equality need not hold.

For the seventeen-state detector, pair (16,11) and (3,13). Both share
L=5 and S=6 and have v2=7; their v3 values are 0 and 1. Adding the
two positive differences gives v2=13: six extra binary digits arise
from the addition, rather than the shared histories.

For the large detector use pairs (8,0), (9,1), (15598,15600). Their
forward lengths and totals are (3,3), (2,2), (0,0), and backward
agreement lengths are 0,1,2. Their actual (v2,v3) are (4,2), (3,3),
(3,2), while the sum has (18,4). No pairing supplies these extra
fifteen dyadic digits solely through a common forward history.

Large extra carries also occur on ordinary integer transients. Write
the small tuple on the whole finite word as (A x+B)/2^S with A odd.
Solving A x+B=0 modulo 2^(S+r), then adding a large positive multiple
of that modulus, preserves the exponent word and the tuple separation.
The individual pair valuations stay seven. Exact examples at
r=40,80,160 have tuple v2=40,81,161 and cores
1374126385,707974451,670194137. The r=40 start is
383479244916799337087 and its endpoint is
368971915510836152959. They are not closed. A carry estimate needs
a real-size bound for the same actual source.

## Semigroup and bounded-domain comparisons

The unbounded separated minima of L2580 are exactly the value gcd
and gap gcd cores. On the integer controls the unbalanced normalized
minimum is one; the balanced multiplier-five cycle through 13 instead
has minimum five, since its gap gcd is ten. On both offset-five
comparisons the normalized minimum is 1/5; on offset 59 it is 1/59.
The ordinary integer clearings remain consistent with their own floor.

At all offsets 1<=c<=199 prime to six, the complete functional graph
on odd vertices at most 100001 contains 44 primitive nontrivial cycles
with minimum exceeding c. Every one has core(h)<c, where h is its gap
gcd. The largest ratio is 7/13, at offset 13 on the cycle
(211,323,491,743,1121), with h=14. This finite graph result says
nothing about cycles leaving that vertex range or other offsets.
The corresponding universal balanced inequality is unproved.

The six-run family of L2184 with F=H=8 at
(K,E)=(100,159),(306,485),(1000,1585) has an adaptive separated
pair at orbit indices (9,10), with dyadic valuations 32,118,406.
Its ranks are (21,25),(20,24),(20,24). The normalized cores are
approximately 1.61e-8, 6.02e-32 and 4.82e-120. This confirms the
outside-prefix repair, not a universal fixed-prefix supplier.

## Residue weights: strict prefixes without a contradiction

Put lambda(n)=1 for n=1 mod 4 and -1 for n=3 mod 4. When m=3,
c>0, c=1 mod 4, and all n>c, this is negative on upward sources
and positive on downward sources. Every proper weighted prefix is
strictly negative by the crossing identity, whereas the full sum is
zero. Connectedness ensures that a proper cut has crossings.

This holds at all sixteen cuts of the offset-five seventeen-cycle,
both cuts of (19,31,49), and all sixteen cuts of the small retained
rational fixture in its integer clearing. It therefore fails to
distinguish the literal unit from offsets congruent to one modulo four.
The negative and multiplier-five controls, and offset 59, have the
opposite prefix sign in the exact test. The last values compensate the
strict prefixes; no contradiction follows. Arbitrary other residue
weights are not classified by this example.

## Switch chains and their missing height comparison

For a run of exponent b and length R starting at z, write
A_b(z)=2^(bR)w_j. If the preceding run has exponent a and length L,
the same switch vertex gives

    (2^b-3)3^L w_(j-1)-(2^a-3)2^(bR)w_j=c(2^a-2^b).

The w_j are signed. After sign rearrangement and division by the gcd,
this is a positive primitive abc triple. Factoring every switch of the
small controls gives the following descriptive quality ranges:

| Source | log(max triple)/log(radical), minimum to maximum |
|---|---|
| 3x-1 through 5 | 0.61315 to 0.77371 |
| 3x-1 through 17 | 0.47506 to 0.89152 |
| 5x+1 through 13 | 0.67018 to 1.01290 |
| 5x+1 through 17 | 0.66935 to 0.85760 |
| offset-five seventeen-cycle | 0.44746 to 0.76650 |
| offset-five three-cycle | 0.77371 to 1.22630 |
| offset 59 | 0.36888 to 0.45206 |
| seventeen-state rational fixture | 0.36943 to 0.41354 |

The table is a finite diagnostic; abc is not used as an established
premise. Even conditionally, the desired consequence is incomplete.
On a binary ordinary-unit switch put u=(z-1)/2, v=(z+1)/2. They
are coprime, v=u+1, and opposite members contain the powers 3^L
and 2^(bR). For the latter assertion, the centred coordinate at the
run's final odd vertex is even; transporting it backwards through the
run gives divisibility by 2^(bR+1) before dividing by two. For
P=3^L*2^(bR),

    rad(uv)<=6uv/P<=6v^2/P.

Assuming v<=C_epsilon rad(uv)^(1+epsilon) gives only

    v >= [P/(6 C_epsilon^(1/(1+epsilon)))]^((1+epsilon)/(1+2epsilon)).

Multiplication over all switches needs a global upper bound on the
product of their heights. None is supplied. If the number of switches
is proportional to K, the resulting lower bound per switch is only
a constant. A minimum-height bound does not bound that product.
Thus even the conditional argument leaves an exact global gap.

## Centre clearing and residue-size diagnostics

The denominator mask in L2583 gives these exact values:

| Source | D | C | q | gcd(D,Q) | Q modulo D |
|---|---:|---:|---:|---:|---:|
| offset-five seventeen-cycle | 5077565 | 145 | 5 | 5077565 | 0 |
| offset-five three-cycle | 5 | 5 | 5 | 5 | 0 |
| offset 59 | 295 | 5 | 59 | 5 | 115 |
| seventeen-state rational fixture | 5077565 | 61 | 5077565 | 1 | 3388086 |

Here 5077565=5*71*14303. The offset-five seventeen-cycle's cleared
sum has valuation one at each factor, while the rational fixture's sum
has valuation zero at each. Reinstating the original numerator yields
D|N_0 iff q=1, but does not prove nonvanishing of its modular class.

The residue convolution tests retain 3 low and 91 high two-tuples for
the small fixture, and 84 low and 4495 high three-tuples for the large
one. Their distinct residue supports have sizes (3,90) and (84,4494).
The support-size sums divided by M are 0.0113525390625 and
0.00021560103804976852. Generic support density is insufficient.
The exact nontrivial Fourier contributions are about 0.966675 and
0.982218, with generic error bounds 16.6092 and 614.5458.

Every raw pair of tuple sums fits the real window in the small test,
whose maximum gap/(qM) is 0.4059498. In the large test that maximum
is 27.500923, although its sole congruent pair fits. On both ordinary
rank-and-residue lifts the same unique congruence fails the real window.
The actual metric closing condition, rather than another unweighted
count or a finite residue replacement, is the remaining input.
