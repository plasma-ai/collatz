---
name: theory/g0_cycles/L2947_forcing_uniform_complementary_supplier/_refutation
desc: "All 28 complementary compositions miss the full source admission residue; freeing one old exit supplies an exact repair."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2947_forcing_uniform_complementary_supplier/_refutation

***

Take the primitive binary word

    e=(1,2,1,2,2,1,2,2,2), K=9, A=15, D=13085.

Define rho_e=sum_i 3^(K-1-i)2^(sum_(j<i)e_j), and let rho_i be
the corresponding cofactors after cyclic rotation. Then G=gcd(D,rho_e)=5.
With b=D/G=2617, the states x_i=rho_i/G are

    x=(10339,16817,13267,21209,16561,13075,20921,16345,12913).

Every entry is positive and odd, and direct substitution checks
`3x_i+2617=2^e_i x_(i+1)` at all nine rows, including the wrap.
The exact minimum and maximum are 10339 and 21209. The evidence
reconstructs these states from the displayed word before checking them.

Only the old-one positions 0,2,5 are free in a complementary target.
Starting with all nine target letters equal to one leaves six extra
units to distribute over these three positions. Thus there are
`binom(8,2)=28` targets. At forcing2617 a target is integral if and only
if G=5 divides its cofactor. Exhausting these three-part weak
compositions gives the exact residue histogram

| Cofactor modulo 5 | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Number of targets | 0 | 10 | 4 | 8 | 6 |

Consequently no complementary target is admitted. This is a counterexample
to the quantified statement. Its nonliteral V and J_V from the binary
shadow construction are both positive integral; those properties cannot
replace literal target admission. The source has isolated ones, within an
already excluded ordinary-source shape. This use concerns failure of the
constructor at changed forcing and claims no additional ordinary coverage.

A tested repair frees one old-two position as well. Freeing site 1, 6 or 8
produces nine admitted targets apiece; freeing site 3, 4 or 7 produces
none. For example

    f=(1,2,4,1,1,3,1,1,1),
    y=(32051,49385,37693,7231,12155,19541,7655,12791,20495)

satisfies every `3y_i+2617=2^f_i y_(i+1)` and decreases primitive rank
from (6,6) to (6,3). This repair does not rescue the refuted universal
statement. Its extension to an arbitrary ordinary source remains unproved.
