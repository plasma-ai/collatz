---
name: theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/evidence
desc: "Exact literal half folds, their parameter coverage, changing-height and normalization countertests, and signed integer controls."
tags: []
sources: []
created: 2026-10-24T22:17:44Z
updated: 2026-10-24T22:37:15Z
---

# theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/evidence

[[theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/_index|..]]

[[theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/evidence/main.py`.
The checker uses integer and Fraction arithmetic and keeps its
obligations active under optimized Python. Runtime is a few seconds.

The complete diagnostic family has $1\le H\le6$, $1\le t\le5$,
$h_0=H$, $h_t=-H$, every intermediate $h_i\in\{H,-H\}$, and
independent $c_i\in\{1,2,3\}$. Set $v_i=c_i+H$ at a sign
change and $v_i=c_i$ otherwise, then
$e_i=v_i+(h_i-h_{i+1})/2$ and
$e_{i+t}=v_i-(h_i-h_{i+1})/2$. This gives 27,990 words;
25,289 satisfy the stated gcd condition. Both conductor signs are
checked for the rational identity. No finite census supplies the
universal or conditional integrality proof.

The explicit positive example $(1,1,1,1,7,1,1,1,1,1)$ folds to
$(1,1,1,1,4)$ with initial value $211/13$. All source values
exceed 1. It demonstrates the rational identity, not an integer
cycle. The two unit witnesses are reconstructed from their literal
carry data and show the exact non-dyadic step factors 6 and $10/3$.

The checker also retains the finite carry transition proof for the
constant-$|h|=3$ unit stratum and the integer-pair failure of removing
all factors 2 and 3 from the normalized sum. These are separate
local claims described in the linked research argument; the latter
pair is not represented as a periodic orbit.

The positive constant-magnitude example is also repeated two,
three, four and five times. Even repetitions have zero half
discrepancy; odd repetitions retain the profile and yield a target
with period five, half the source's primitive period ten. This
checks the repeated-presentation case of the strict decrease proof.

The two unit witnesses also test changing the target itinerary.
At each distinct half cut, the three candidates are the weighted
average, its 2-adic odd part, and the integer-normalized sum with
all factors 2 and 3 removed. Among the 96 cut-and-family choices,
94 are positive rational 2-adic units. Each valid candidate is
followed for all lengths $1\le\ell<2t$ using its exact forced
valuations; none returns to its initial value. No target exponent
total is fixed. Determinism makes this complete for those starting
values, not for arbitrary corrected starts or integer-only rules.
