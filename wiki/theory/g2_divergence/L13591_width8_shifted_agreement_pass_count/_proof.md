---
name: theory/g2_divergence/L13591_width8_shifted_agreement_pass_count/_proof
desc: |
  Complete proof of L13591: quantitative 3-variable Corvaja-Zannier
  Subspace Theorem proof for {2, 3}-power modular triples (clause (a)),
  four-case shifted-agreement pass count using L13590 Cert 1a (clause (b)),
  and witness exclusion via L13569 kept windows (clause (c)).
tags: []
sources: []
created: 2026-12-07T09:25:00Z
updated: 2026-12-07T09:24:43Z
---

# theory/g2_divergence/L13591_width8_shifted_agreement_pass_count/_proof

[[theory/g2_divergence/L13591_width8_shifted_agreement_pass_count/_index|..]]

***

This proof uses the published finite-place rational Subspace Theorem of
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja and Zannier (2005)]]
(printed p. 741) in dimension $3$ at $S=\{\infty,2,3\}$, together with
[[theory/g2_divergence/L13590_width8_separate_moment_lp_wall/_index|L13590]]
(tier 0, Cert 1a) and
[[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569]]
(tier 0, Lemma 5.2 and section 11).

## 1. Proof of clause (a): triples in prescribed $\{2,3\}$-power classes

Without loss of generality assume $\eta\in(0,1]$ (the bound for larger
$\eta$ follows from $\eta=1$). Put $\varepsilon:=\eta/4\in(0,1/4]$ and
$\varepsilon_0:=\varepsilon/100$. Let $n\ge 1$, $P=3^n$,
$P^{1-\varepsilon_0}\le D_-,D_+\le P^{1+\varepsilon_0}$ (powers of $2$),
$1\le B\le P^{1+\varepsilon_0}$, and let $M_0,M_1,M_2$ be positive
integers of the form $2^i 3^j$ with $M=M_0 M_1 M_2$.

For any triple $(U,w,V)$ satisfying $1\le w\le P$,
$C:=D_- w-P U\in[-B,B]$, and $F:=D_+ V-P w\in[-B,B]$, fixing $w$
confines $U$ to an interval of length $2B/P\le 2 P^{\varepsilon_0}$ and
$V$ to an interval of length $2B/D_+\le 2 P^{2\varepsilon_0}$, leaving at
most $(2 P^{\varepsilon_0}+1)(2 P^{2\varepsilon_0}+1)\le 9 P^{3\varepsilon_0}$
pairs $(U,V)$ per $w$.

**Case A (Small modulus $M<P^\varepsilon$).** Every $w\in[1,P]$ yields
at most $9 P^{3\varepsilon_0}$ triples, so the total count is at most
$9 P^{1+3\varepsilon_0} = 9 P^{3\varepsilon_0} M (P/M) < 9 P^{\varepsilon+3\varepsilon_0}(P/M) \le P^\eta(1+P/M)$
for all sufficiently large $n$ (since $\varepsilon+3\varepsilon_0=1.03\varepsilon<\eta$).

**Case B (Large modulus $M\ge P^\varepsilon$).** Cover $[1,P]$ by at
most $1+P^{1+\varepsilon}/M$ intervals of length $M P^{-\varepsilon}$.
Fix one interval $I$ that contains at least one qualifying triple
$(U_0,w_0,V_0)$ in the prescribed classes, with $C_0=D_- w_0-P U_0$ and
$F_0=D_+ V_0-P w_0$. For any other qualifying triple $(U,w,V)$ in $I$,
put $dU=U-U_0$, $dw=w-w_0$, $dV=V-V_0$, $dC=C-C_0$, and $dF=F-F_0$. Then
$M_0\mid dU$, $M_1\mid dw$, $M_2\mid dV$, $|dw|\le M P^{-\varepsilon}$,
and $|dC|,|dF|\le 2B\le 2 P^{1+\varepsilon_0}$.

- *Small $|dw|$:* Triples with $|dw|<P^\varepsilon$ have fewer than
  $2 P^\varepsilon$ choices of $w$, hence at most
  $18 P^{\varepsilon+3\varepsilon_0}$ triples.
- *Zero $dC$ or zero $dF$:* If $dC=0$, then $C=C_0$ fixes
  $D_- w\equiv C_0\pmod P$, which fixes $w\in[1,P]$ uniquely (as
  $\gcd(D_-,P)=1$), yielding at most $9 P^{3\varepsilon_0}$ triples. If
  $dF=0$, then $F=F_0$ fixes $P w\equiv -F_0\pmod{D_+}$, leaving at most
  $1+P/D_+\le 1+P^{\varepsilon_0}$ values of $w\in[1,P]$ (as
  $\gcd(P,D_+)=1$), hence at most $18 P^{4\varepsilon_0}$ triples.
- *Generic triples ($|dw|\ge P^\varepsilon$, $dC\ne0$, $dF\ne0$):* Form
  the nonzero integer vector

  $$
  X = (X_0, X_1, X_2) := (P^2 dU,\; P D_- dw,\; D_- D_+ dV) \in \mathbb Z^3\setminus\{0\}.
  $$

  Then $X_1-X_0 = P\,dC$ and $X_2-X_1 = D_-\,dF$. Since
  $|X_1|\ge P\cdot P^{1-\varepsilon_0}\cdot P^\varepsilon = P^{2+\varepsilon-\varepsilon_0}$,
  while $|X_1-X_0|\le 2 P^{2+\varepsilon_0}$ and
  $|X_2-X_1|\le 2 P^{2+2\varepsilon_0}$, we have

  $$
  \left|\frac{X_0}{X_1}-1\right|\le 2 P^{2\varepsilon_0-\varepsilon},
  \qquad
  \left|\frac{X_2}{X_1}-1\right|\le 2 P^{3\varepsilon_0-\varepsilon},
  $$

  both tending to $0$ uniformly as $n\to\infty$ (since
  $3\varepsilon_0=0.03\varepsilon<\varepsilon$). In particular, for large
  $n$, $|X_0|,|X_2|\le 2|X_1|$ and hence
  $\|X\|_\infty\le 2|X_1|\le 2 P^{3+\varepsilon_0}$ (using $|dw|\le P$).

  Consider the three fixed linearly independent systems of $3$ rational
  linear forms on $\mathbb Q^3$ at $S=\{\infty,2,3\}$:

  - at $v=\infty$: $X_1$, $X_1-X_0$, $X_2-X_1$;
  - at $v=2$ and $v=3$: $X_0$, $X_1$, $X_2$.

  Because $P^2 M_0\mid X_0$, $P D_- M_1\mid X_1$, and
  $D_- D_+ M_2\mid X_2$, and every prime factor of $P,D_-,D_+,M_0,M_1,M_2$
  lies in $\{2,3\}$, the product of the six $2$-adic and $3$-adic values
  is at most $(P^3 D_-^2 D_+ M)^{-1}$. Multiplying by the three
  Archimedean values $P^2 D_-^2 |dw|\,|dC|\,|dF|$ gives

  $$
  \prod_{v\in\{\infty,2,3\}}\prod_{i=1}^3 |L_{i,v}(X)|_v
  \le \frac{|dw|\,|dC|\,|dF|}{P D_+ M}
  \le \frac{(M P^{-\varepsilon})(2 P^{1+\varepsilon_0})^2}{P\cdot P^{1-\varepsilon_0}\cdot M}
  = 4 P^{-\varepsilon+3\varepsilon_0}.
  $$

  Put $\delta:=\varepsilon/5>0$ (depending only on $\eta$). Since
  $\varepsilon\le 1/4$, we have
  $(3+\varepsilon_0)\delta = (3+\varepsilon/100)(\varepsilon/5) < 0.61\varepsilon < 0.97\varepsilon = \varepsilon-3\varepsilon_0$,
  so for all sufficiently large $n$ (depending only on $\eta$),

  $$
  4 P^{-\varepsilon+3\varepsilon_0} \le (2 P^{3+\varepsilon_0})^{-\delta} \le \|X\|_\infty^{-\delta}.
  $$

  By the published finite-place rational Subspace Theorem of Corvaja and
  Zannier (2005) in dimension $3$ at $S=\{\infty,2,3\}$ (with these
  fixed forms and fixed $\delta=\varepsilon/5$), every such vector $X$
  lies in one of finitely many proper rational subspaces (depending only
  on $\eta$). Enlarge each subspace to a plane
  $\ell_0 X_0+\ell_1 X_1+\ell_2 X_2=0$ with integers
  $(\ell_0,\ell_1,\ell_2)\ne(0,0,0)$.

  Fix one such plane. Dividing by $X_1$ gives
  $|\ell_0+\ell_1+\ell_2| = |\ell_0(1-X_0/X_1)+\ell_2(1-X_2/X_1)| \le 2(|\ell_0|+|\ell_2|) P^{3\varepsilon_0-\varepsilon}$.
  For $n$ large enough relative to the finitely many planes, any plane
  with $\ell_0+\ell_1+\ell_2\ne0$ contains no such vector. Hence
  $\ell_0+\ell_1+\ell_2=0$, and the plane equation becomes
  $\ell_0(X_1-X_0)=\ell_2(X_2-X_1)$, i.e.

  $$
  \ell_0 P\, dC = \ell_2 D_-\, dF.
  $$

  If $\ell_0\ne0$, then $\gcd(P,D_-)=1$ forces $D_-\mid \ell_0 dC$. Since
  $|\ell_0 dC|\le 2|\ell_0|P^{1+\varepsilon_0}$ and
  $D_-\ge P^{1-\varepsilon_0}$, there are at most
  $1+4|\ell_0|P^{2\varepsilon_0}$ choices of $dC$. Each $dC$ fixes
  $C=C_0+dC$, hence $w\in[1,P]$ uniquely via $D_- w\equiv C\pmod P$,
  giving at most $9(1+4|\ell_0|)P^{5\varepsilon_0}$ triples. If
  $\ell_0=0$, then $\ell_2=-\ell_1\ne0$, forcing $dF=0$, which was
  already excluded (and gives at most $18 P^{4\varepsilon_0}$ triples).

Summing over the finitely many planes (plus the small-$|dw|$ and
$dC\cdot dF=0$ cases) gives at most $C(\eta) P^{\varepsilon+5\varepsilon_0}$
triples per interval, and multiplying by $1+P^{1+\varepsilon}/M$
intervals yields at most

$$
C(\eta) P^{2\varepsilon+5\varepsilon_0}\left(1+\frac{P}{M}\right)
\le P^\eta\left(1+\frac{P}{M}\right)
$$

triples for all $n\ge n_0(\eta)$ (since
$2\varepsilon+5\varepsilon_0=2.05\varepsilon = 0.5125\eta<\eta$).
$\square$

## 2. Proof of clause (b): shifted-agreement pass count

Fix $\rho\in\{0,8/1000,9/1000\}$ and $\eta>0$, and put $h=136/120$,
$c(\rho)=H_2(\rho)+\rho$, and $s_0=s_c(\rho)=(h+c(\rho))/(3h+c(\rho))$.
Let $\eta_1:=\eta/6$, take $\varepsilon_1$ and $n_1$ from clause (a) for
$\eta_1$, and choose $\varepsilon_0>0$ small enough that:

- $\varepsilon_0\le \min(\varepsilon_1/2, 1/40)$,
- $(121\log_2 3)\varepsilon_0/\alpha \le \eta/6$, and
- $(2\varepsilon_0/\alpha)\le \eta/6$.

Let $n\ge n_0$ (with $n_0\ge n_1$ sufficiently large depending on $\eta$)
and let $(a^-,a^+)$ be a pair of lists of length $n$ with
$E\le\varepsilon_0 n$ and, outside at most $\varepsilon_0 n$ sites, each
list decomposing into at most $\varepsilon_0 n$ clean phase runs. Note
that $2^E\le 2^{\varepsilon_0 n}=P^{\varepsilon_0/\alpha}<P^{\varepsilon_1/2}$,
so for large $n$ we have
$P^{1-\varepsilon_1}\le D_-,D_+\le P^{1+\varepsilon_1}$ and
$1\le B=\frac{4}{3}n 2^E P\le P^{1+\varepsilon_1}$, meeting clause (a).

### Auxiliary counting bounds on legal label strings

1. *(Unconstrained label count via `L13590` Cert 1a):* On any interval
   $[a,a+m]$ of $m$ edges ($m+1$ sites) in either list, delete the at
   most $\varepsilon_0 n$ non-clean sites and cut each of the at most
   $\varepsilon_0 n$ clean phase runs into disjoint blocks of $120$
   consecutive sites (plus fewer than $120$ leftover sites per run).
   By `L13590 (a1)` (Cert 1a), each length-120 phase block has strictly
   fewer than $2^{136}$ legal `L13504` words of 120 sites; each of the
   at most $121\varepsilon_0 n + 1$ remaining sites (including the right
   endpoint) has at most $3$ label choices. Dropping inter-block edge
   constraints can only increase the count, so the legal label strings
   $(b_a,\dots,b_{a+m})$ number at most

   $$
   3\cdot 2^{h m}\cdot 3^{121\varepsilon_0 n}
   \le 3\cdot 2^{h m}\cdot P^{\eta/6}.
   $$

2. *(Exponential-weight mismatch bound):* Given a fixed left-end label
   $b_a\in\{0,1,2\}$ and a fixed target exponent string
   $(e^*_0,\dots,e^*_{m-1})$, how many legal label strings
   $(b_a,\dots,b_{a+m})$ differ from the target at most $\rho m$ edges?
   Since $e_i=a_i+b_i-b_{i+1}$, knowing $b_i$ and $e_i$ determines
   $b_{i+1}$ uniquely. When $\rho=0$, there is at most $1=2^{c(0)m}$
   matching label string. When $\rho\in(0,1/2)$, put
   $t_w:=\rho/(2(1-\rho))\in(0,1/2)$. Assign each step $i$ weight $1$ if
   $e_i=e^*_i$ and weight $t_w$ if $e_i\ne e^*_i$; from any current
   label $b_i$, at most one next label $b_{i+1}\in\{0,1,2\}$ matches
   $e^*_i$ and the remaining at most two carry weight $t_w$, so the
   branch sum at every step is at most $\max(1+2t_w,3t_w)=1+2t_w$ (as
   $t_w<1$). Hence the sum of $t_w^{\#\text{misses}}$ over all legal
   strings is at most $(1+2t_w)^m$, so strings with at most $\rho m$
   misses number at most

   $$
   t_w^{-\rho m}(1+2t_w)^m
   = \left(\frac{2(1-\rho)}{\rho}\right)^{\rho m}
     \left(\frac{1}{1-\rho}\right)^m
   = 2^{(H_2(\rho)+\rho)m} = 2^{c(\rho)m}.
   $$

### Four shift regimes

Fix one integer shift $t$ with $|t|\le\lfloor 0.54 n\rfloor$ (or
$|t|\le\lfloor n/2\rfloor$ when $\rho=0$); summing over the at most
$1.08 n+1$ choices of $t$ adds only $o(1)$ to the exponent. Put
$s:=|t|/n$. Recall that on any list with legal labels, the $2$-exponents
$A_i+2-b_i=S_i+2-b_0$ of the terms of $C=\sum_{i<n}3^{n-1-i}2^{A_i+2-b_i}$
are strictly increasing in $i$. Hence for any $0<q<n$, every term
$i\ge q$ has $2$-exponent at least $A_q+2-b_q\ge A_q$; whenever
$0<A_q\le A_n$, reducing $D_- w=P U+C^-$ modulo $2^{A_q^-}$ (or
$D_+ V=P w+C^+$ modulo $2^{A_q^+}$) eliminates both $D_- w$ (or $D_+ V$)
and all terms $i\ge q$, fixing $U\bmod 2^{A_q^-}$ (or $w\bmod 2^{A_q^+}$)
from the labels on $[0,q]$ (since $P$ is odd). Likewise, modulo
$3^{n-q}$, $P=3^n$ and every term $i<q$ of $C$ (carrying $3^{n-1-i}$
with $n-1-i\ge n-q$) vanish, while $D_-$ and $D_+$ are invertible modulo
$3^{n-q}$, so the labels on $[q,n]$ fix $w\bmod 3^{n-q}$ (from
$D_- w\equiv C^-\pmod{3^{n-q}}$) or $V\bmod 3^{n-q}$ (from
$D_+ V\equiv C^+\pmod{3^{n-q}}$). Note that for every $q\in[0.3 n, 0.72 n]$,
$E\le\varepsilon_0 n\le n/40$ ensures both $A_q\ge q\alpha-E>0$ and
$A_n-A_q\ge (n-q)\alpha-2E>0$ for large $n$, with
$2^{A_q}\ge 3^q 2^{-E}=P^{q/n-\varepsilon_0/\alpha}$.

- **Case 1 ($0\le t\le s_0 n$, $p=\lceil(n-t)/2\rceil$):** Take a record
  of past labels on $[0,p]$ and future labels on $[0,p+t]$. Since
  $s_0<0.36$, we have $p\in[0.32 n,0.51 n]$ and
  $p+t\in[0.49 n,0.69 n]$ for large $n$. Thus past $[0,p]$ fixes
  $U\bmod M_0$ with $M_0=2^{A_p^-}$ and future $[0,p+t]$ fixes
  $w\bmod M_1$ with $M_1=2^{A_{p+t}^+}$ ($M_2=1$). Since $2p+t\ge n$,
  $M=M_0 M_1\ge P^{(2p+t)/n-2\varepsilon_0/\alpha}\ge P^{1-\eta/6}$, so
  clause (a) gives at most $P^{\eta_1}(1+P/M)\le 2 P^{\eta/3}$ triples
  per record. To count records: choose past labels on $[0,p]$
  ($\le 3\cdot 2^{h p} P^{\eta/6}$), future labels on $[0,t]$
  ($\le 3\cdot 2^{h t} P^{\eta/6}$, fixing $b_t^+$), and match future
  labels on $[t,t+p]$ to past exponents on $[0,p)$ within $\rho p$
  misses ($\le 2^{c(\rho)p}$). Multiplying by triples per record gives
  at most $18\cdot 2^{h(p+t)+c(\rho)p} P^{2\eta/3} \le P^{E_1(s,\rho)+\eta}$
  distinct triples for large $n$, where

  $$
  E_1(s,\rho) := \frac{\frac{1+s}{2}h + \frac{1-s}{2}c(\rho)}{\alpha}.
  $$

- **Case 2 ($s_0 n < t\le 0.54 n$, $p=n-t$):** Take a record of past
  labels on $[0,n-t]$ and future labels on $[t,n]$. Since
  $n-t\in[0.46 n, 0.67 n]$, past $[0,n-t]$ fixes $U\bmod M_0$ with
  $M_0=2^{A_{n-t}^-}\ge P^{1-s-\varepsilon_0/\alpha}$, and future
  $[t,n]$ fixes $V\bmod M_2$ with $M_2=3^{n-t}=P^{1-s}$ ($M_1=1$).
  Hence $M=M_0 M_2\ge P^{2(1-s)-\varepsilon_0/\alpha}$, and clause (a)
  gives at most $2 P^{\max(0,2s-1)+\eta/3}$ triples per record. Choose
  past labels on $[0,n-t]$ ($\le 3\cdot 2^{h(n-t)} P^{\eta/6}$),
  $b_t^+\in\{0,1,2\}$ ($3$ choices), and match future labels on $[t,n]$
  within $\rho(n-t)$ misses ($\le 2^{c(\rho)(n-t)}$). Multiplying gives
  at most $P^{E_2(s,\rho)+\eta}$ triples for large $n$, where

  $$
  E_2(s,\rho) := \max(0,2s-1) + (1-s)\frac{h+c(\rho)}{\alpha}.
  $$

- **Case 3 ($-s_0 n\le t<0$, $u=-t$, $p=\lceil(n-u)/2\rceil$):** Swap
  past and future in Case 1: future $[0,p]$ fixes $w\bmod M_1=2^{A_p^+}$
  and past $[0,p+u]$ fixes $U\bmod M_0=2^{A_{p+u}^-}$ ($M_2=1$), giving
  $M=M_0 M_1\ge P^{1-\eta/6}$, and choosing future $[0,p]$, past
  $[0,u]$, and matching past $[u,u+p]$ to future $[0,p)$ gives the same
  bound $P^{E_1(s,\rho)+\eta}$.

- **Case 4 ($-0.54 n\le t<-s_0 n$, $u=-t$):** Take a record of past
  suffix $[u,n]$ (fixing $w\bmod 3^{n-u}$) and future prefix $[0,n-u]$
  (fixing $w\bmod 2^{A_{n-u}^+}$). Since $\gcd(3^{n-u},2^{A_{n-u}^+})=1$,
  together they fix $w\bmod M_1=3^{n-u}2^{A_{n-u}^+}\ge P^{2(1-s)-\varepsilon_0/\alpha}$
  ($M_0=M_2=1$). Clause (a) gives at most $2 P^{\max(0,2s-1)+\eta/3}$
  triples per record, and choosing future $[0,n-u]$, $b_u^-\in\{0,1,2\}$,
  and matching past $[u,n]$ within $\rho(n-u)$ misses gives the identical
  bound $P^{E_2(s,\rho)+\eta}$.

### Optimization over $s$

Because $h=136/120>c(\rho)$ for $\rho\le 9/1000$, $E_1(s,\rho)$ is
linear and strictly increasing in $s\in[0,s_c(\rho)]$. Because
$0<(h+c(\rho))/\alpha<2$ for $\rho\le 9/1000$, $E_2(s,\rho)$ is strictly
decreasing on $[s_c(\rho),1/2]$ and strictly increasing on $[1/2,0.54]$.
Furthermore $E_1(s_c(\rho),\rho)=E_2(s_c(\rho),\rho)$ by solving
$\frac{1+s}{2}h+\frac{1-s}{2}c(\rho)=(1-s)(h+c(\rho))$ for $s=s_c(\rho)$.
Hence the maximum of the piecewise exponent over $s\in[0,0.54]$ is
$\max(E_1(s_c(\rho),\rho),\,E_2(0.54,\rho))$. `evidence/main.py`
certifies in 100-digit decimal arithmetic that:

- at $\rho=0$: $s_c(0)=1/3$ and
  $\gamma_{\mathrm{shift}}(0)=E_1(1/3,0)=\frac{2}{3}\cdot\frac{136}{120\alpha}\in(0.47670248,0.47670249)<1/2$;
- at $\rho=9/1000$: $s_c(9/1000)\in(0.34923653,0.34923654)$,
  $E_1(s_c,9/1000)=E_2(s_c,9/1000)\in(0.49944576,0.49944577)<1/2$, and
  $E_2(54/100,9/1000)\in(0.433039,0.433040)<E_1(s_c,9/1000)$;
- at $\rho=8/1000$: $s_c(8/1000)\in(0.34776340,0.34776341)$,
  $E_1(s_c,8/1000)\in(0.49733903,0.49733904)<1/2$, and
  $E_2(54/100,8/1000)<E_1(s_c,8/1000)$.

Because each triple $(U,w,V)$ uniquely determines $w$, $C^-=D_- w-P U$,
$C^+=D_+ V-P w$, and $\Delta=C^+-m C^-$, the same upper bound holds for
distinct midpoints $w$ and distinct differences $\Delta$. Summing over
all $O(n)$ shifts $t$ finishes clause (b). $\square$

## 3. Proof of clause (c): consequence for an eightfold square-root witness

Fix $c>0$ and $\kappa>0$. Put
$\sigma':=\bigl(\frac{1}{2}-\gamma_{\mathrm{shift}}(9/1000)\bigr)/2 > 0$.
Invoke clause (b2) with $\eta=\sigma'/2$ to obtain $\varepsilon_0>0$
and $n_0$. Choose an integer $m'\ge 2/\varepsilon_0$ and a real
$\varepsilon\in(0,1/2]$ small enough that:

- $2 m'\varepsilon \le \varepsilon_0$ and $m'\varepsilon\le 2$, and
- $\rho_1(m',\varepsilon)\le \sigma'\alpha/4$,

where $\rho_1(m',\varepsilon)$ is the advance-list count rate of
[[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_proof|L13569 Lemma 5.2]]
(which tends to $0$ as $m'\to\infty$ and $m'\varepsilon\to 0$). Put
$\varepsilon_1:=\min(1/8,\varepsilon_0/2)$.

Now run the exact kept-window setup of `L13569` section 11 on a stretch
of $N\ge c\sqrt{X}$ pairwise distinct odd values with $D_0\le\delta N$
(with $n_{\max}=\lceil\log_3(8X)\rceil$):

- As proved in `L13569` section 11, all values of the stretch except at
  most $D_0 + 2 n_{\max} + X^{1/4} + C_4(D_0+\log_2 X)$ (where
  $C_4=160/\varepsilon_1+40/\varepsilon$) lie in $U$, exceed $X^{1/4}$,
  have index $n_{\max}\le i\le q-n_{\max}$, and possess a **kept window**
  $y_{i-n},\dots,y_{i+n}$ of clock $n=\lceil\log_3(8Y)\rceil$ (where
  $Y$ is the power of $2$ with $Y\le y_i<2Y$).
- For every kept window at sufficiently large $X$:
  1. $n\ge\frac{1}{4}\log_3 X\ge n_0$;
  2. the window yields a passing midpoint $w=2^{2-b}y_i\in[1,P]$ with
     witness labels whose exponents $e^-_j,e^+_j$ are the orbit's
     halving exponents and whose list deviation obeys
     $E\le \varepsilon_1 n + 6 \le \varepsilon_0 n$;
  3. by `L13569` Lemma 5.1–5.2, cutting each half (past and future) into
     consecutive blocks of length $m'$ leaves at most
     $m'\varepsilon n + m'\le 2 m'\varepsilon n \le \varepsilon_0 n$
     sites inside marked blocks or the final partial block, while the
     remaining at most $n/m' < \varepsilon_0 n$ unmarked blocks are
     clean phase runs;
  4. for a fixed dyadic scale $Y$, the kept windows of values in
     $[Y,2Y)$ generate at most $2^{2\rho_1(m',\varepsilon)n}$ pairs of
     advance lists $(a^-,a^+)$.
- For each such pair of advance lists, clause (b2) bounds the distinct
  passing midpoints $w$ whose past and future halving exponents agree at
  some shift $|t|\le\lfloor 0.54 n\rfloor$ within rate $\rho=9/1000$ by
  at most $P^{\gamma_{\mathrm{shift}}(9/1000)+\sigma'/2}$. Because $y_i$
  is the odd part of $w$, distinct values $y_i$ give distinct midpoints
  $w$. Thus the kept-window values in $[Y,2Y)$ with shifted agreement
  number at most

  $$
  2^{2\rho_1(m',\varepsilon)n}\cdot P^{\gamma_{\mathrm{shift}}(9/1000)+\sigma'/2}
  \le P^{\sigma'/2}\cdot P^{1/2-3\sigma'/2}
  = P^{1/2-\sigma'} \le (24 Y)^{1/2-\sigma'}.
  $$

- Summing over all powers of $2$, $Y\le X$, contributes at most
  $4(24 X)^{1/2-\sigma'}$. Adding the non-kept, boundary, outside-$U$,
  and small values bounds the total shifted-agreeing values in the
  stretch by

  $$
  D_0 + 2 n_{\max} + X^{1/4} + C_4(D_0+\log_2 X) + 4(24 X)^{1/2-\sigma'}.
  $$

Taking $\delta=\kappa/(2(1+C_4))$ and $X_0$ sufficiently large makes
this sum at most $\kappa N$. Because $\kappa>0$ is arbitrary, in any
witness stretch ($D_0=o(N)$) at most $o(N)$ values satisfy shifted
agreement within rate $9/1000$ at any shift $|t|\le\lfloor 0.54 n\rfloor$;
combining with the at least $N/20$ depth-one pd visits kept by
`L13569 (b2)` yields the final assertion. $\square$
