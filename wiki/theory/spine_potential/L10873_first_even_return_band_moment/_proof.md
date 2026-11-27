---
name: theory/spine_potential/L10873_first_even_return_band_moment/_proof
desc: "Author argument for L10873 at its stated scope."
tags: []
sources: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10873_first_even_return_band_moment/_proof

***

Write n=E+1, v=v_3(n), l=v_2(n+1)-1, alpha=log_2(3),
A=(3/2)^(7/4), a=(3/2)^(1/2). The n are odd integers in a dyadic
interval of length 2^H. Each (v,l) cell is contained in one CRT class
modulo 3^v 2^(l+1), so contains at most
2^H/(3^v 2^(l+1))+1 points. Only v<=(H+1)/alpha and l<=H occur.

The return integrand is

```text
A^v n^(-3/2) [3^l/2^(l+1)]^(1/4)
                  [3^l(n+1)/2^(l+1)]^(1/4)
 <=C 2^(-5H/4) A^v a^l.
```

The main counting term sums to C2^(-H/4), since A/3<1 and a/2<1.
The +1 lattice terms are at most
C2^(-5H/4)A^((H+1)/alpha)a^H=C'2^(-delta_* H), where

```text
delta_*=7/(4alpha)-alpha/2>1/4.
```

Indeed alpha<8/5, from 3^5<2^8, and
2(8/5)^2+8/5<7. This bounds the complete first return without a new
source distribution at its endpoint.

For I_H itself, the lower bound uses A^v>=1 and the 2^(H-1) even
sources. Its upper bound follows by summing the v-cells with at most
2^H/3^v+1 points and integrand C2^(-5H/4)A^v. The main part has
the stated order; the lattice part decays faster because A<3.

This calculation applies to the fixed initial law sigma. It is not an
induction on the correlated transported laws P^g sigma.

**Verification record.** Complete author argument, tier 0. Exact cell counts
on B_4,B_8,B_12 test the CRT bookkeeping; the infinite estimate follows
from the displayed summations.
