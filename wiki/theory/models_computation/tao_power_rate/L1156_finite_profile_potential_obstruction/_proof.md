---
name: theory/models_computation/tao_power_rate/L1156_finite_profile_potential_obstruction/_proof
title: "Proof of L1156"
desc: "Three separate first-entry transitions with identical finite profiles force initial potential at least 4n-O(1)."
tags: []
sources: []
created: "2026-10-24T13:04:26Z"
updated: 2026-10-24T13:14:24Z
---

# Proof of L1156

***

The proof consumes only
[[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_index|the exact transitions and supersolution inequality of L1154]].
Put $\alpha=\log_2 3$. All standing is author-recorded.

## Indistinguishable first-entry transitions

Choose an integer

$$M>\max_{|k|\leq K}v_2(3k-1).$$

Choose a sufficiently large fixed $c$, divisible by $2^M$, and set

$$Q=3^{2c-2},\qquad h=Q/3-2^M,\qquad e=2c+1.$$

Require $Q>12\cdot2^M$ and $\epsilon2^{2c}/Q\leq1/16$.
Then $h$ is positive and odd and $1/4<h/Q<1/3$.
Let $N\to\infty$ through $N\equiv1\pmod {2^{M+1}}$.
For any integer $d$ satisfying

$$M\leq D=d+2c,\qquad
0\leq d\leq\lfloor\log_2(\epsilon3^{N-2c+2})\rfloor,$$

put $q=3^{N-2c+2}$ and

$$\bar\xi=2^D-hq.$$

Since $3^N=Qq$, the choices give

$$-\frac{3^N}{3}<\bar\xi<-\frac{3\cdot3^N}{16}. \tag{1}$$

In particular this is the centered representative, odd and prime to three.
At column $c$ and row $e$, its numerator is $2^d$.
The point is black and has top $t=e+d=D+1$.
The finite word of $c-1$ twos followed by a three has its first marked
point at exactly $(c,e)$, so each separate first entry is possible.
Its tail state has

$$N'=N-2c,\qquad \eta=1/2\pmod {3^{N'}},\qquad
\bar\eta=-(3^{N'}-1)/2. \tag{2}$$

Both the input and tail have the exact same valuation profile

$$\mathbf b_*=\bigl(v_2(3k-1)\bigr)_{|k|\leq K}. \tag{3}$$

For the input, use
$kQ-h=3^{2c-3}(3k-1)+2^M$.
This has valuation $v_2(3k-1)<M$, and neither the odd factor $q$
nor adding $2^D$ changes it.
For the tail, $N'\equiv1\pmod {2^{M+1}}$, so
$3^{N'}\equiv3\pmod {2^{M+1}}$. Consequently

$$\bar\eta+k3^{N'}=((2k-1)3^{N'}+1)/2
                 \equiv3k-1\pmod {2^M},$$

which gives (3). Also $|\bar\eta|$ is between $3^{N'}/3$ and $3^{N'}/2$
for large $N'$. By (1), its logarithmic size differs from that of the next
chosen input at level $N'$ by an absolute bounded amount.

Thus, at the same level and height, the potentials of a tail (2) and a
fresh input of type (1) differ by $O(1)$, independently of the function
$A$. This comparison switches frequency. It makes no assertion that the
fresh input is reached from the preceding one.

## Three transitions exhaust the height

Start at $N=n,H=4n$. For the first two transitions take $d$ at its
displayed maximum and replace $(N,H)$ by $(N-2c,H-e-d)$.
For the third take $d=H-e$.
The first two tops are $\alpha n+O(1)$; the remaining height is
$(4-2\alpha)n+O(1)$. Since $2\alpha<4<3\alpha$, the third depth is
positive, below its allowed cap, and has $D\geq M$ for all large $n$.
The final height is zero, and

$$d_1+d_2+d_3=4n-3e.$$

Apply (B1) at each of the three **separate** input frequencies.
Use (3) and the logarithmic size comparison to connect the intermediate
potential values, losing only $O(1)$ twice. Nonnegativity at the final
state gives

$$\Lambda(n,\xi_1,4n)\geq4n-3e-3\lambda-O(1).$$

Any uniform linear upper coefficient is therefore at least four.
A uniformly bounded correction contributes only another $O(1)$.
This excludes even coefficient $2$, without producing an actual chain
of depth $4n-O(1)$.

## Fixed additional digits

For a fixed number of binary digits, increase $M$ as needed. Since
$3^{N-1}\equiv1\pmod {2^M}$ and $D\geq M$, the above inputs and tails
all satisfy $\bar\xi\equiv-1\pmod {2^M}$.

For a fixed ternary conductor $\ell\geq1$, lower each selected $D$ by
less than $2\cdot3^{\ell-1}$ until

$$D\equiv-1\pmod {2\cdot3^{\ell-1}}.$$

All levels and depths tend to infinity, so this preserves admissibility.
The last depth is selected below the remaining height cap in the same
way; its terminal height is now bounded and nonnegative.
Euler's theorem gives $2^D\equiv1/2\pmod {3^\ell}$.
The $hq$ term is divisible by $3^\ell$, and the tails in (2) have the
same residue. Hence the added digits agree, and the total depth is still
$4n-O(1)$. The preceding comparison applies unchanged.

These arguments do not discard the common-frequency condition in the
target; they show that the specified potential class discards information
needed to enforce it. All objects are integer residue states. Sign
negation preserves the underlying blackness, so this method obstruction
does not distinguish 3x-1; it makes no positive-orbit conclusion.
