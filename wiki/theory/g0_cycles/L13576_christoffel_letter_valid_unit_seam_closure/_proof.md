---
name: theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_proof
desc: |
  Proof of the Christoffel 1-step rotation dictionary for all convergent
  standard words s_j (j >= 2) and all-levels letter-valid closure of
  r in {1, 2, 3} distinct signed unit seam moves for j >= 3.
tags: []
sources: []
created: 2026-12-07T08:02:00Z
updated: 2026-12-07T08:02:00Z
---

# theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_proof

***

This is the author-recorded proof of [the claim](_index.md). Clause (1)
is completely self-contained; clause (2) consumes
[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575 (3b)]]
and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]].

## 1. Proof of clause (1): Christoffel rotation dictionary

**Part (a) (Shared interior and rotational equivalence).** Let
$\gcd(p,q)=1$ with $1<p/q<2$ (so $q\ge2$). Then $ip/q\notin\mathbb{Z}$
for all $1\le i\le q-1$, so $\lceil ip/q\rceil=\lfloor ip/q\rfloor+1$
for $1\le i\le q-1$, while both equal $0$ at $i=0$ and $p$ at $i=q$.
Differencing yields $\bar e_0=e_0+1$, $\bar e_{q-1}=e_{q-1}-1$, and
$\bar e_i=e_i$ for $1\le i\le q-2$. Since $1<p/q<2$,
$e_0=\lfloor p/q\rfloor=1$ and $e_{q-1}=p-\lfloor p-p/q\rfloor=2$, so
$c_{\mathrm{lo}}(p,q)=1\cdot\pi(p,q)\cdot2$ and
$c_{\mathrm{hi}}(p,q)=2\cdot\pi(p,q)\cdot1$. Choosing $m$ with
$mp\equiv-1\pmod q$ gives
$\lceil ip/q\rceil=\lfloor(ip+q-1)/q\rfloor=\lfloor(i+m)p/q\rfloor-\lfloor mp/q\rfloor$,
so $\bar e_i=e_{(i+m)\bmod q}$, proving that $c_{\mathrm{hi}}(p,q)$ is a
cyclic rotation of $c_{\mathrm{lo}}(p,q)$.

**Part (b) (Unimodular concatenation and commutation identities).** Let
$(p',q')$ and $(p'',q'')$ satisfy $p'q''-p''q'=+1$ with $q',q''\ge1$,
and put $(P,Q)=(p'+p'',q'+q'')$.

- For $0\le i\le q''$, $iP/Q-ip''/q''=i/(Qq'')\in[0,1/Q]$. Since
  $ip''/q''\in\frac{1}{q''}\mathbb{Z}$ lies either on an integer or at
  distance at least $1/q''>1/Q$ below the next integer (and at $i=q''$,
  $q''P/Q=p''+1/Q\in[p'',p''+1)$), we have
  $\lfloor iP/Q\rfloor=\lfloor ip''/q''\rfloor$ for $0\le i\le q''$.
- For $0\le r\le q'$, $(q''+r)P/Q=p''+rp'/q'+(q'-r)/(Qq')$ with
  $(q'-r)/(Qq')\in[0,1/Q]$ and $rp'/q'\in\frac{1}{q'}\mathbb{Z}$, so
  $\lfloor(q''+r)P/Q\rfloor=p''+\lfloor rp'/q'\rfloor$ for $0\le r\le q'$.

Differencing gives
$c_{\mathrm{lo}}(P,Q)=c_{\mathrm{lo}}(p'',q'')\,c_{\mathrm{lo}}(p',q')$.
Symmetrically, for $0\le i\le q'$ we have
$iP/Q-ip'/q'=-i/(Qq')\in[-1/Q,0]$ (with $\lceil p'-1/Q\rceil=p'$ at
$i=q'$), and for $0\le r\le q''$ we have
$(q'+r)P/Q=p'+rp''/q''-(q''-r)/(Qq'')$, so differencing gives
$c_{\mathrm{hi}}(P,Q)=c_{\mathrm{hi}}(p',q')\,c_{\mathrm{hi}}(p'',q'')$.

When $q',q''\ge2$ and $1<p'/q',p''/q''<2$, substituting
$c_{\mathrm{lo}}=1\pi2$ and $c_{\mathrm{hi}}=2\pi1$ yields
$1\pi''21\pi'2=1\pi(P,Q)2$ and $2\pi'12\pi''1=2\pi(P,Q)1$, whence the
commutation identity

$$
\pi''\,2\,1\,\pi'=\pi'\,1\,2\,\pi''.
$$

**Part (c) (Induction on convergent levels $j\ge2$).** Base cases $j=2$
($R(s_2)=(1,2)=c_{\mathrm{lo}}(3,2)$) and $j=3$
($R(s_3)=(2,2,1,2,1)=c_{\mathrm{hi}}(8,5)$) hold directly. For $j\ge4$,
both $(p_{j-1},q_{j-1})$ and $(p_{j-2},q_{j-2})$ satisfy $q\ge2$ and
$1<p/q<2$. Put $(P_m,Q_m)=(p_{j-2}+mp_{j-1},q_{j-2}+mq_{j-1})$ for
$0\le m\le a_j$.

- If $j\ge4$ is even, then $p_{j-1}Q_m-P_mq_{j-1}=p_{j-1}q_{j-2}-p_{j-2}q_{j-1}=(-1)^j=+1$
  for all $m\ge0$. Applying lower concatenation $a_j$ times gives
  $c_{\mathrm{lo}}(p_j,q_j)=(1\pi_{j-2}2)(1\pi_{j-1}2)^{a_j}$. Sliding
  $\pi_{j-2}2$ rightward across each $1\pi_{j-1}2$ via
  $\pi_{j-2}21\pi_{j-1}=\pi_{j-1}12\pi_{j-2}$ turns this into
  $1(\pi_{j-1}12)^{a_j}\pi_{j-2}2=R\bigl((\pi_{j-1}12)^{a_j}(\pi_{j-2}21)\bigr)=R(s_{j-1}^{a_j}s_{j-2})=R(s_j)$.
- If $j\ge5$ is odd, then $P_mq_{j-1}-p_{j-1}Q_m=p_{j-2}q_{j-1}-p_{j-1}q_{j-2}=+1$
  for all $m\ge0$. Applying upper concatenation $a_j$ times gives
  $c_{\mathrm{hi}}(p_j,q_j)=(2\pi_{j-2}1)(2\pi_{j-1}1)^{a_j}$. Sliding
  $\pi_{j-2}1$ rightward via $\pi_{j-1}21\pi_{j-2}=\pi_{j-2}12\pi_{j-1}$
  turns this into
  $2(\pi_{j-1}21)^{a_j}\pi_{j-2}1=R\bigl((\pi_{j-1}21)^{a_j}(\pi_{j-2}12)\bigr)=R(s_j)$.

Finally, for $j=0,1$, $s_0=(1)$ and $s_1=(2)$ are already the balanced
exponent words of $(1,1)$ and $(2,1)$, and for $j\ge2$, $c_{\mathrm{lo}}(p_j,q_j)$
is the gap sequence between successive ones $P_i=\lfloor ip_j/q_j\rfloor$
of $w_{\mathrm{bal}}(p_j,q_j)$. $\qquad\blacksquare$

## 2. Proof of clause (2): all-levels letter-valid closure

By clause (1), every rotation of $s_j$ is a rotation of the exponent
word of $w_{\mathrm{bal}}(p_j,q_j)$. A letter-valid $r$-distinct signed
unit seam move shifts $r$ ones $P_i\mapsto P_i+d_i$ ($d_i\in\{-1,1\}$)
while keeping $P'_i<P'_{i+1}$, and cyclic rotation leaves
$\gcd(|D_j|,\rho)$ unchanged.

- **Levels $j\ge8$ (analytic via L13575 (3b) and L328).** By
  [[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575 (3b)]],
  $q(w')>1$ whenever $p_j/(14.3\log_2 q_j+13.028)\ge r+1$. For every
  convergent $j\ge8$, $q_j\ge q_8=665$ and $q_{j+1}\ge q_9=15601$, so
  $|p_j/q_j-\theta|<1/(q_jq_{j+1})\le1/(665\cdot15601)<10^{-7}$, whence
  $p_j>1.5849 q_j>1.584 q_j$. The function
  $1.584 q/(14.3\log_2 q+13.028)$ is strictly increasing for $q\ge10$
  (derivative positive since $\ln q>1-13.028\ln 2/14.3$) and exceeds
  $7.15>4\ge r+1$ at $q=665$. Hence $D_j\nmid\rho(w')$ for every
  $j\ge8$ and $r\in\{1,2,3\}$.
- **Levels $j=5,6,7$ (analytic via exact $t/|t-1|$ in L13575 (3b)).**
  With $t_j=2^{p_j/q_j}/3$, L13575 (3b) gives $q(w')>1$ whenever
  $\lceil p_j/(r+1)\rceil-2>\log_2(4t_j/|t_j-1|)$. Direct evaluation
  (checked in 100-digit arithmetic in the evidence) gives:
  - $j=5$, $(p_5,q_5)=(65,41)$: $\log_2(4t_5/|t_5-1|)<13.81$, while
    $\lceil 65/(r+1)\rceil-2\in\{31,20,15\}$ for $r=1,2,3$;
  - $j=6$, $(p_6,q_6)=(84,53)$: $\log_2(4t_6/|t_6-1|)<16.64$, while
    $\lceil 84/(r+1)\rceil-2\in\{40,26,19\}$ for $r=1,2,3$;
  - $j=7$, $(p_7,q_7)=(485,306)$: $\log_2(4t_7/|t_7-1|)<20.20$, while
    $\lceil 485/(r+1)\rceil-2\in\{241,160,120\}$ for $r=1,2,3$.
- **Levels $j=3,4$ (exact finite verification of $515$ configurations).**
  Exhaustive exact integer evaluation in the evidence checks every
  letter-valid $r$-distinct unit-seam configuration ($r\in\{1,2,3\}$) on
  $w_{\mathrm{bal}}(p_j,q_j)$:
  - $j=3$, $(8,5)$, $|D_3|=13$: $6$, $15$, and $18$ configurations for
    $r=1,2,3$, all with $q(w')=13>1$ ($0$ hits);
  - $j=4$, $(19,12)$, $|D_4|=7153=23\cdot311$: $14$, $92$, and $370$
    configurations for $r=1,2,3$, all with $q(w')\ge23>1$ ($0$ hits).

Combining all three ranges proves $D_j\nmid\rho(w')$ for all $j\ge3$ and
$r\in\{1,2,3\}$. $\qquad\blacksquare$
