---
name: theory/g0_cycles/L1080_affine_reconstruction_denominator_criterion/_proof
desc: "Affine reconstruction over Z[1/6] is exactly reduced-denominator divisibility; for a half sum this exposes target selection as the remaining input. Argument and scope."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T02:03:51Z
---

# theory/g0_cycles/L1080_affine_reconstruction_denominator_criterion/_proof

***

Clearing the powers of 2 and 3 in the coefficients shows that
the part of the reduced denominator of $Ax+B$ coprime to 6 divides
$q$. This proves necessity of $r\mid q$. Conversely Bezout gives
integers $A,B$ solving

$$
An+Bq=m(q/r),
$$

which proves sufficiency. If $z>1$, for sufficiently large $s$ choose
$1\le k_s\le q$ with $k_sn\equiv2^sm(q/r)\pmod q$.
Then $A=k_s/2^s>0$ and $B=z-Ax$ are dyadic, $A\to0$, and
$B\to z>1$. Thus $B>1$ is available after the target is selected.

For $S_0=F/D$, its reduced denominator is $D/g$ with
$g=\gcd(D,F)$, and the target's is $D/\gcd(D,\rho(v))$.
The latter divides the former exactly when $g\mid\rho(v)$.
Having selected $A_0,B_0$, transport them by

$$
A_{i+1}=2^{\alpha_i-v_i}A_i,\qquad
B_{i+1}=\frac{3B_i+1-A_iQ_i}{2^{v_i}}.
$$

These are precisely the formal slope and constant equations. Integer
$\alpha_i$ and $Q_i\in\mathbb Z[1/6]$ ensure that they preserve
$\mathbb Z[1/6]$. For the normalized half-sum recurrence,
$\alpha_i$ is a positive integer and $Q_i=1+2^{|h_i|}$.
Equal exponent totals give $A_t=A_0$;
the source and target value returns then give $B_t=B_0$. Necessity
follows by evaluating any such loop at phase zero.

The restricted equation is equivalent to

$$
3^j\rho(v)\equiv2^dF\pmod D.
$$

Both 2 and 3 are units modulo $D$. Their finite orders make
nonnegative exponents represent all powers, including inverses.
This congruence is therefore precisely membership in the stated
orbit, including when $F$ is noninvertible or zero. The congruence
defines the integral $c=(2^dF-3^j\rho(v))/D$. If the chosen target
exceeds one, adding multiples of the order of 3 to $j$ makes
$c$ sufficiently negative to give any fixed positive-input
nontriviality bound, without changing the congruence.

For an ordinary source of totals $(K,A)$ and target of totals $(r,b)$,
the same transport closes over $\operatorname{lcm}(K,r)$ if
$Kb=Ar$. All eligible shorter periods in
[[theory/g0_cycles/L1074_formal_affine_period_constraint/_index|L1074]]
must therefore be considered, not just a half period.

For an integral source sum $S_0$, however, $F\equiv0\pmod D$.
Its unit orbit is the singleton zero, and the criterion becomes
$D\mid\rho(v)$. A compatible literal target is already a shorter
integer cycle. The coefficient transport neither selects that word
nor supplies its existence. This leaves an integer-conditioned
selection rule open; it is not an impossibility theorem for one.
