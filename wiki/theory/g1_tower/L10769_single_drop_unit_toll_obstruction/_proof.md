---
name: theory/g1_tower/L10769_single_drop_unit_toll_obstruction/_proof
desc: |
  Author proof of L10769, with integrality and control scope explicit.
tags: []
sources: []
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# theory/g1_tower/L10769_single_drop_unit_toll_obstruction/_proof

***

Put $Q=3^d$, $A=2^h$, and

$$P_t=\frac{Q^t-A^t}{Q-A},\qquad S=P_t,\qquad
\Delta=A^t2^E-Q^t.$$

If the point were a positive integer, $\Delta>0$ would divide $P_t$.
Multiplying by $Q-A$ and adding $\Delta$ gives
$\Delta\mid A^t(2^E-1)$. Since $\gcd(A,\Delta)=1$,

$$\Delta\mid2^E-1. \tag{1}$$

For $E=0$ the word is constant, so L10763 excludes it at these depths.
For $E>0$, (1) gives $\Delta\le2^E-1$. Combining this with
$\Delta=A^t2^E-Q^t$ yields

$$\frac{\Delta}{Q^t}<\frac1{A^t-1}.$$

L328 applied to $N/(dt)$, where $N=ht+E$, gives

$$\frac{\Delta}{Q^t}
 >\frac{\ln2}{360(dt)^{133/10}}
 >\frac1{720d^{14}t^{14}}.$$

Therefore $A^t-1<720d^{14}t^{14}$ and

$$2^t<721d^{14}t^{14}. \tag{2}$$

For $d\ge256$, (2) implies $t<d^2$. The function $2^x/x^{14}$ is
increasing for $x\ge29$. The inequality $2^{d^2}>721d^{42}$ holds at
$d=256$ and persists because $2^{d^2}/d^{42}$ increases thereafter.
Thus $t\ge d^2$ would contradict (2).

The height inequality proved in L10767 before its $d\ge2048$
specialization is valid for every $d,t\ge1$:
$Q<720d^{14}t^{15}$. Together with $t<d^2$ it would imply
$3^d<720d^{44}$. At $d=256$ the left side exceeds $2^{384}$ and
the right side is less than $2^{362}$. The ratio $3^d/d^{44}$ is
increasing thereafter; for example
$(1+1/d)^{44}\le(1-44/d)^{-1}<3$. This is a contradiction.

The divisibility (1), with $|\Delta|$, holds for both unit tolls and
for the natural five map. The numerical exclusion is native only.
The five-map word $(1,1,5)$ closes at bank $13$, and $(1,4)$ at bank
$1$. Thus the argument has not excluded the control domain by an
incorrect sign or integrality assumption.


## Verification record

Author-recorded complete argument for the statement above. The shared exact evidence checks the specified identities, fixtures, and finite domains. It is not an independent review or a proof by finite enumeration. The dependency roles on the claim card identify all imported mathematical premises.
