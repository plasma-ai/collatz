---
name: theory/g0_cycles/L2642_complete_window_extension/_proof
desc: "Every bounded proper-window closing candidate has a finite all-phase height cap and an exact integer interval extension preserving period-first rank. Proof and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:26:00Z
---

# theory/g0_cycles/L2642_complete_window_extension/_proof

***

## A height cap that retains every proper-period target

Fix a prefix P of t-1 source exponents, 2<=t<K, with S=sum(P) and
S_i=sum_(j<i)P_j.
Let r=rho_(P,k)(m); this carry is independent of the final letter k.
For Delta_k=2^(S+k)-m^t, its rational closing anchor and all phases are

```text
y_0(k)=b*r/Delta_k,
y_(i+1)(k)=(m*y_i(k)+b)/2^P_i.
```

All rotated carries are positive; since Delta_k has the sign of b,
the complete rational phase vector is positive. Any integer target
has y_0>=1 and k>=1, so it belongs to the finite range

```text
b>0: 0<Delta_k<=b*r;
b<0: b*r<=Delta_k<0.
```

The anchor strictly decreases with k for b>0 and strictly increases
for b<0. Every other phase is a strictly increasing affine function
of the anchor, with positive slope m^i/2^S_i. Thus the entire phase
vector is bounded above by the vector at the smallest allowed k for
b>0, or at the largest allowed k for b<0. Empty ranges contribute
nothing. Let B_* be the maximum of all these extremal rational phases
over all source phases and proper windows, together with the source
maximum M. Then B=floor(B_*) is a finite integer cap for every integer
target in the family. B>=M, and no assumption target_max<=M occurs.

## Propagating one common integer parameter

[[theory/g0_cycles/L2639_coupled_window_interval/_index|The common
inverse-word parameter]] gives, at every phase of this prefix,

```text
Y_i=X_i-c_i*q, c_i=2^(S+1-S_i)*m^i, q integer,
I_t(B)=[L_t,U_t],
L_t=max_i ceil((X_i-B)/c_i), U_t=min_i floor((X_i-1)/c_i).
```

Append one actual source exponent e and its next source state X_t.
The initial coefficient is multiplied by 2^e, so the old and new
integer parameters obey q_t=2^e*q_(t+1). The new final coefficient
is 2*m^t. Therefore the exact recurrence, starting at
I_1(B)=[ceil((X_0-B)/2),floor((X_0-1)/2)], is

```text
L_(t+1)=max(ceil(L_t/2^e), ceil((X_t-B)/(2*m^t))),
U_(t+1)=min(floor(U_t/2^e), floor((X_t-1)/(2*m^t))).
```

This retains the inverse residue and all endpoint inequalities at
once. It may thin or extinguish nonzero parameters; it does not
preserve interval cardinality or provide a closing target. Zero
remains because B>=M and the actual source prefix is retained.

## Exact closing identity and remaining input

Let e now denote the actual source exponent after the chosen prefix,
so its next state is X_t. Composing the actual source rows gives

```text
2^(S+e)*X_t=m^t*X_0+b*r,
2^S*(2^k*X_0-2^e*X_t)=Delta_k*X_0-b*r.
```

Since Delta_k is odd, its full divisibility condition is equivalent to
Delta_k | (2^e*X_t-2^k*X_0). It is also equivalent to Delta_k|b*r,
which makes the closing anchor integral. The odd multiplier and odd
forcing then give every odd integer phase and every exact valuation;
the sign range ensures positivity. Equivalently the final row is

```text
2^k=(m*X_(t-1)+b-2*m^t*q)/(X_0-2^(S+1)*q).
```

A nonfixed target has primitive period at most t<K and lowers original
rank even if its maximum exceeds M. The construction therefore keeps
negative q. No statement here forces one successful nonfixed k: the
source-dependent extension law remains a necessary filter. The
[[research/g0_cycles/trace_integrality/source_arithmetic/finite_tests|complete
control tests]] include seventeen nonfixed returns from the period-18
source, one above M, as well as the 233/499 and 191/277 nonreturns.
The latter show why a generic statement about integer intervals and
size cannot supply an ordinary-specific closing law.
