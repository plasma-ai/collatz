---
name: theory/g2_divergence/L13590_width8_separate_moment_lp_wall/_proof
desc: |
  Unconditional proof of L13590: exact finite verification of the five
  width-8 certificates and the universal separate-moment L^p wall for all
  m >= 2, p_1, ..., p_m >= 2, and clocks c = k/n >= 1 via bridge chaining,
  Fejer probability-weight Jensen, and 2^133 > 3^80.
tags: []
sources: []
created: 2026-12-07T09:20:00Z
updated: 2026-12-07T09:24:43Z
---

# theory/g2_divergence/L13590_width8_separate_moment_lp_wall/_proof

[[theory/g2_divergence/L13590_width8_separate_moment_lp_wall/_index|..]]

***

This proof is completely self-contained, unconditional, and effective
(`depends_on: []`).

## 1. Proof of clause (a): finite width-8 certificates

For any positive integer $m$, the phase advance sequence
$a_i(\phi)=\lfloor\phi+(i+1)\alpha\rfloor-\lfloor\phi+i\alpha\rfloor$
($0\le i<m$) is a function of $\phi\bmod 1$ whose jumps occur exactly at
the $m+1$ distinct rational-power cuts
$u_j=3^{-j}2^{-\lfloor\log_2(3^{-j})\rfloor}\in[1,2)$ ($0\le j\le m$,
representing $2^{\phi_j}$). Sorting these $m+1$ cuts partitions $[1,2)$
into $m+1$ exact rational half-open cells $[u_k,u_{k+1})$ on each of
which $(a_0,\dots,a_{m-1})$ is constant (verified in `evidence/main.py`
at both the left endpoint and the exact rational midpoint of every cell).

- **Cert 1a and 1b ($m=120$):** On each of the 121 cells, exact integer
  dynamic programming over the three states $b\in\{0,1,2\}$ with legal
  transitions $b'<b+a_i$ counts:
  - the `L13504` words of length 120 ($120$ labels $b_0,\dots,b_{119}$
    obeying $119$ edges $a_0,\dots,a_{118}$): maximum is
    `61220948552381401735666091593080771546435` at cell 48, strictly
    below $2^{136}$;
  - unconstrained label strings on 120 edges ($121$ labels
    $b_0,\dots,b_{120}$): maximum is
    `150419736365798555372543499204484753628919` at cell 98, strictly
    above $2^{136}$;
  - tied bridges ($121$ labels with $b_0=b_{120}=1$ obeying all 120
    edges): minimum is `12527248470280220602622019860835545288547` at
    cell 47, strictly above $2^{133}$.
- **Cert 2 ($E_6\bmod 729$):** At phase $0$ ($2^\phi=1$), the first 6
  advances are $(1,2,1,2,1,2)$ with partial sums $A=(0,1,3,4,6,7,9)$.
  Exhaustive enumeration of all $3^6=729$ tuples $(b_0,\dots,b_5)$ with
  $b_6=1$ and $a_i+b_i-b_{i+1}\ge1$ yields $117$ legal strings whose
  charts $\sum_{i=0}^5 3^{5-i} 2^{A_i+2-b_i}\bmod 729$ occupy $85$
  distinct residues with maximum circular gap $36$.
- **Cert 3 ($E_3$ at length 24):** For any length-$m$ advance sequence,
  the additive energy modulo $3^m$ of length-$m$ `L13504` word charts
  counts quadruples $(w_1,w_2,w_3,w_4)$ of legal length-$m$ words with
  $C(w_1)+C(w_2)\equiv C(w_3)+C(w_4)\pmod{3^m}$. Writing tolls
  $t(b)=2^{2-b}\in\{4,2,1\}$ and
  $\Delta_i=(t(b^{(1)}_i)+t(b^{(2)}_i))-(t(b^{(3)}_i)+t(b^{(4)}_i))$,
  the congruence modulo $3^m$ is equivalent to the right-to-left integer
  carry recursion $H_m=0$, $H_i=(2^{a_i}H_{i+1}-\Delta_i)/3\in\mathbb Z$
  for $i=m-1,m-2,\dots,0$ (where $H_0=0$ counts exact equality $E_0$,
  and arbitrary integer $H_0$ counts congruence modulo $3^m$, i.e. $E_3$).
  Grouping $(b^{(1)}_i,b^{(2)}_i)$ and $(b^{(3)}_i,b^{(4)}_i)$ into
  unordered pairs with multiplicities $1$ or $2$, `evidence/main.py`
  first cross-checks this exact integer carry DP against brute-force
  enumeration on all 6 phase cells of length 5 (exact match on both $E_0$
  and $E_3$ on every cell), and then evaluates all 25 cells of length 24,
  obtaining maximum $E_3=$ `26847530972192675755981` $<2^{75}$ at cell 19.
- **Cert 4 and Cert 5:** `evidence/main.py` verifies the exact integer
  inequality $2^{361}\cdot 100^{300} < 3^{300}\cdot 7^{21}\cdot 93^{279}$,
  computes all five constants in 100-digit decimal arithmetic, and
  reproduces every entry of the 10-row small-cases table by exact integer
  enumeration of past and future legal labels, depth tests, disagreement
  tests, pass congruences, and relaxed-pass congruences. $\square$

## 2. Proof of clause (b): universal separate-moment $L^p$ wall

### Step 1. Uniform bridge lower bounds on every sub-interval

Let $r\ge0$ be an integer and let $I=[s,s+r)$ be any sub-interval of a
clean phase record of advances $a_i\in\{1,2\}$. Partition $I$ into
$q:=\lfloor r/120\rfloor$ consecutive length-120 blocks
$[s+120\ell,s+120(\ell+1))$ ($0\le\ell<q$) followed by a remainder
interval of length $r':=r-120q\in[0,120)$.

Because each length-120 block of a phase advance list is itself a phase
advance list of length 120 (at shifted phase $\phi+(s+120\ell)\alpha\bmod 1$),
Cert 1b gives strictly more than $2^{133}$ tied bridges ($1\to 1$) on
each of the $q$ blocks. On the remainder of length $r'$, every advance
satisfies $a_i\ge1$, so the constant-1 path $b\equiv 1$ satisfies
$1<1+a_i$ on every edge and provides at least one tied $1\to 1$ bridge.
Concatenating independent $1\to 1$ bridges across the $q$ blocks and the
remainder produces at least

$$
(2^{133})^{\lfloor r/120\rfloor} \ge 2^{\frac{133}{120}r - 133} = 2^{h r - 133}
$$

distinct tied label strings on $I$. Applying this bound to each piece
$I_j$ gives $W_j\ge 2^{h r_j-133}$ for $1\le j\le m$. Likewise, the
complement $[0,k)\setminus\bigcup_{j=1}^m I_j$ consists of at most
$m+1$ disjoint intervals of total length $k-\sum_{j=1}^m r_j$; tying
every endpoint to label $1$ matches the tied endpoints of all $I_j$ and
yields

$$
\mathrm{Ex} \ge \prod_{t} 2^{h \ell_t - 133}
\ge 2^{h\left(k - \sum_{j=1}^m r_j\right) - 133(m+1)}.
$$

### Step 2. Zero-frequency main-term floor (b1)

For every $1\le j\le m$, $\phi_j(0)=W_j^{-1}\sum_{u\in\mathcal W_j}1=1$.
Keeping only the $\xi=0$ term in each factor (valid for every $p_j>0$)
gives
$(\frac{1}{H_0}\sum_{|\xi|<H_0}|\phi_j(\xi)|^{p_j})^{1/p_j}\ge H_0^{-1/p_j}$.
Multiplying over $1\le j\le m$ and using $\sum_{j=1}^m 1/p_j=1$, Step 1,
$2^h = 3^{\delta_8}$, $H_0=3^{k-n}$, and $Y=3^n$ gives

$$
\mathcal B \ge \frac{\mathrm{Ex}\cdot\prod_{j=1}^m W_j}{H_0}
\ge 2^{-133(2m+1)}\frac{2^{h k}}{3^{k-n}}
= 2^{-133(2m+1)} 3^{n - k + k\delta_8}
= 2^{-133(2m+1)} Y^{1 - c(1-\delta_8)}.
$$

### Step 3. Fejér probability-weight Parseval floor (b2)

Recall the nonnegative Fejér kernel
$K_{H_0}(x)=\sum_{|\xi|<H_0}(1-|\xi|/H_0)e(\xi x)\ge0$ with
$K_{H_0}(0)=H_0$, and define weights
$w(\xi):=\frac{1}{H_0}(1-|\xi|/H_0)$ for $|\xi|<H_0$. These weights
satisfy $0\le w(\xi)\le 1/H_0$ and form a probability distribution:

$$
\sum_{|\xi|<H_0} w(\xi)
= \frac{1}{H_0}\left(1 + 2\sum_{\xi=1}^{H_0-1}\frac{H_0-\xi}{H_0}\right)
= \frac{1}{H_0}\left(1 + \frac{2}{H_0}\cdot\frac{(H_0-1)H_0}{2}\right) = 1.
$$

Because $p_j\ge2$, $x\mapsto x^{p_j/2}$ is convex on $[0,\infty)$, so
replacing $1/H_0$ by $w(\xi)\le 1/H_0$ and applying Jensen's inequality
followed by the Fejér expansion (and dropping nonnegative off-diagonal
terms $u\ne u'$) yields, for every $1\le j\le m$,

$$
\left(\frac{1}{H_0}\sum_{|\xi|<H_0}|\phi_j(\xi)|^{p_j}\right)^{1/p_j}
\ge \left(\sum_{|\xi|<H_0} w(\xi)|\phi_j(\xi)|^{p_j}\right)^{1/p_j}
\ge \left(\sum_{|\xi|<H_0} w(\xi)|\phi_j(\xi)|^2\right)^{1/2}
$$

$$
= \left(\frac{1}{H_0 W_j^2}\sum_{u,u'\in\mathcal W_j}
  K_{H_0}\!\bigl(\theta_j(C(u)-C(u'))\bigr)\right)^{1/2}
\ge \left(\frac{W_j H_0}{H_0 W_j^2}\right)^{1/2} = W_j^{-1/2}.
$$

Substituting into $\mathcal B$, applying Step 1, and using
$\sum_{j=1}^m r_j\le k$ gives

$$
\mathcal B \ge \mathrm{Ex}\cdot\prod_{j=1}^m W_j^{1/2}
\ge 2^{h(k-\sum r_j)-133(m+1)}\cdot 2^{\frac{h}{2}\sum r_j-\frac{133}{2}m}
= 2^{h k - \frac{h}{2}\sum r_j - 133(3m/2+1)}
\ge 2^{\frac{h}{2}k - 133(3m/2+1)}
= 2^{-133(3m/2+1)} Y^{c\delta_8/2}.
$$

### Step 4. Universal clock-free wall (b3) and `(L)` specialization (b4)

Because $2^{-133(3m/2+1)}\ge 2^{-133(2m+1)}$, bounds (b1) and (b2) give
$\mathcal B\ge 2^{-133(2m+1)} Y^{\max(f_1(c), f_2(c))}$ for every
$c\ge1$, where $f_1(c):=1-c(1-\delta_8)$ is strictly decreasing in $c$
(as $\delta_8<1$) and $f_2(c):=c\delta_8/2$ is strictly increasing in
$c$. They intersect uniquely at

$$
1 - c^*(1-\delta_8) = \frac{c^*\delta_8}{2}
\iff c^*\left(1 - \frac{\delta_8}{2}\right) = 1
\iff c^* = \frac{2}{2-\delta_8},
$$

where both equal $\delta_8/(2-\delta_8) = 133/(240\alpha - 133)$. Hence
$\max(f_1(c),f_2(c))\ge \delta_8/(2-\delta_8)$ for every $c\ge1$.
Moreover,

$$
\frac{\delta_8}{2-\delta_8} > \frac{1}{2}
\iff 2\delta_8 > 2 - \delta_8
\iff \delta_8 > \frac{2}{3}
\iff \frac{133}{120\alpha} > \frac{2}{3}
\iff 133 > 80\alpha
\iff 2^{133} > 3^{80},
$$

which holds in exact integer arithmetic (verified in `evidence/main.py`,
where $2^{133}/3^{80}>73$).

Finally, under condition `(L)` with $m=p\ge2$ pieces covering $[0,k)$
($\sum_{j=1}^p r_j=k$) and $r_j\le k-n+o(n)$, summing over $j$ gives
$k\le p(k-n)+o(n)$, hence $(p-1)k\ge pn-o(n)$ and $c\ge p/(p-1)-o(1)$.
At $c=p/(p-1)$, $f_1(c)=(p\delta_8-1)/(p-1)$ and
$f_2(c)=p\delta_8/(2(p-1))$ (at $p=4$, $(4\delta_8-1)/3\in(0.59904063,0.59904064)$
and $2\delta_8/3\in(0.46618698,0.46618699)$). Because
$c^*\in(1.53761050,1.53761051)$, every $p\ge3$ satisfies
$p/(p-1)\le 3/2<c^*$, so $\min_{c\ge p/(p-1)}\max(f_1(c),f_2(c))=\delta_8/(2-\delta_8)$,
whereas for $p=2$, $p/(p-1)=2>c^*$, so the minimum occurs at $c=2$ with
value $f_2(2)=\delta_8$. $\square$
