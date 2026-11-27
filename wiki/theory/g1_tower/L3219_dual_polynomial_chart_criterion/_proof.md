---
name: theory/g1_tower/L3219_dual_polynomial_chart_criterion/_proof
desc: "Cofinal polynomial decay of full paid charts is equivalent to a cofinal polynomial lower bound for the complete dual minimum, whose endpoint is explicit. Proof."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# theory/g1_tower/L3219_dual_polynomial_chart_criterion/_proof

***

Write $B=\left(\begin{smallmatrix}1&0\\-\rho&Q\end{smallmatrix}\right)$.
A full rational lift chart has an integral unimodular coordinate matrix
$U$ and a linear lift $L$ of $BUw$ into the complete contact space.
Its entire normalized operator is

$$C=\sup_{w\ne0}\frac{\|L(BUw)\|_1}{Q g_*(w)}.$$

The full norm, rather than its value at one selected coordinate, is
essential. Fix $\eta_*>0$ with $g_*(w)\ge\eta_*\|w\|_1$.
L3206, applied to minimum rational lifts of its chart columns, and
L3218 give a paid chart with

$$C\le\frac8{\eta_*G}\le\frac{224}{\eta_*J}.$$

Conversely set $S_*=g_*(e_1)+g_*(e_2)$. The two image columns of any
full chart cost at most $QCg_*(e_i)$. They form a source-lattice basis.
At least one has odd first coordinate; add it to the other if necessary.
The resulting odd-first primitive pair costs at most $QCS_*$.
L3206's factor seven supplies a guarded pair, so

$$G\ge\frac1{7CS_*},\qquad J\ge\frac1{7CS_*}.$$

This converse does not assume that $U$ preserves two chosen guarded
coordinates. In particular it applies when an earlier conditional
criterion specified a guard only at $(3,1)$. These inequalities prove
the claimed equivalence of existential positive-power rates.

At fixed source horizon, extend a moment vector by zero when increasing
$D$. It retains image and cost and drops one contact. Thus
$h_{D+1,N}\le h_{D,N}$, so duality gives
$\Gamma_{D+1,N}\ge\Gamma_{D,N}$ pointwise and $J_{N,D+1}\ge J_{N,D}$.
Every allowed degree is therefore dominated, for this existence
criterion, by the endpoint $D=N-1$; that endpoint is itself allowed.
At the endpoint there are no contacts, giving

$$\Gamma_{\rm free}(p,q)=\max(|p+q\alpha|,|p+q\beta|).$$

Now suppose the word is the orbit of the one positive integer $M$ and
satisfies H1. L3195 gives $\beta=N^{o(1)}$. Once rank two holds,
$\beta-\alpha$ is bounded below by a fixed earlier positive increment.
The endpoint norm of the root vector is exactly

$$R_{\rm free}=\frac{2M+\alpha+\beta}{\beta-\alpha}.$$

Since $Q\ge2^N$, eventually $R_{\rm free}(M+\beta)<Q$.
L3218's root-price lemma then gives $J_{\rm free}=M+\beta$,
with unique minimizing pins $\pm(M,1)$. This is a conditional statement
on a hypothetical H1 orbit; no such orbit is supplied.

The remaining proposed supplier would force $J\ge cN^\delta$
cofinally. It contradicts $J\le M+\beta\le C_{M,\delta/2}N^{\delta/2}$.
This is a valid sufficient route to L527, not a proof of that supplier
and not a theorem that no argument could establish it by contradiction.
Intermediate contacts can still be useful in proving arithmetic facts;
the reduction concerns only the existence of a full-chart or paired
certificate. It does not cover a single form annihilated by a rational
pin, nor does it estimate optional odd-content selection prices.
