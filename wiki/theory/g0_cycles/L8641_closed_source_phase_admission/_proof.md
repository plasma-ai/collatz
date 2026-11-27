---
name: theory/g0_cycles/L8641_closed_source_phase_admission/_proof
desc: "Ordinary source phases exclude a continuing-loss family and impose an exact ternary cover on another crossing family."
created: 2026-10-29T15:50:00Z
updated: 2026-10-29T16:26:10Z
---

# theory/g0_cycles/L8641_closed_source_phase_admission/_proof

***

## Ordinary phase admission

The phase transitions are $B\xrightarrow1 O_1\xrightarrow1 O_2$,
$B,O_1,O_2\xrightarrow2 T$ and $T\xrightarrow2 B$.
A value at $T$ has an ordinary exponent-two predecessor, hence is 1
modulo 3. A value at $B$ has two such predecessors, giving1 modulo 9.
Applying one or two exponent-one rows to that residue gives respectively
2 modulo 27 and 44 modulo 81. These are necessary conditions on every
ordinary closed source; the past is part of the same source.

For $h=(73,101,143,103)$ and $r=(2,3,4,1)$, each phase residue says
$3^{r_p}\mid17X+h_p$. Therefore

$$U=2^d(17X+h_p)-(17Y+h_q)$$

is divisible by $3^{\min(r_p,r_q)}$. Conversely this divisibility is the
compatibility condition for the two stated phase congruences at an
integral pair state, since two and 17 are units at three. It is not
sufficient for an infinite past or for closed-source admission.

## Complete exclusion of the continuing-loss seed

The inverse carry row for incoming exponents $a,b$ is

$$d_-=d-a+b,\qquad L_-=(2^bL-1+2^{d_-})/3.$$

For $d=24m+8$, $Q=2^d$, $L=(5Q-73)/17$ at phases $(O_1,B)$,
the unique incoming phase edges have $(a,b)=(1,2)$ and preceding
phases $(B,T)$. They give

$$d_-=d+1,\qquad L_-=(18Q-103)/17.$$

The next incoming exponents must both be two. Since $d$ is even,
$L_-\equiv1\pmod3$ and $2^{d+1}\equiv2\pmod3$, and its required
inverse numerator $4L_--1+2^{d+1}$ is 2 modulo 3. Thus no second
ordinary predecessor exists. This excludes the entire
[[theory/g0_cycles/L8637_continuing_paired_fuel_packets/_index|continuing-loss family]]
from a closed paired source. Any proposed source history containing one
of these seeds is therefore excluded. The retained open finite paths
remain valid in their own scope. Excluding a later state with a different
past would require checking that past as well.

Equivalently the seed has $U=96Q$, of ternary valuation one, whereas
its phases require valuation at least two.

## The second crossing family

Let $e=24m+3$, $Q=2^e$, $L=(3Q-143)/17$, phases $(B,B)$.
Its shifted carry is $U_0=70(Q+1)$. One inverse common two is forced,
to $(T,T)$. At the next inverse common two, the phases $p,q$ are
in $\{B,O_1,O_2\}$. Set $\kappa=(210,126,0)$ on those incoming
two edges. Direct substitution gives

$$U_2=\frac{(1120-3\kappa_p)Q+1120+3\kappa_q}{9}.$$

The compulsory phase price is $3^R\mid U_2$, where
$R=\min(r_p,r_q)$. It yields the complete necessary table:

| p | q | R | m class |
|---|---|---|---|
| B | B | 2 | 0 mod 9 |
| B | O1 | 2 | 2 mod 9 |
| B | O2 | 2 | 5 mod 9 |
| O1 | B | 2 | 2 mod 9 |
| O1 | O1 | 3 | 4 mod 27 |
| O1 | O2 | 3 | 7 mod 27 |
| O2 | B | 2 | 5 mod 9 |
| O2 | O1 | 3 | 7 mod 27 |
| O2 | O2 | 4 | 10 mod 81 |

Indeed $v_3(2^{24}-1)=2$, so $2^{24}$ has exact order $3^R$
modulo $3^{R+2}$. The coefficient of $Q$ in each numerator is a unit
at three. Exact modular substitution gives the unique class shown.
The union occupies 34 of 81 classes; its complement of 47 cannot have the
required ordinary source past. No density inference is involved.

The evidence rebuilds the nine rows and all 47 complementary classes.
It also exhausts the inverse component of the
[[theory/g0_cycles/L8632_seeded_small_carry_restart/_index|ordinary restart witness]]
at $m=2$:28 states,27 edges, maximum depth6, debts50 through 52, no zero
boundary. The analogous40 explicitly listed parameters are finite tests,
not an all-parameter exclusion. A capped component never counts as complete.
