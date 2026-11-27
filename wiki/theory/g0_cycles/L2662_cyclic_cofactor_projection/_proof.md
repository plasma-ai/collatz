---
name: theory/g0_cycles/L2662_cyclic_cofactor_projection/_proof
desc: "The cyclic inverse selects one rational word, preserves its valuations, and exposes the exact residual required for an integer repair."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2662_cyclic_cofactor_projection/_proof

***

Solving `J_(i+1)=m*J_i+b*Q_i` once around the cycle gives

```text
D*J_0=b*sum_i m^(K-1-i)*Q_i.
```

Since D is nonzero, this determines a unique J and hence proves L is
invertible over Q. Each cyclically shifted expression has positive weights;
therefore b/D>0 makes J positive whenever Q is positive.

Take Q_i=2^q_i and h_i=q_i-q_0. The adjacent differences define positive
letters `v_i=q_(i+1)-q_i`, with last letter A+q_0-q_(K-1). Put
`y_i=J_i/Q_i`. Dividing the recurrence gives the literal rational rows

```text
m*y_i+b=2^v_i*y_(i+1).
```

At every cyclic start, the carry of v is odd: its first term is odd and
all later prefixes are positive. Both b and D are odd too. Thus each y_i
has rational two-adic valuation zero, and nu_2(J_i)=q_i. The second
application of T has exactly the same Q and hence the same unique solution.
This proves idempotence even when J has an odd denominator.

## Exact integral custody

The zeroth rational state is b*R/D, where
`R=sum_i m^(K-1-i)*2^h_i`. It is an integer exactly when E divides R.
In that case the recurrence makes every following state dyadic, while
its cyclic-carry expression has odd denominator dividing D. Therefore
every state is an integer, and the positive letters make it odd.

Conversely, if J is dyadic, every y_i=J_i/2^q_i is dyadic. Its odd
denominator expression makes it an integer. Hence dyadic cofactor custody,
integer target states and the full residual congruence are
equivalent for this supplied positive word. The condition is at the whole
modulus E, with all its prime powers; it is not a collection of independently
chosen mode solutions.

## One-phase change

For K>=2, altering h_i by z changes the unnormalized carry to

```text
R+c_i*(2^z-1),        c_i=m^(K-1-i)*2^h_i.
```

Since gcd(m,E)=gcd(2,E)=1, c_i is a unit modulo E. Admission is precisely
`2^z=1-R*c_i^(-1) modulo E`. For negative z this equality is in the
same quotient with two inverted. If phase zero changes, subtract its new
height from the entire profile; the carry is multiplied by a unit and the
same congruence decides admission.

Only the two adjacent letters change. Define h_(-1)=h_(K-1)-A and h_K=A
before the change. Their positivity is exactly

```text
h_(i-1)+1-h_i <= z <= h_(i+1)-1-h_i.
```

All other positive letters stay fixed. For K=1, changing the sole height is
a common normalization, the letter remains A and there is no nontrivial
profile repair. The residue formula still expresses its unchanged admission.
No conclusion about a power occurring in the displayed interval is drawn.

## Positive unit forcing

Assume additionally that H is dyadic, b=1, D>0 and LH is positive.
Write H_i=n_i Q_i with positive odd integers n_i. Since
nu_2(H_(i+1))>nu_2(H_i), including the wrapped last row,

```text
(LH)_i/Q_i = 2^(q_(i+1)-q_i)*n_(i+1)-m*n_i
```

is a positive odd integer, hence at least one. Consequently LH-Q is
coordinatewise nonnegative. The inverse L^(-1) has strictly positive
entries when D>0, as its cyclic carry formulas show. Therefore

```text
H-T(H)=L^(-1)(LH-Q) >= 0,
```

strictly in every coordinate if one forcing row differs. This upper bound
also bounds the rational projected states by the odd parts of H. It neither
clears their odd denominators nor guarantees a smaller original primitive
rank. Those are separate obligations in the source-selection application.
