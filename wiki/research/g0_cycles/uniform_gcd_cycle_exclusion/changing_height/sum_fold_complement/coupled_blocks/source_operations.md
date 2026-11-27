---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/source_operations
desc: "Full-conductor cut and exchange interfaces, an augmented sum-residue repair, and exact height-37 return constraints."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/source_operations

***

[[theory/g0_cycles/L2012_closed_twisted_loop_surgery/_index|The surgery theorem]]
gives the complete identities for the same ordinary source.
The following constraints identify what a source-structure theorem
would still need to supply.

## Simultaneous exceptional changes

For words of the same $(t,a)$ let
$s_i=\sum_{j<i}(\alpha'_j-\alpha_j)$ and let
$\chi_i,\chi'_i$ be their prefix reversal signs. Then

$$
\begin{aligned}
\Delta\rho&=\sum_i(2^{s_i}-1)3^{t-1-i}2^{E_i},\\
\Delta\rho_s&=\sum_i(\chi'_i2^{s_i}-\chi_i)3^{t-1-i}2^{E_i}.
\end{aligned}                                             \tag{1}
$$

These identities include every cross term. For an integral original
at forcing one, its changed source is integral precisely when
$N_D\mid\Delta\rho$ and $N_M\mid\Delta\rho_s$.
The identities do not supply such a change or a decrease of rank.
The two moduli must not be replaced by tests at finitely many
chosen primes.

The exact height-37 parameters are those of
[[theory/g0_cycles/L2011_sum_grid_block_obstruction/_index|the sum-grid theorem]].
Number mechanical reversal sites from one. Add $x$ divisions at
site $j_1$ and $37-x$ at site $j_2$. All five triples

$$
(135,171,7),\ (207,288,29),\ (213,288,25),\
(33,300,21),\ (72,221,2)
$$

have zero twisted affine return translation modulo each of
17, 97 and 113. Thus those three local repairs can coexist.
Their translations at 577 are respectively
$259,275,254,231,205$, and at 593 are
$295,582,259,562,454$. Every one fails those further factors.
All multipliers equal one at the tested primes, so a nonzero
translation is a genuine obstruction to closure.
The evidence uses a Euclidean mechanical-word product and checks
it against all direct binary mechanical words of length below 30.
Passing the first three primes is not a full-conductor result.

The full obstruction is stronger and does not rely on finding a
prime: reversal-only changes fall under L2008, and every
redistribution onto normal positions on the same mechanical skeleton
falls under L2011.

## Returning the sum residue

For a forcing-one source write
$\delta_D=\operatorname{den}(z)$ and
$\delta_M=\operatorname{den}(w)$.
Odd reversal parity forces some $0<w<1/3$, so $\delta_M>3$:
its numerator is odd and its denominator is prime to three.
In the globally least nontrivial-period setting with $H\ge21$,
also $\delta_D>1$. Otherwise $z$ is an ordinary half-period source,
and cannot be the trivial fixed point because a reversal exponent
exceeds $H$.

Suppose an even twisted return $P$ also returns $z$ modulo one.
The reduced denominator gives $\delta_D\mid D_P$.
For a retained odd return $J$,

$$
D_{PJ}=2^{a_J}D_P+3^{t_P}D_J
$$

then gives $\delta_D\mid D_J$. The unchanged $w$ similarly gives
$\delta_M\mid M_J$. This retains both nontrivial gcd guards.
Same-$w$ endpoints return $z$ modulo one exactly when
$(B+1)\mid l_1-l_0$, since their sum difference is
$2(l_1-l_0)/(B+1)$.

This condition still does not imply the required
$D_J\mid l_1-l_0$. A concrete general-forcing control uses
$P=(4)$ and $Q=(4,1,2,1,6)$, reversed at the first letter of $Q$.
Both twisted maps fix $-1/13$. At $H=2$, the primitive $P^5Q$
source has minimum clearing forcing $44667506351$ and actual sum
denominator five. Delete the first four $P$ loops. Both coordinates
return to the same twisted value and sum residue, but

$$
l_4-l_0=-1357274880,\qquad D_J=261415.
$$

The old and new sum gcds with $B+1$ are both five, while the new
scaled sum has denominator $52283$. Its difference denominator
is one. This is a control for the proposed implication, not a
forcing-one residual witness.

## Return lengths at odd height

If $H$ is odd, $\operatorname{ord}_{\delta_M}(2)$ is odd because
$\delta_M\mid2^H-1$.
For an even closed loop of length $q$ and total $b$, and an odd
closed loop of length $t$ and total $a$, at the same reduced $w$,

$$
3^q=2^b,\qquad 3^t=-2^a\pmod{\delta_M}.
$$

With $g=\gcd(q,t)$, elimination gives
$2^{(bt-aq)/g}=(-1)^{q/g}$.
An odd-order subgroup does not contain $-1$, so $q/g$ is even:
$v_2(q)>v_2(t)$. Two odd closed loops similarly have equal
two-adic valuations of their lengths. Thus low-height nonunit-forcing
controls with a one-letter normal loop do not supply the needed
forcing-one odd-height subloops.

At the exact height-37 parameters,

$$
g_D=1777\cdot25781083,\qquad g_M=616318177\text{ is prime}.
$$

The exact prime-order data are:

| Prime $p$ | $\operatorname{ord}_p(2)$ | $\operatorname{ord}_p(3)$ | Least $q$ with $3^q\in\langle2\rangle$ | $a_0$ with $3^q=2^{a_0}$ |
| --- | ---: | ---: | ---: | ---: |
| 1777 | 74 | 888 | 12 | 29 |
| 25781083 | 74 | 8593694 | 116131 | 49 |
| 616318177 | 37 | 308159088 | 8328624 | 3 |

Thus forcing-one difference integrality would give
$\delta_M=616318177$. Odd returns have length of two-adic valuation
three; even returns have length divisible by 8328624.
If an even return also preserves the sum residue, its length is
divisible by 308159088 when $\delta_D=1777$, and by
35786823048528 when $\delta_D$ contains 25781083.
These values follow by combining the displayed exponent congruences;
the evidence checks each prime order and the compatibility moduli.
Both possible nontrivial sum-denominator choices are retained.

These are necessary conditions. No theorem here produces a proper
return to that augmented state, much less the additional complete
cut divisibility. A simple twisted cycle remains a possible hard
instance for a deletion-based strategy.
