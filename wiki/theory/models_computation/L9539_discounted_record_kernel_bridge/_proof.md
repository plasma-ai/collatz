---
name: theory/models_computation/L9539_discounted_record_kernel_bridge/_proof
desc: "Author-recorded proof of L9539, including its hypotheses, exact scope and limitations."
tags: []
sources: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T03:33:10Z
---

# theory/models_computation/L9539_discounted_record_kernel_bridge/_proof

***

**Verification record.** Author-recorded proof, tier 0; no independent examination or formal verification.

## Proof and sufficient certificate

Each path has distinct values, and a given start $x$ has at most one
path to the endpoint before its first hit. There are at most $y$ starts,
so the sum is finite and at most $\zeta(s)$. For an unbounded orbit,
repetition is impossible. Its one fixed original start $x_0$ contributes
$\beta^{\tau_i}/x_0^s$ to every record kernel. The assumed bound implies

$$t\log_2R_i\le\tau_i\log_2(1/\beta)+\log_2(Cx_0^s).$$

Divide by the record time and take the limit superior.
This is precisely where one positive integer orbit is used; a changing
CRT representative or a density estimate supplies no such summand.

On the finite inverse tree below $y$, a sufficient supersolution is

$$V_y(z)\ge z^{-s}+\beta\sum_{T(u)=z,\ 0<u<y}V_y(u),
\qquad V_y(y)\le C y^{-t}.$$

Backward induction on this tree bounds its path sum. No such uniform
supersolution is constructed here. To match a depth bound
$D(y)\le A\log_2 y$, one needs $\log_2(1/\beta)/t<1/A$.

## Exact obstructions to local proposals

The same-exponent bound $K_{\beta,s}(y)\le Cy^{-s}$ fails whenever
$\beta(3/2)^s>1$: the all-odd path from $2^h-1$ to $3^h-1$ contributes
a ratio growing like $[\beta(3/2)^s]^h$. This does not refute a
two-exponent bound with $0<t<s$.

A local positive weight $V_y(z)=A_yz^{-t}f(z\bmod M)$ cannot satisfy
the supersolution inequalities if $\beta(3/2)^t>1$. Set
$z=3Mh-1$, $u=2Mh-1$; the native odd inverse edge has the same residue
at both ends and forces $1\ge\beta(z/u)^t$, which fails for large $h$.

Multiplying by $a^{v_3(z+1)}$ requires $a\ge\beta(3/2)^t>1$ on this
odd-chain test, but fails on a native reset. For odd $B$ put
$z=(5\cdot3^B-1)/2$, $u=2z$, $v=(3z+1)/2$, $y=(9z+5)/4$.
Then $u\to z\to v\to y$ is a literal path with all earlier values below
$y$, while $v_3(z+1)=0$, $v_3(u+1)=B$. The inverse-even inequality has
ratio $\beta2^{-t}a^B$ times a bounded positive residue factor and fails.
For $B=3$ the path is $134,67,101,152$.

The [local evidence](evidence/_index.md) checks the finite kernel tests,
these reset paths, and the native cycle controls. Uniform global decay
remains open; neither local failure settles it.
