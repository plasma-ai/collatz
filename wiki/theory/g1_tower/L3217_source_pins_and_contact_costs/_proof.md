---
name: theory/g1_tower/L3217_source_pins_and_contact_costs/_proof
desc: "Integer and rational source pins bound primitive carry forms, with a paired determinant bound and an exact contact-sensitive counterexample. Proof."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# theory/g1_tower/L3217_source_pins_and_contact_costs/_proof

***

Use L3214's notation. The nonnegative carries give
$\alpha\le\beta_k\le\beta$. Every lift obeys

$$|ar+b|=\left|\sum_k(r+\beta_k)u_k\right|
\le\max(|r+\alpha|,|r+\beta|)\|u\|_1.$$

Here $a$ is odd, $3\mid a$ and $3\nmid b$. Thus $ar+b$ is nonzero
for every integer $r$. If $r\equiv\rho\pmod Q$, it is a nonzero multiple
of $Q$, proving the integer bound after minimizing the lift cost. At an
actual integer $M$, the same proof bounds $2^{v_2(aM+b)}/h(a,b)$ by
$\max(|M+\alpha|,|M+\beta|)$: an additional actual valuation is paid too.

The best integer representative is obtained by taking the two integers
$j$ nearest $(-\rho-(\alpha+\beta)/2)/Q$ and comparing $r=\rho+jQ$.
There is no general justification for checking only $\rho$ and $\rho-Q$.

For an integer pair $(p,q)\ne(0,0)$ satisfying the stated congruence,
$ap+bq$ is an integer multiple of $Q$ and

$$|ap+bq|\le\max(|p+q\alpha|,|p+q\beta|)h(a,b).$$

If it is nonzero, the single-image bound follows. A nonzero functional
cannot vanish on two independent images, which proves the paired bound.
Neither an odd denominator nor coprimality of $(p,q)$ is needed here.
When $p/q$ is reduced and $3\nmid q$, the ternary guard ensures
$ap+bq\ne0$. When $3\mid q$, this conclusion can fail.

For lifts $u,v$ of independent images $z,z'$, expand their determinant:

$$\det(z,z')=\sum_{i,j}u_i v_j(\beta_j-\beta_i).$$

Its absolute value is at most $(\beta-\alpha)\|u\|_1\|v\|_1$.
Both images belong to a lattice of determinant $Q$, so their nonzero
determinant is an integer multiple of $Q$. If $h_1,h_2$ are their
minimum lift costs, $Q\le(\beta-\alpha)h_1h_2$. Thus
$Q/\max(h_1,h_2)\le\sqrt{Q(\beta-\alpha)}$.

Increasing degree from $D$ to $D+1$ extends the moment vector by zero.
It retains the image and cost and removes the last contact equation.
Equivalently, the polynomial becomes $(X/2)P(X)$. The source horizon is
unchanged; no new primitive precision is gained.

## Contacts cannot be replaced by endpoints

The words $110111$ and $1101011$ give sources $27$ and $107$, respectively.
At $N=4,D=2$ their carry prefixes are $(0,0,1,0)$ and $(0,0,1,2)$.
Both have $(\beta_0,\beta_1,\beta_2)=(1,1,13/9)$.
Their unique lifts of $(a,b)=(0,1)$ are respectively

$$(-9/4,0,9/4),\qquad(3/4,-3,9/4).$$

Each satisfies its own remaining contact. Their costs are $9/2$ and $6$.
The determinant of the image-plus-contact equations is nonzero, so these
are the quotient costs, not just costs of selected lifts. This proves
that endpoint data do not determine the contact quotient.

## Source-consistent rational and root controls

The periodic word $(1110)^\infty$ has source $-19/11$. Its endpoint
interval satisfies $\max(|-19+11\alpha|,|-19+11\beta|)=8$, whereas
the best integer pin grows with the source modulus. Thus the integer
pin need not be an adequate estimate of the paired optimum.

The word $10111\ldots$ has source $-5/3$ and endpoints $1,5/3$.
The guarded primitive form $(3,5)$ has cost $3$ and is a true zero at
that rational source, despite gain $Q/3$ at the frontier. It does not
contradict the paired statement. The original seed-seven control remains
$\Delta(s)=9(s-7)/4096$ and vanishes at $s=7$.

All these are finite or rational controls. A varying finite source
representative is not one positive integer orbit. A pin upper bound does
not by itself refute a route whose intended contradiction is to force an
incompatible lower bound from the actual H1 hypotheses.
