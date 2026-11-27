---
name: theory/g2_divergence/L4760_weighted_cut_lattice/_proof
title: "Proof of the weighted cut lattice and saturation"
desc: "The gcd of all two-row minors gives the covolume; equal-index containment and exact gcd removal classify the normalized pairs."
tags: []
sources: []
created: 2026-10-27T14:50:51Z
updated: 2026-10-27T14:50:51Z
---

# Proof of the weighted cut lattice and saturation

***

The weights below define a different metric from the unweighted endpoint-coordinate norm. Fix one
nonempty actual finite word w, all cuts integral, and N=T_m. Keep fixed
integers lambda,c,P,gamma, with lambda,c positive and
lambda*z0=c*P-gamma. For every cut i put

```text
D_i=lambda*E_i-gamma*3^O_i,
R_i=(A_i,B_i)=2^(N-T_i)*(c*3^O_i,D_i), i=0,...,m.
```

The same original P remains in every row:

```text
A_i*P+B_i=lambda*2^N*y_i.                    (4)
```

The weights 2^(N-T_i) are explicit and are not called bounded. Let L_w be
their integer row lattice and d_min the minimum departure depth in w. Then

```text
covolume(L_w)=c*lambda*2^(N+d_min),
gcd_i A_i=c.                                (5)
```

**Proof.** With E_ij the intervening carry,

```text
det(R_i,R_j)=c*lambda*2^N * 2^(N-T_j)*3^O_i*E_ij.
```

The normalized first adjacent minor is 2^(N-1), so the gcd of normalized
minors has no odd factor. Each has valuation N-T_j+d_i>=d_min because
v2(E_ij)=d_i. Taking j=m and a minimum-depth departure i realizes
valuation d_min. Their gcd is 2^d_min. The gcd of rank-two minors equals
the lattice covolume. The first and last A coordinates establish its
coefficient projection gcd c. The evidence also computes the index by an
independent Hermite reduction.

If the terminal depth is at least d_min, containment from (4) and equal
indices give

```text
L_w={(A,B): A in cZ,
             A*P+B=0 mod (lambda*2^(N+d_min))}.         (6)
```

If all departures have depth three and terminal depth is two, (5) still
holds but the evident common modulus is one factor two smaller; (6) must
not be used in that case.

Equation (6) identifies what an unmarked lattice loses: it retains the
original power residue but forgets the ordering of the generators. Any
argument needing that ordering must keep the marked rows or nested cut
lattices; covolume alone cannot recover it.

## Primitive pairs and their exact precision

Use the equality case (6), including its terminal-depth hypothesis. Write

```text
M=N+d_min+v2(lambda),       s=v2(c),
L={(A,B): c divides A, A*P+B=0 mod lambda*2^(N+d_min)}.
```

Here P is one fixed odd ordinary integer. If an element of L is divided by
its full ordinary gcd, and r is that gcd's dyadic valuation, its forced
precision is nu=M-r. For nu>0 the primitive coordinates A0,B0 are odd.
Since c divides the old A, necessarily r>=s and nu<=M-s.

Conversely, take any primitive odd A0,B0 with
A0*P+B0=0 modulo 2^nu, where 1<=nu<=M-s. Let c_odd and lambda_odd denote
the odd parts. Multiplication by

```text
c_odd*lambda_odd*2^(M-nu)
```

places (A0,B0) in L, and removal of the full gcd returns the same primitive
pair with the same forced precision nu. Thus the set of eligible normalized
pairs is exactly the union of these smaller-precision congruence lattices.
For the Z family the odd clearing factor can be 77 and M=N+3 once a depth
two departure has occurred. The all-three/terminal-two exception to (6) is
not silently included.

This classification charges the lost precision. In particular, for a moving
periodic coefficient the v2(C) part reduces the maximum usable normalized
precision. It does not turn an arbitrarily large representation coefficient
into an additional congruence. Marked order can still impose a property of
the original power's word; it supplies no additional eligible linear pair
outside this union.

An exact index-two update follows this union while keeping the same P.
For a basis u,v of L_m(P), keep the exact quotients
(u_A*P+u_B)/2^m and (v_A*P+v_B)/2^m. Their parities specify the kernel at
precision m+1: double the basis vector with odd quotient, or subtract the
two odd-quotient vectors and double one of them. Gauss reduction then gives
the shortest vector in any fixed weighted Euclidean norm. All evaluation
quotients and Gram entries update exactly. This removes repeated products
of growing coefficients by P from the computation.

## Verification and controls

This proves [[theory/g2_divergence/L4760_weighted_cut_lattice/_index|L4760]]. The weights and representation
coefficients are not bounded independently of the word. The rank is two;
the number of marked generators grows with word length. Once unmarked,
the lattice remembers the original residue but not the order of its cuts.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/evidence/_index|exact evidence]] compares the minor gcd and
Hermite index on every nonempty word of length at most seven, reconstructs
the weighted combinations at three fixed original powers and six literal
periodic boundaries, and tests 7,569 primitive lifts in 120 mixed words.
Four of the six boundaries have no accepted future block and yield no
rank-two future certificate. They are not included in this nonempty-word
statement. The minus cycle and a literal quinary prefix satisfy their
versions of the algebra without an orbit exclusion. A power theorem
needs the extra hypotheses described in the open product-saving route.
