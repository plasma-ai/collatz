---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/boundary_compensation
desc: "Local unit envelopes and integer bracketing fail; noncontracting boundary reversal reduces to an exact interval whose closed-source endpoint remains open."
tags: []
sources: []
created: 2026-10-27T09:28:50Z
updated: 2026-10-27T09:28:50Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/boundary_compensation

***

Sorting actual source paths gives periodic L=min(P,Q), B=max(P,Q), with
F_i(L_i)>=L_(i+1) and F_i(B_i)<=B_(i+1). This follows because each source
endpoint maps to its own next endpoint. It does not make [L,B] invariant:
[[theory/g0_cycles/L2681_unit_local_strip_envelope/_index|L2681 gives ordinary unit escapes on both sides]].
The upper escape also defeats replacing the lower endpoint by zero.

A restricted upper bound survives at a local crossing. Suppose
Q=2^H*y, P=Q+u, y,u positive odd, and F(P)<F(Q), at unit forcing. Then
3u+1<2^H. For 0<s<=u, put 2^j=lowbit(s). Since j<H and
2^H-3s is a positive multiple of 2^j, one has 3s+lowbit(s)<=2^H.
Also lowbit(Q+s)=lowbit(s). Therefore every integral image of Q+s is at
most F(Q). This uses the unit forcing and the actual integer low bit.
It gives no lower bound and no invariant interval through noncrossing steps.
Any cyclic repair must account for the explicit escapes and exact divisions.

Integer bracketing also fails without the full source premise. For the
rational word (1,1,2,1,4,1), the unit strip has

```text
alpha=(1,2,2), H=(1,1,2), S=(17,27,21), U=(9,43,47)/59.
```

Its complete ordinary return graph is

```text
1 -> 2,   path (1,2,2,2);
11 -> 10, path (11,17,13,10);
14 -> 13, path (14,22,17,13).
```

The consecutive surviving inputs 1 and 11 have defects +1 and -1 but
there is no fixed point. Their paths are not the complementary paths of
an ordinary closed source: U is nonordinary and 1+11 differs from S_0.
The exact source two-cycle cannot be replaced by this weaker bracket.

## Noncontracting reversal and the zero defect

In [[theory/g0_cycles/L2127_boundary_residue_window/_index|L2127's boundary cylinder]],
write A=2^a, p=3^t, M=A+p, n=U_0 and G=M*U*, where U* is the rational
closed-source difference fixed by the two literal words. Then

```text
n == G/M (mod 2^(a+h+2)), -S<n<S,
U_t=(p*n-G)/A, A>p.
```

The fraction in the congruence is interpreted using the inverse of odd M.
A noncontracting reversal, n*U_t<0 and |U_t|>=|n|, is exactly

```text
n*G>0 and M*|n|<=|G|.
```

For n>0, reversal says G>pn; noncontraction strengthens it to
G-pn>=An, namely G>=Mn. The case n<0 follows by changing signs.
Thus after fixing orientation the forbidden interval is 0<n<=U*.
This is smaller than the interval 0<n<G/p arising from the stronger
orientation assertion, but its endpoint is the actual closed source.
Indeed M*n-G=-2^(a+h+1)*delta, so n=U* means delta=0. A rank which
terminates only nonzero closing defects does not address this endpoint.

The evidence makes a bounded first test by hashing actual ordinary paths
with odd starts from 3 through 10001, t from 1 through 30 and h from 0
through 10. Every path stays above one, exponent totals have the required
twist, normalized sums close, and nonzero endpoint differences are required.
At positive forcing it also imposes m^t<2^a<(m+d)^t; at negative forcing
it imposes (2^a-m^t)d>0. Constant absolute height is not removed.
The resulting match counts for 3x+1, 3x-1 and 5x+1 are 211, 313 and 227;
none reverses. These are bounded tests, not an exclusion theorem, and the
same absence in all three tests supplies no sign or multiplier separation.
The retained primitive cycle controls likewise have no even-even antecedent.

The contraction proposal remains open. Its missing input is exclusion of
the ordinary cylinder point in that interval, including delta=0, using
the same unit source. The interval identity alone does not move that input
past the original source-conditioned obstruction.
