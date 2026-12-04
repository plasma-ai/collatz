---
name: theory/models_computation/ordered_phase_cover/L11007_green_numerator_nonvanishing/_proof
desc: "Proof with full original conductor, exact hypotheses and control scope."
tags: []
sources: []
created: 2026-10-29T01:37:55Z
updated: 2026-10-29T01:37:55Z
---

# theory/models_computation/ordered_phase_cover/L11007_green_numerator_nonvanishing/_proof

***

## Arithmetic coordinates retain the whole source

Work in the rational algebra Y^r=1/2. Put b=floor(A/r), t=A-br.
The coordinate q_j=Aj mod r is an actual sorted phase rank only when
the separate order theorem applies. In this proof it is a bijective
arithmetic coordinate. The k_j are allowed to be negative and need not
be minimum-anchored scales. No rational phase is rounded.

Changing coordinates in every native equation
2^(a_j)C_(j+1)=3C_j+D gives

\[
(2^b-3Y^t)U=Y^tP.
\]

Define T by the r distinct assignments in the statement. Its entries are
positive integers; T_0=3^(r-1). Direct cancellation, or the finite
geometric sum, gives

\[
(2^b-3Y^t)T=D Y^t.
\]

The effective homogeneous recurrence has no nonzero periodic vector:
after one turn it would satisfy 2^A v=3^r v, and D!=0.
Subtracting the two displayed identities after multiplication by P
therefore proves TP=DU. In particular every coefficient of TP is
P_(q_j)C_j, so every cyclic numerator is retained.

## Sign and exact compression

For the given Q, let Z=TQ and H=PQ. Every P coefficient is positive,
and twisted convolution uses positive weights. Thus

\[
V=PZ=TH>0
\]

coefficientwise. Its recurrence is
(2^b-3Y^t)V=D Y^tH. Iterating exactly r times from time s yields

\[
D V_{As\bmod r}=D\sum_{d=0}^{r-1}
 3^{r-1-d}2^{\lfloor(s+d)A/r\rfloor-\lfloor sA/r\rfloor}
 H_{A(s+d)\bmod r}.
\]

Cancel D. If H vanishes outside the arc [s,s+ell], this is
V_(As mod r)=3^(r-1-ell)N, where

\[
N=\sum_{d=0}^\ell
 3^{\ell-d}2^{\lfloor(s+d)A/r\rfloor-\lfloor sA/r\rfloor}
 H_{A(s+d)\bmod r}.
\]

Consequently N>0. No endpoint coefficient needs to be a unit modulo
three; no independent phase realizers are introduced.

For D>1, the full root identities from [[theory/models_computation/ordered_phase_cover/L10999_coupled_conductor_filters/_index|L10999]] give
C_0=3^(r-1)P(Y) modulo D. Compression is H(Y) times a unit.
Since H=PQ and only powers of two are cleared, D|C_0 implies
D|N. For D=1 the divisibility statement is automatic. A general Q
need not be a unit, so equality of the two gcds is not claimed.

## Relation to positive cumulative filters

The condition TQ>=0 is sufficient, not necessary. It contains the
positive cumulative construction in a good cell
0<delta=A-r log_2(3)<1/r. To see this, for 1<=j<=r and q=Aj mod r,

\[
T_q=3^{-1}2^A2^{q/r-j\delta/r}.
\]

Consecutive positive q increase the exponent because the change in j
has absolute value at most r-1. Also T_0<T_q<2T_0 for q>0.
Thus (1-Y)T is coefficientwise positive. For Q=(1-Y)R with
nonzero R>=0, TQ=((1-Y)T)R>0. This containment is not asserted
outside the good-cell range.

For the 17-phase source in [[theory/models_computation/ordered_phase_cover/L11006_positive_filter_window_obstruction/_index|the positive-window obstruction]],
the exact integer vector

```text
Q=(-1,0,0,0,-1,0,0,1,0,1,-1,0,1,0,0,1,0)
```

has l1 norm seven, TQ>0 and eight cancelled times. Its cumulative
vector has minimum -1 and maximum 2, so it is outside the positive
cumulative cone. Its compression is 10360, with span eight and radix-free
part 1295<D. This comparison uses the explicit matrices and vectors, not
the positive cumulative cone's existence as a premise for the theorem.

## Complete wider witnesses and limits

The retained seven Green filters include both 306-phase mandatory words
with all original phases and conductors. Their 40-time filters have
l1 norms 175959 and 14044, and exact strict certificates. The original
gcds are one and 929; the latter number is never substituted for D.
A dense band source has 40-, 64- and 90-time filters of norms 34,
106 and 255. The exact replay checks their signs and all native equations.

The complete word with twelve ones followed by nine has r=13,A=21,
D=502829, h=1586131/502829>2 and maximum actual scale seven.
Its actual normalized order is not the arithmetic fixed shift. Still,
Q=Y^2-Y^10 has TQ>0 and H supported at one time; its radix-free
compression is 85<D. This illustrates precisely the removed order
hypothesis. It supplies no all-height bound on Q or its denominator cost.

Green sign is not necessary for a positive compression. A retained
integer Q for the 17-phase source has l1 norm 102717 and
H_0=N=29965/4, with all other H coefficients zero, while TQ has
both signs. This is a counterexample to necessity, not a universal
inverse-filter construction.

## Native controls

Replacing three by the actual odd multiplier m gives the same finite
Green identity with D=2^A-m^r. Offset c multiplies the input and the
native compressed quantity. For Q=1 the replay reconstructs the complete
terminal vector, rational 19/5 vector, both 3x-1 cycles and both 5x+1
cycles. Their native compressions are respectively 1, 31, -7, -3475,
99/2 and 129/2. After stripping only the native radices, none of the
ordinary controls has magnitude below |D|. The rational 5/7 word has
gcd(r,A)=2 and is kept outside this single-coordinate theorem.

The algebra itself is not an exclusion of every affine map. Positive
3x+1, one ordinary unit-input vector and a useful strict size estimate
must enter an exclusion consumer separately. Noncoprime words, arbitrary
filter costs and ordinary unit descent remain open.
