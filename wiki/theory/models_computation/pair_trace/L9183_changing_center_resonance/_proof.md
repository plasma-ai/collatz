---
name: theory/models_computation/pair_trace/L9183_changing_center_resonance/_proof
desc: "Complete argument and precise scope for L9183."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9183_changing_center_resonance/_proof

***

## 1.1 Label-state valuation: proved at its displayed scope

Write z=(A n+B)/Q, and let w(x)=(a x+b)/q, D=q-a. Then

    v2(D(A n+B)-bQ)-v2(Q) = v2(Dz-b).

The identity includes the zero case with valuation infinity. It removes n
from this particular valuation after z is specified. It does not show that
functions of n, the prior maximum, another source, the full affine prefix,
or the previous word can be omitted from every successful potential.

The numbers n^(-2) and 3^m/2^t themselves encode n and (m,t). Saying that
history is a function of these data is not a theorem that history adds no
usable constraint. The exact fixed-source congruence likewise encodes a
history without providing a bound on it.

## 1.2 Repetition divisibility: proved; claimed recharge consequence false

For a nonempty word w with coefficients (a,b,q), if one actual positive
integer x follows w repeated r times, then

    q^r divides (q-a)x-b.

If this numerator is nonzero,

    q^r <= |(q-a)x-b| <= |q-a|x+|b|.

Subtracting the rational fixed point b/(q-a) from the r-fold affine
identity gives D*w^r(x)-b=a^r*(D*x-b)/q^r. The left side is an integer
and gcd(a,q)=1, proving the divisibility. A zero numerator on an actual word means a genuine
cycle, and is excluded from the nonzero inequality. For 3x-1 the absolute
value on b is necessary. The analogous bound for coefficient five has
log2(5) in place of log2(3).

The inference in the proposed closure that replenishment is bounded by *height gain*
is false. With E=10 and W=110, take h>=3 and

    x=2^(h+2)-7,       E(x)=3*2^h-5 < x.

Both steps of E are actual shortcut steps. Yet

    v2(x+5)=1,         v2(E(x)+5)=h.

For example 249 -> 187 by E raises W fuel from 1 to 6 while decreasing
height. The increase is unbounded as h grows, while the height ratio tends
to 3/4. An upper bound by the *current* height is not an accumulated charge
against height increments. This does not refute a nonlocal charge that also
keeps previously available credit.

## 1.3 Mergers: common future proved, retained-state neutrality false

If two sources meet at z, their subsequent integer values and parity bits
are identical. Whenever the common tail has finite completion, the completions satisfy

    L(n)c(n -> z) = L(n')c(n' -> z) = L(z).

At the one-step merger into 6t+2 the odd and even ancestors have limiting
trace weights in ratio 9:1. This calculation is correct.

It does not identify their original guards, clocks, previous maxima, or
liabilities. Even the literal assertion that a singleton *pair* is specified
by one (n,t) is false. At time six, in the original source window [1,64],
the following three full-conductor singleton states all end at 26:

| source | word | A | B | Q | previous maximum, endpoint included |
| --- | --- | --- | --- | --- | --- |
| 19 | 110011 | 81 | 125 | 64 | 44 |
| 56 | 000111 | 27 | 152 | 64 | 56 |
| 18 | 010111 | 81 | 206 | 64 | 26 |

Each word has exactly one source in [1,64], its displayed residue modulo
64. The pair (19,56) and the pair (19,18) have the same left source, left
time and common endpoint but different right affine coordinates, original
weights and history. If the state contains both labels, determinism makes
their histories functions of both labels and time; it still does not prove
that these data are irrelevant to a potential.

The deterministic common-future assertion does not imply pair-state
neutrality. Conditional on finite completion along a divergent orbit,
c_t=x_t/L_t tends to infinity; eventual positive periodicity gives c_t->0.
The clock is neither bounded nor monotone in general. Positive carry L_t
is monotone; its boundedness on divergent sources is a separate input,
not a consequence of the label-state valuation identity.

## 1.4 Controls are tests, not an impossibility theorem

The displayed identities also hold for coefficient five. That observation
and a long finite five-map excursion do not prove that no closure from
them exists: five-map divergence is not proved. They identify the need for
an actual coefficient-specific step. The critical transfer in L9184 supplies
such an object, but not yet its decisive estimate.

## 2. First repair: transport the change of center exactly

Keep two nonempty words w=(a,b,q), v=(a',b',q'), put D=q-a,
D'=q'-a', and Delta=D'b-Db'. After r actual repetitions of w, let
z=w^r(x) and h=((Dx-b)/q^r), an integer. Then

    D(D'z-b') = D' a^r h + Delta.                    (2.1)

This is obtained directly by substituting the repeated affine formula.
Since D,D',a are odd, whenever h and Delta are nonzero with unequal
2-adic valuations,

    v2(D'z-b') = min(v2(h),v2(Delta)).                 (2.2)

Unbounded recharge can occur only on the exact resonance
v2(h)=v2(Delta), followed by cancellation in (2.1). For E and W,
Delta=-6. The displayed recharge family has v2(x-1)=3; one E consumes two
bits and leaves v2(h)=1=v2(Delta), permitting arbitrarily large W fuel.

**First test.** `research/spine_potential/reachable_pair_potential/trace_laws/evidence/exact_repairs.py` checks 3,904 actual repeated
E/W transitions through source 4096, including both orders and identical
centers, with no failed identity. It checks the recharge family for
h=4,6,10,32,100 and repeats the nonzero-fuel and zero-cycle cases for
3x+1, 3x-1 and 5x+1.

**Exact gap after repair.** Unknown: a cumulative, fixed-original-source
bound on the resonant cancellations in (2.1). Counting free residue classes
at each switch would resample a source. The arithmetic relation is retained,
but no summable resonance charge follows. Therefore GAP MIXED remains open.
Neither its full assertion nor every history potential has been refuted.

## Verification and scope

This argument is author-recorded. The [[research/spine_potential/reachable_pair_potential/trace_laws/evidence/_index|shared evidence recomputes the exact finite witnesses and labels floating diagnostics]]. Neither an asymptotic positive-head estimate nor independent verification is claimed.
