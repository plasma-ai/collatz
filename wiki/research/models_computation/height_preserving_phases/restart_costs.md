---
name: research/models_computation/height_preserving_phases/restart_costs
desc: "A common-frequency restart gives unbounded dyadic depth at fixed positive probability, refuting constant local payment."
tags: []
sources: []
created: 2026-10-24T21:00:00Z
updated: 2026-10-24T21:00:00Z
---

# research/models_computation/height_preserving_phases/restart_costs

[[research/models_computation/height_preserving_phases/_index|..]]

***

Use the positive kernel's notation $q_j=3^{n-m(j-1)}$ and let
$\rho_j$ be the centered representative of $\xi2^{1-H_j}$ modulo
$q_j$. A phase is quiet when $|\rho_j|\leq\epsilon q_j$.

## What local divisibility proves

Consecutive residues obey
$\rho_j\equiv2^{B_{j+1}}\rho_{j+1}\pmod{q_{j+1}}$.
If both are quiet, $B_{j+1}\leq9m/4$, and
$\epsilon(3^m+2^{9m/4})<1$, the absolute difference is strictly
less than $q_{j+1}$. Hence

$$
\rho_j=2^{B_{j+1}}\rho_{j+1}
$$

over the integers. The residues are nonzero for a primitive frequency,
so a quiet run consumes exactly $B_{j+1}$ bits of dyadic valuation
at each transition. This does not bound the valuations created at
the intervening nonquiet transitions.

## A single frequency with an arbitrarily deep restart

Fix $m=8$, $h=16$ and any multiple $n\geq64$ of eight. Put

$$
q=3^n,\quad q'=3^{n-8},\quad
D=\lfloor\tfrac12\log_2q'\rfloor,\quad k=1641,
$$

$$
r=2^{h+D}+kq',\qquad \xi=2^{h-1}r\pmod q. \tag{1}
$$

The frequency is primitive. Since $k$ is odd, $v_2(r)=0$.
Moreover $1/5<r/q<3/10$: $k/3^8$ lies between those numbers and
the additional term is at most $2^{16}/(3^8\sqrt{q'})\leq2^{16}/3^{36}$.
Thus $r$ is the centered first residue and is bounded away from zero
as a fraction of the conductor.

On the event $B_1=B_2=h$, the next centered residue is exactly $2^D$.
The original event probability is
$p_8(16)^2=(6435/65536)^2$, independent of $n$.
Conditional on $B_1=h$,

$$
\mathbb E[v_2(\rho_2)\mid B_1=h]\geq(6435/65536)D.
$$

This refutes both a deterministic uniform restart bound and a
conductor-independent bound on its conditional expected size.

Along the further specified path $B_j=h$, the same frequency gives

$$
\rho_j=2^{D-h(j-2)},\qquad 2\leq j\leq2+\lfloor D/h\rfloor.
$$

The conductor exponent remains positive on this interval, and

$$
\frac{\rho_j}{q_j}=\frac{2^D}{q'}
\left(\frac{3^8}{2^{16}}\right)^{j-2}
<\epsilon:=\frac1{2(3^8+2^{18})}.
$$

Hence the restart supports a quiet interval of length proportional
to $n$. Its continued height path has exponentially small probability.
No subexponential lower bound on the entire positive kernel follows.

## Exact scope and next input

This is an author-recorded counterexample to **constant local payment**,
not to the global lower-tail estimate, (H), or an amortized budget with
initial and terminal terms. Its single primitive frequency and actual
height path are essential: independently selecting a frequency at each
step would be a weaker and irrelevant counterexample.

The open input is a probability bound on jointly compatible restart
heights over the whole path. It must retain the original geometric
height law. The [L1002 evidence](../../../theory/models_computation/L1002_conditional_height_phase_observation/evidence/_index.md)
reconstructs five exact witnesses through $n=1024$; the proof above
covers every stated $n$.
