---
name: theory/g1_tower/L12409_evaluated_residual_contact_certificate/_proof
desc: Complete evaluated residuals give exact image congruence certificates, with an ordinary integral-quotient boundary identity.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12409_evaluated_residual_contact_certificate/_proof

***

## The complete finite head

The series QF-R vanishes below N. Split its evaluation at w into S_L plus its tail. Each tail term q_j c_k w^(j+k), k>=L-j, has valuation at least v2(q_j)+j+kappa(L-j). Thus T_L bounds the omitted tail. The conditions T_L>=t and S_L=0 mod2^t imply v2((QF-R)(w))>=t. Since C=-F(w), the latter value is the negative of Q(w)C+R(w). Multiplication by 3^n changes no binary valuation and clears all denominators in the final affine image.

S_L is a rational linear form in the complete integer contact coordinates with odd denominator. Its residue modulo 2^t is therefore well-defined and one integral linear congruence after inversion of that denominator. The inequalities T_L>=t are the full coordinate divisibilities 2^max(0,t-j-kappa(L-j))|q_j. Taking these congruence preimages in the whole K retains all kernel directions and exact integer lifts.

Unlike a minimum of the separate orders k+v2(e_k), this certificate permits cancellation between different evaluated powers. It pays the extra source prefix through L explicitly.

## Equality at sufficient head length

If L>=t, integrality gives kappa(u)>=u, so T_L>=L for every Q. The terms of degree at least L in QF_<L-R have valuation at least L. Hence

```text
S_L(U) = Q(w)F_<L(w)-R(w) mod2^t.
```

Multiplication by -3^n proves the equality with the full image-value congruence preimage in the statement. In particular the method can reconstruct that preimage using only source coefficients; no ordinary seed oracle is required.

Apply [[theory/g1_tower/L12408_full_positive_image_optimization/_index|L12408's odd-saturated positive minimum]] to this complete sublattice. Its proof uses only an integer image lattice at fixed t, so the stated optimum and full content accounting apply unchanged. A rank-two fixed image of index d contains d Z^2. Any affine pair therefore has an original lift after multiplication by d. Binary content removes exactly the added v2(d); odd content also cancels. As the evaluated head grows this includes ordinary binary approximation. The equivalence is not a barrier to proving source-specific irrationality, but it alone uses no H1 information.

## Where ordinary integrality enters

Suppose C is ordinary. The coefficients of G=(C+F)/(2-3z) are dyadic rationals by its recursion. More explicitly,

```text
g_k = (3^k C + sum_(i=0..k) 3^(k-i) 2^i c_i)/2^(k+1).
```

The binary root identity makes the numerator divisible by 2^(k+1): the omitted source terms all have binary order at least k+1, and their denominators are odd. Thus g_k is both a dyadic rational and 2-adically integral, hence an ordinary integer. If C>0 and c_i>=0, the recurrence g_0=(C+c_0)/2, g_k=(3g_(k-1)+c_k)/2 proves positivity. A general two-adic C has no corresponding ordinary-integer conclusion.

For S=[QG]_<N and b=[QG]_(N-1), the contact equation gives agreement of (2-3z)S and CQ+R below degree N. The latter has degree less than N. The only remaining term in their difference is -3b z^N. Substitution of w gives

```text
I_n(U)(C)=2^N 3^(n-N+1)b.
```

The left side is an ordinary integer, so coprimality of 2 and 3 proves 3^(N-n-1)|b. If the image is positive and nonzero at a positive C, b>0. Its additional binary precision is v2(b); the full ternary price is explicit.

The ordinary hypothesis is substantive. The positive 3x+5 cycle 1,4,2, in the rational coordinate y=(x+5)/5, has C=6/5 and F=3z/(1-4z). Direct division gives G=3/[5(1-4z)], whose coefficients all have denominator 5. It satisfies the same binary root equation but not the ordinary integral-quotient conclusion. This is a rational control, not an ordinary realization of the original literal source.

## A real normalization caution

For an original prefix with a odd steps among n total steps, let y_n=x_n+1. If F(w) converges over the reals, put Lambda=C+F(w), using the ordinary initial C. Splitting the source at that prefix gives

```text
Lambda*3^a/2^n = y_n + F_local(w).
```

At a deep start y_n=2^D u followed by D odd steps, it gives

```text
Lambda*3^a/2^(n+D)=u+F_after_deep(w)/3^D.
```

The suffix mass cannot be deleted from this formula. If the first following even block has length e, its constant coefficient is 2^e-1, so F_after_deep(w)>=2^e-1 for nonnegative F. The coherent linear source has unbounded such e, and its tested stages 8,16,32 give lower bounds 31,511,131071. Finite real mass in the original coordinate is not a uniform bound on every normalized suffix.

## Verification and scope

The shared evidence checks every original contact, each tail coordinate, the evaluated head, exact equality of the two complete HNF preimages when L>=t, and independent source values. It checks the entire boundary polynomial on all basis rows for ordinary C28 and the controlled C16,C48 sources. The latter satisfy the identities and still have bounded surplus; [[theory/g1_tower/L12410_controlled_unit_source_obstruction/_index|L12410 isolates the missing literal-unit hypothesis]]. This is context, not a dependency of the identities.

The linear-source finite certificate at (57,106) rises from 62 to 210 with a larger evaluated head. It does not prove an infinite ordinary realization or an actual-H1 supplier. Signed and quinary root-line controls remain intact; the identities hold with an arbitrary odd multiplier in place of 3 and its corresponding original coordinate.
