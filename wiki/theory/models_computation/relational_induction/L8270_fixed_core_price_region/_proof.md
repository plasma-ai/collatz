---
name: theory/models_computation/relational_induction/L8270_fixed_core_price_region/_proof
desc: "A fixed incoming native core admits exactly sixteen inverse OOE copies and has an exact finite region of original-price validity."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/models_computation/relational_induction/L8270_fixed_core_price_region/_proof

***

Use the full W,r,t,n,k and native conventions of
[[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_index|L8261]].
The exact incoming word is

    G=OOOOEOOEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOOEOEOOEOOEEEE.

Its length is 74 and it has 47 odd letters; write A_G=3^47 and
D_G=2^74. This word is retained literally in the evidence.

## Fixed ternary reserve

Every W ends with B^7 P, whose odd count is 262. Modulo 3^81
its endpoint k therefore has the fixed residue C_tail/D_tail,
regardless of the earlier native input. Direct integer substitution gives

    v3(D_G*(2k+1)-C_G+5*A_G)=79.

Only the fixed residue modulo 3^80 is needed for that valuation;
the modulus 3^81 supplies an extra digit. Thus z0 is integral and
v3(z0+5)=79-47=32 for every full native original.

The inverse of OOE is x -> (8/9)(x+5)-5. Hence
m_j=(8/9)^j(z0+5)-5 is integral precisely through j=16;
the next step consumes two unavailable ternary factors. Positivity
follows below. Endpoint integrality makes every word (OOE)^j G
native. On the complementary guard, direct composition verifies

    2k+1 --O^(s+1) EE--> 9u+2 <--O^s EO-- k,
    4u=3^(s-1)w-1.

## Exact original-price region

Let (A_W,C_W,D_W) be W's affine data and lambda=A_W/D_W.
Expanding m_16 gives m_16=alpha*n+beta, where

    alpha=3^(7r+252t-69)/2^(11r+399t-104),
    beta=(8/9)^16*((D_G*(2*C_W+D_W)-C_G*D_W)/(A_G*D_W)+5)-5.

Both alpha and beta strictly increase with r,t. For beta, use the
explicit carry formula of
[[theory/models_computation/relational_induction/L8262_first_mixed_terminal_price/_proof|L8262]]:
with rho=3^7/2^11, beta0=3^252/2^399 and
xi=(70*3^35-17*2^57)/(3^36-2^57)>17, one has

    C_W/D_W=(3^10/2^19)*beta0^t*
              [(47/3)*rho^r+(8/9)*(xi-17)]
             +(57317-6561*xi)/65536.

This is increasing, and the coefficient of C_W/D_W in beta is
positive. A single exact comparison at r=37,t=1 gives beta>0
there, hence everywhere. Therefore m_16>0 and m_j>=m_16>0
for every j<=16.

The ratios of successive alpha values are rho>1 and beta0>1.
Exact integer comparison at each boundary yields alpha<1 exactly for

| t | r |
| --- | --- |
| 1 | 37,...,52 |
| 2 | 37,...,47 |
| 3 | 37,...,43 |
| 4 | 37,...,39 |

At t=5,r=37 it already exceeds one, as at the next r in each row;
monotonicity covers the infinite complement. Equality is impossible
since the displayed positive powers of 2 and 3 cannot coincide.
For every pair in the table, exact rational calculation gives

    beta/(1-alpha)<2^(11r)<n.

The last native bound comes from L8262. It proves m_16<n
throughout the table, for every original lift. Outside the table,
alpha>1 and beta>0 imply every m_j>=m_16>n. The exact finite
comparisons are rerun from the displayed words and constants; their
reduction to finitely many pairs is the monotonicity argument above.

Together with L8261's other departure guard, this covers every
k=3 modulo 4 in the table. It does not cover other k residues or the
unbounded complement in r,t. Different incoming words and unbounded
macros remain possible there, including the distinct escape clause in
[[theory/models_computation/relational_induction/L8267_unbounded_escape_clause/_index|L8267]].
