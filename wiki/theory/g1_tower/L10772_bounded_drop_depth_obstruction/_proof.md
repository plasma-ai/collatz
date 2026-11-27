---
name: theory/g1_tower/L10772_bounded_drop_depth_obstruction/_proof
desc: |
  Run-coordinate valuation and size identities, the signed bounded-drop
  proof, and the necessary growth of drop complexity.
tags: []
sources: []
created: 2026-10-28T23:23:54Z
updated: 2026-10-28T23:23:54Z
---

# theory/g1_tower/L10772_bounded_drop_depth_obstruction/_proof

***

## Run coordinates

Set $A=2^h$, $B=Q-A$, $e_i=K_i-h$, and $y_i=Bm_i+s$. The hypotheses give
$y_i>0$. Direct substitution yields

$$A2^{e_i}y_{i+1}=Qy_i+sA(2^{e_i}-1). \tag{1}$$

Reduction modulo $A$ shows $A\mid y_i$. If $e_i>0$, divide (1) by $A$ and
reduce modulo two: $y_i/A$ must be odd. Hence $v_2(y_i)=h$ at a drop.
If $e_i=0$, then $y_{i+1}=(Q/A)y_i$, so the valuation decreases by exactly $h$.

A run has $r_j-1$ floor letters followed by one drop of excess $e_j\ge1$.
If $b_j$ is its first position, these valuations imply

$$y_{b_j}=A^{r_j}z_j,\qquad z_j\in\mathbb Z_{>0}\text{ odd},$$

$$Q^{r_j}z_j-s=2^{e_j}(y_{b_{j+1}}-s). \tag{2}$$

Runs partition the word, so $\sum_jr_j=t$. Adjacent drops and a single run
wrapping around the cycle are included. There cannot be zero drops: (1)
would multiply a positive $y$ by $(Q/A)^t>1$ around a cycle.

The essential integer-size implication is

$$y_{b_j}\ge A^{r_j}. \tag{3}$$

It is not a consequence of rational positivity and the same valuation.
For example, $Q=9$, $s=1$, $h=1$ and word $(1,1,1,1,12)$ give a rational
cycle whose minimum bank is $8431/6487>1$, but
$y_0=65504/6487=2^5(2047/6487)<2^5$. The integer lattice, rather than only
2-adic divisibility, is used in (3).

## Product and climb bounds

Multiplying (2) gives

$$\frac{2^N}{Q^t}
=\prod_j\frac{1-s/(Q^{r_j}z_j)}{1-s/(A^{r_j}z_j)},
\qquad N=\sum_iK_i. \tag{4}$$

For $s=1$ this implies

$$0<(N-dt\theta)\ln2
<\sum_j-\ln(1-1/y_{b_j})
\le\sum_j\frac1{Bm_{b_j}}. \tag{5}$$

For $s=-1$, reversing the logarithmic sign gives

$$0<(dt\theta-N)\ln2<\sum_j\frac1{y_{b_j}}. \tag{6}$$

The last inequality follows from $\ln(1+x)<x$ applied to the denominator
terms in (4), after subtracting the positive numerator terms.

For either sign, (2) also gives

$$y_{b_{j+1}}
=s+\frac{Q^{r_j}z_j-s}{2^{e_j}}
\le Q^{r_j}z_j=(Q/A)^{r_j}y_{b_j}. \tag{7}$$

The positive-sign inequality uses $Q^{r_j}z_j\ge1$ and $e_j\ge1$; the
negative-sign inequality is immediate. Put $Y_j=\log_2 y_{b_j}$. By (3),

$$hr_j\le Y_j,\qquad
Y_{j+1}\le Y_j+r_j(d\theta-h)\le\rho Y_j. \tag{8}$$

## Bounded drops

The consumed statement of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] is
$|\theta-p/q|>1/(360q^{143/10})$ for integers $q\ge1$. At $p=N$, $q=dt$,

$$|N-dt\theta|>\frac1{360(dt)^{133/10}}. \tag{9}$$

The published premise is imported through L328; its proof is not reproduced
here. Its normalization is valid without reducing $N/(dt)$.

For the native sign, (5) and (9) give a run start with

$$Bm_{b_j}<C(dt)^\alpha,\qquad C=\frac{360R}{\ln2}.$$

Since $m_{b_j}\ge1$, this proves $Q-A<C(dt)^\alpha$ and
$Y_j<M(t)$. Starting there, iterate (8) through all $R$ runs and sum their
lengths:

$$t<\frac{M(t)}h\sum_{k=0}^{R-1}\rho^k. \tag{10}$$

For negative three, (6) and (9) instead give
$y_{b_j}<C(dt)^\alpha$. Because $y_{b_j}=Bm_{b_j}-1\ge B-1$, the bound is
$Q-A-1<C(dt)^\alpha$. Its logarithm is still below the conservative $M(t)$,
so (10) holds unchanged.

For fixed $h,R$, (10) gives
$t=O_{h,R}(d^{R-1}\log d)$. To see the implicit inversion, test
$T(d)=c d^{R-1}\log d$ with a sufficiently large constant $c$. At that $T$
the right side of (10) is eventually less than $T$. Moreover $M(t)/t$
decreases once $M(t)>\alpha/\ln2$: differentiation gives
$tM'(t)<\alpha/\ln2$. Thus (10) forces $t<T(d)$. Substitution into the
other inequality contradicts exponential growth of $3^d$ at unbounded $d$.
The finite depths with $Q\le A$ cause no exception for a fixed $h$.
A bound on the drop count is enough, since all upper bounds increase with $R$.

## Necessary complexity

Uniformly for $1\le h\le d\theta/2$, native cycles satisfy

$$R\ln(d\theta/h)\ge\frac{\ln3}{\alpha}d-O(\ln d). \tag{11}$$

If $R\ge d$, this follows from $\rho\ge2$. Otherwise set $x=\ln t$.
Since $\rho\ge2$ and $h\ge1$, (10) implies

$$x\le(R-1)\ln\rho+\ln\!\bigl(C_1(x+\ln d+1)\bigr)$$

for an absolute constant $C_1$. Here $R<d$ and $\rho\le d\theta$.
The elementary inversion of $x\le a+\ln(x+b)$ first gives
$x=O(a+b+1)$, hence $x=O(d\ln d)$ in this range. Substituting that estimate
into the logarithm yields
$x\le(R-1)\ln\rho+O(\ln d)$.
On the other hand $A\le\sqrt Q$ and $B<C(dt)^\alpha$ give
$x\ge d\ln3/\alpha-O(\ln d)$. Combining proves (11).
This is a necessary growth condition, not an exclusion of growing $R$.

## Controls and the one-unit distinction

The run identities (1)--(4), (7)--(8) hold for $Q=5^d,s=1$ as well. No
effective measure for $\log_2 5$ is imported, so no five-map numerical
bounded-drop threshold follows from this proof.

For negative three, the unit in $Q-A-1$ is essential to the stated deduction.
A stronger per-run estimate $1/(Bm)$ would be false. The exact segment

$$7\longrightarrow31\longrightarrow139\longrightarrow625
\longrightarrow703$$

for $Q=9,s=-1$ has exponents $(1,1,1,3)$, floor one, $y=48$ and run length
four. Its logarithmic contribution is

$$\ln\frac{49}{48+(2/9)^4}>\frac1{49}=\frac1{Bm}.$$

An exact rational-series enclosure verifies this strict inequality. The
segment is not claimed to be a cycle. The bound (6) and its consequence
$Q-A-1<C(dt)^\alpha$ are unaffected.

The negative-three fixed points with $Q-A=1$ and $y=0$, including
$(Q,h,m)=(3,1,1)$ and $(9,3,1)$, lie outside the hypotheses. The known
native and control cycles obey the identities at their small depths.
None supplies a compatible infinite orbit as $d$ changes.

## Verification standing

This is an author-recorded proof. The integer threshold certificates and
finite identity/fixture checks are described by the
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|shared
evidence page]]. Their success checks the stated finite obligations; the
general argument is not proved by sampling and has no independent review.
