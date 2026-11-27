---
name: research/spine_potential/g1_tower_kill_l527/finite_boundaries/transport
desc: "Exact strong-record losses, canonical windows, centered residues, and the unresolved cofinal remainder-quality estimate."
tags: []
sources: []
created: 2026-10-26T16:41:23Z
updated: 2026-10-26T17:41:08Z
---

# research/spine_potential/g1_tower_kill_l527/finite_boundaries/transport

***

Use the strong records of [[theory/g1_tower/L3580_priced_resonance_resource/_index|L3580]], the exact canonical window of [[theory/g1_tower/L3581_canonical_record_window/_index|L3581]], and the actual reset 2^k M'=3^d M+A. Its raw record pullback has exponent a+d, valuation K+k, and offset C'=3^a A+2^k c. Its exact loss in quality is kappa*d+log2(1+3^a A/(2^k c)). A positive strong pullback is automatically the least positive offset, so the surviving pairs inject within a fixed prefix. Signed tolls require preserving the sign of C'.

The formulas labelled (B21) and (B23) below are the
[[research/spine_potential/g1_tower_kill_l527/finite_boundaries/resonance_drift|two-scale and interior-gap reset families]]. The exact raw quality identity is

```text
omega_original = omega_local-kappa*d-log2(1+3^a*A/(2^k*c)).  (B26)
```

An H1 contradiction would follow if cofinal actual resets forced infinitely
many distinct records above this cutoff at the same original M. That is a
concrete unfinished supplier: match the ordered records under (B26), retain
their losses and all coherent reset offsets, and seek an amortized bound
that prevents every new deep record from being spent in those losses. The
necessary arithmetic estimate is OPEN. Deep local depth alone gives no
positive net gain under (B26); the k precision has already been paid for.
The complete H1-specific supplier is equivalent to L527 by contradiction
and vacuity, not a strictly weaker keystone. Its proposed tool is the
injective transport plus a coherent loss estimate on the full record set.

The exact first test matches actual finite record lists across the root-seven
reset and (B21), (B23), recording every lost or wrapped offset, and checks
signed cyclic controls with their actual accelerated affine coefficients.
At kappa=1/2 and a<=20, the bank reset 1 to 7 has six future records and
only two surviving strong pullbacks. For (B21) at d=2,N=217,433,649 the
future/surviving counts are 162/54,306/90,450/126, with losses
108,216,324. The a<=12 interior-gap chain and all cyclic controls also
retain their exact lost or nonpositive offsets. For 3x-1, some pulled-back
offsets are negative, so deleting the sign would change the problem.
These are truncated counts, not full resource counts or an asymptotic
obstruction. They reject any first matching that silently preserves every
future strong record. The next test must group consecutive records and
pay these losses, to find an estimate beyond (B26). No such saving has
been established here. The exact checker is `evidence/util/resonance_transport_test.py`;
it compares rational exponentials of qualities rather than floating logs.

The canonicalization check in `evidence/util/resonance_transport_test.py` also covers full-prefix transport.
It also composes eight actual seed-seven anchor resets. At M=1 the
raw squared quality is bounded by 28^2/2^(a+D_j); thus D_j>=8 kills all
raw strong pullbacks. Reduced offsets and all resulting strong survivors
are computed separately, with finite exponent ranges still labelled.
In these tests canonicalization recovers no further strong records on
the two-scale or interior-gap families, and none after the first composed
seed-seven reset. It does recover one extra strong record on the positive
5x+1 cycle edge 13 to 33. Thus positive recovery can occur on a cyclic
control and cannot itself imply divergence or the needed H1 gain.
The recovery counts decide only the tested instances. Neither a positive
finite recovery nor its absence proves the cofinal H1 remainder estimate.

For fixed kappa>0, the original strong record set


```text
R_kappa(M)={(E,L): L-log2 c_M(E,L)-kappa E>1}
```

is finite by L3580. On any sequence of prefixes with D_j tending to infinity, canonicalization
eventually finds no strong original records, because the fixed original
record table is finite. This observation does not refute L527: a purported H1-specific
survival lemma would contradict this finiteness and thereby prove L527.
What it refutes is an attempt to obtain survival from the canonical
identity alone. The desired arithmetic input is that H1 forces a useful
entry in these far-tail windows, despite the fixed-integer constraint.

There is no separate cross-prefix distinctness gap. Along an infinite
reset tape D_j tends to infinity. If useful entries existed at cofinally
many such prefixes, their exponents E_j>=D_j would tend to infinity, so
infinitely many entries would automatically be distinct. The missing
input is cofinal survival/quality, not counting duplicate entries.

The binary meaning is explicit. When c_M(E,L)<2^L, a strong record says
that the suffix of 3^E M of precision L is exceptionally close below
2^L, by a relative factor less than 2^(-kappa E-1). Equivalently it has
a sufficiently long high all-one portion above its small complement.
Evertse's two-term bound prevents such gaps of any fixed linear rate at
arbitrarily large E for one fixed M. A local tending-depth condition
alone gives no established linear-rate original-source gap.

Centering the residue is a tested repair, not a solution. Define
r_M(E,L)=c_M(E,L) if c_M(E,L)<2^L and c_M(E,L)-2^(L+1)
otherwise. Then |r_M|<2^L, r_M is nonzero odd, and the same exact
valuation L holds. The sum 3^E M+r_M is a positive odd multiple of 2^L,
so a zero form has not been smuggled in. Two-term the fixed-dimensional Evertse inequality again makes
records with L-log2|r_M|-kappa E>1 finite, treating the two signs and
excluding the zero sum explicitly. This can add finite useful entries,
but supplies no cofinal H1 selector. The finite tests exhibit more signed
than positive entries in several actual prefix windows; they do not
justify an all-orbit improvement.

## A lighter penalty cannot remove the arithmetic price for free

The loss kappa D in the full-prefix transport suggested reducing the
exponent charge. At zero charge even one fixed positive offset suffices
to make the proposed resource infinite. For every N>=4 there exists
0<a_N<2^(N-2) with


```text
3^a_N+7=0 mod 2^N.                                     (P3)
```

Indeed 9 has order 2^(N-3) modulo 2^N and generates precisely the units
congruent to 1 modulo 8. The order follows by induction from
v2(9^(2^j)-1)=j+3. Since -7 is 1 modulo 8, take a_N=2b_N with
0<b_N<2^(N-3). These exponents cannot remain bounded as N increases,
since no positive integer 3^a+7 vanishes. At any fixed positive odd M,
the fixed offset c=7M therefore has


```text
v2(3^a_N M+7M)>=N.
```

Consequently a logarithmic charge theta*log2(a+1), with 0<=theta<1,
does not make the supremum finite: its score is at least


```text
(1-theta)N + 2theta - log2(7M),
```

up to the harmless strict bound on a+1. The zero-charge case is included.
At theta=1, [[theory/g1_tower/L3530_logarithmic_record_price_failure/_index|L3530]]
gives infinitely many exponents at the fixed bank M=5 and offset c=1
with K-log2(a+1)>=2. Thus the cutoff-one record set is infinite for
every 0<=theta<=1. This endpoint statement does not assert an
unbounded score. The case theta>1 remains open here; the linear-charge
theorem supplies no logarithmic upper bound for all variable offsets.
These are failures of the tested lighter-pricing resource, with no
lower bound on the needed Collatz drift.

## Exact remaining gap

[GAP 13] Prove that tending pd depths on one positive integer force cofinal
positive or centered original-table records whose quality exceeds one.
The exact window alone does not prove this; the growing original exponent
already makes distinctness automatic. This complete H1-specific assertion is
equivalent to the target by contradiction and vacuity. Its proposed tool is
an arithmetic estimate for the canonical remainders of coherent reset carries,
with their ordinary size and full prefix cost retained. No such estimate is
proved. Centered residues supply no proved selector, and logarithmic
pricing with coefficient at most one loses the finite cutoff-one
record set.
