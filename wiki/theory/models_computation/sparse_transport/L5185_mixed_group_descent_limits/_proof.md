---
name: theory/models_computation/sparse_transport/L5185_mixed_group_descent_limits/_proof
title: "L5185: Mixed-group descent bounds and unbounded finite expansion \u2014 proof"
desc: "Exact rank profiles give small-group descent and show that no fixed count of expanding groups follows from absence of original descent."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# L5185: Mixed-group descent bounds and unbounded finite expansion — proof

***

## Small groups

Use the notation of L5184. Set $\lambda=3^{99}/2^{157}$.
The group map in $z$ is increasing with $p$, and its $p=13$ fixed
point is below 1406. Therefore every $p\le13$ satisfies

$$ z'-1406\le\lambda(z-1406). $$

The initial affine formula for $z=z_0(n)$ gives, by checking its
slope and its value at $N_0$,

$$
\lambda^{46}(z_0-1406)+1407<R,\qquad
\lambda^{48}(z_0-1406)+1407<8R/9.
$$

These are rational inequalities, reproduced exactly by the evidence.
Since $\mathcal R(x)\le x+1$, the stated descents follow whenever all
those groups complete. An earlier exit is an alternative, not a paid
branch supplied by this argument.

## Rank profiles on arbitrary finite expanding codes

For an odd checkpoint after $t$ letters, let its affine form be
$(3^a z+b)/2^t$. If $z=-61+4u$ with $3^7\mid u$, set
$d=v_3(b+2^t-61\cdot3^a)$. In each of the finite words used below,
$d<a+7$, so there is no ternary cancellation. The canonical rank is

$$ (2/3)^d(3^a z+b+2^t)/2^t. $$

The least coefficient of $z$ and the positivity of every intercept
are checked by the complete rational profiles:

| Word, including its odd endpoint | Least rank coefficient |
| --- | --- |
| P | $9/32$ |
| DP | $59049/524288$ |
| odd-endpoint E | $81/512$ |

The initial source prefix through the first DP uses $n\equiv0\pmod3$.
At each odd checkpoint its coefficient in $n$ is at least one and its
rank at $N_0$ is at least $N_0+1$. This finite profile fixes every
valuation because $v_3(b+2^t)\le a$. Even states have the rank of the
next odd state, so these checks cover the entire initial segment.
The evidence reconstructs each coefficient from the literal words,
including the three minima in the table.

For $p\ge14$, the group slope is at least $3^{106}/2^{168}>1$ and
its carry is positive. Group inputs remain at $z\ge16R$ and after
a group $v_3((z+61)/4)=7p\ge98$. Within DP use
$16\cdot59049/524288>1$; within the remaining P copies use
$16(3^{15}/2^{25})(9/32)>1$ and the fact that P increases $z$.
The odd terminal E uses $16(81/512)>1$.
Thus no rank falls below the original rank throughout any such finite
history. L5184 supplies positive originals for every length.
This refutes a fixed bound on the count of expanding groups before
descent, not a logarithmic bound in the original height.

Endpoint oddness is essential. For the full $DP^{14}E$ source word
$y=(3^a n+b)/2^{235}$, choose positive odd
$h\equiv b2^{-(235+K)}\pmod {3^{a+1}}$ and set
$y=2^K h$, $n=(2^{235}y-b)/3^a$. For $K=256$ and 512 the exact
witnesses have all earlier ranks at least $R$ and final rank below
$R$. They belong to L5184's enlarged E guard, but not its odd half.

## Necessary group-end inequality

Write $A_0=1$, $A_i=\prod_{j<i}a_{p_j}$. Iteration gives

$$ u_r=A_r\left(u_0+c\sum_{i<r}A_i^{-1}\right). $$

Without rank descent at group ends, $u_i>R/4$; also $u_0<17R/4$
and $18c<419$. For $r\le R/100000$, induction gives $A_i>1/18$:
the induction step has
$u_r<A_r(17R/4+419r)$, while $u_r>R/4$.
Keeping the constants gives

$$ A_r>\frac{25000}{425419},\qquad
A_r=\frac{3^{8r+7S}}{2^{14r+11S}}. $$

With $\eta=7\ln3-11\ln2>0$ this is
$S>\theta r-\ln(425419/25000)/\eta$, where
$\theta=(14\ln2-8\ln3)/\eta=13.9364024159\ldots$.
Replacing this slope by 13.94 strengthens the bound and is false.

## An actual counterexample to that rounded bound

One block consisting of 13 followed by fifteen 14s has multiplier
$3^{1689}/2^{2677}>1$ and mean $223/16=13.9375$.
Every partial multiplier is at least $a_{13}$. Positive carries and
the preceding profiles still exclude descent, since all three exact
inequalities

$$
16a_{13}\frac{59049}{524288}>1,\quad
16a_{13}\frac{3^{15}}{2^{25}}\frac9{32}>1,\quad
16a_{13}\frac{81}{512}>1
$$

hold. Every finite repetition is realizable with an odd E endpoint;
a positive lift makes $r\le R/100000$ if desired.
At 1081 repetitions, $r=17296$, $S=241063$, but
$13.94r-43.2=241063.04>S$. This is a mathematical construction of
positive counterexamples. The evidence replays one, two and four
repetitions; it does not claim a full replay of all 1081 repetitions.

The individual binary fuels also fail to add into a decreasing fuel.
For $I_D=9823z-11185$ and $I_P=z+61$,
$I_D=9823I_P-610388$. On a valid $DP^pD$ segment their valuations
change across D from $(16,2)$ to $(2,11p+2)$. Thus any fixed
positive combination $\alpha v_2(I_D)+\beta v_2(I_P)$ increases
for sufficiently large $p$. The same positive finite construction
supplies such segments. This excludes only the specified fuels.


## Verification scope

This is an author-recorded proof. The linked evidence checks exact
finite identities and witnesses; no independent review, all-source
coverage or global positive occupation bound is asserted.
