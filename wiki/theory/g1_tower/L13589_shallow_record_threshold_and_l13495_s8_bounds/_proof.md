---
name: theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/_proof
desc: |
  Self-contained proof of L13589: drop telescope, shift-invariant word law
  under H1, transfer-matrix Perron equation (R) and Gibbs bound (PR),
  sharpened rational witness at r = 4, exact integer disjoint-CRT
  counterexamples for m = 1..6 (B_0 > 1433), and universal expectation
  bound 2^(B - (41/50) k).
tags: []
sources: []
created: 2026-12-07T09:15:00Z
updated: 2026-12-07T09:24:43Z
---

# theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/_proof

[[theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/_index|..]]

***

This proof is completely self-contained (`depends_on: []`).

## 1. Orbit lemmas and the drop telescope

Let $T(x)=x/2$ for even $x\ge1$ and $T(x)=(3x+1)/2$ for odd $x\ge1$,
with $x_t=T^t(n)$, $w_t=x_t\bmod 2\in\{0,1\}$, and $d_t=v_2(x_t+1)$. Put
$\alpha=\log_2 3$ and $p=1/\alpha$.

**Lemma 1.1 (Basic orbit identities).**

1. *(Run law):* If $d_t\ge1$, then $x_t$ is odd and $d_{t+1}=d_t-1$; by
   induction, if $d_t\ge r\ge1$, then $w_t=w_{t+1}=\dots=w_{t+r-1}=1$.
2. *(One-frequency on bounded intervals):* On any interval
   $I=[a,a+N)$ with all $x_t\le X$ ($X\ge1$), letting
   $O(I)=\sum_{t\in I} w_t$, we have
   $|O(I)-p N|\le p\log_2((3X+1)/2) + \log_2(1+1/(3x_{\min}))\cdot O(I)$;
   moreover on a divergent orbit ($x_t\to\infty$), for any fixed
   $\varepsilon>0$ and all sufficiently large $t_0$ (with
   $x_t\ge t_\varepsilon$ for $t\ge t_0$),
   $(p-\varepsilon)N - p\log_2((3X+1)/2)\le O(I)\le p(N+\log_2((3X+1)/2))$
   whenever $a\ge t_0$.
3. *(Weight-$\mu$ score and drop telescope):* For every
   $\mu\in(0,3/2]$, the maximum $D^\mu_t=\max_{h\ge0}(\mu d_{t+h}-h)$
   is attained and satisfies $0\le D^\mu_t\le \mu\log_2(x_t+1)$.
   Furthermore $D^\mu_t=\max(\mu d_t, D^\mu_{t+1}-1)$, and the drop
   $e^\mu_t:=D^\mu_t+1-D^\mu_{t+1}=\max(0,\mu d_t+1-D^\mu_{t+1})$ obeys
   $0\le e^\mu_t\le 1+\mu$ (and $e^\mu_t\le 1$ when $x_t$ is even).
   Consequently, on any interval $I=[a,a+N)$ with all $x_t\le X$,

   $$
   \sum_{t\in I} e^\mu_t = N + D^\mu_a - D^\mu_{a+N}
   \ge N - \mu\log_2\!\left(\frac{3X+3}{2}\right).
   $$

4. *(Weight-$3/2$ pd density):* Applying the same recursion to
   $D_t:=2 D^{3/2}_t = \max_{h\ge0}(3 d_{t+h}-2h)$ shows that
   $D_t+2-D_{t+1}$ is $0$ when $t$ is not pd (i.e. $D_t>3d_t$) and at
   most $5$ when $t$ is pd, so
   $5\,\#\mathrm{pd}(I)\ge 2N - 3\log_2((3X+3)/2)$ on any interval $I$
   of length $N$ with all $x_t\le X$.

*Proof.* (1) If $d_t\ge1$, $x_t+1$ is even so $x_t$ is odd and
$x_{t+1}+1=(3x_t+3)/2=\frac{3}{2}(x_t+1)$, giving $d_{t+1}=d_t-1$.

(2) At every step $t$, $x_{t+1}/x_t = 3^{w_t}(1+w_t/(3x_t))/2$. Taking
$\log_2$ and summing over $I=[a,a+N)$ gives
$\log_2(x_{a+N}/x_a) = \alpha O(I) - N + \sum_{t\in I} w_t\log_2(1+1/(3x_t))$.
Since $1\le x_a\le X$ and $1\le x_{a+N}\le (3X+1)/2$, the left side lies
in $[-\log_2 X, \log_2((3X+1)/2)]$. Because the error sum is nonnegative,
$\alpha O(I)\le N+\log_2((3X+1)/2)$, giving the upper bound; on a
divergent orbit, $w_t\log_2(1+1/(3x_t))\to 0$ as $t\to\infty$, giving
the lower bound.

(3) For odd $x\ge1$, $T(x)+1=\frac{3}{2}(x+1)$; for even $x\ge2$,
$T(x)+1=x/2+1<\frac{3}{2}(x+1)$. By induction,
$2^{d_{t+h}}\le x_{t+h}+1\le (3/2)^h(x_t+1)$, so
$\mu d_{t+h}-h\le \mu\log_2(x_t+1)-(1-\mu(\alpha-1))h$. Since
$\alpha-1<0.585<2/3$ and $\mu\le 3/2$, we have $1-\mu(\alpha-1)>0.12>0$,
so $\mu d_{t+h}-h\to-\infty$ as $h\to\infty$. Thus the maximum is
attained and lies in $[0,\mu\log_2(x_t+1)]$. Separating $h=0$ from
$h\ge1$ gives $D^\mu_t=\max(\mu d_t,D^\mu_{t+1}-1)$, hence
$e^\mu_t=\max(0,\mu d_t+1-D^\mu_{t+1})\ge0$. If $x_t$ is even then
$d_t=0$ and $1-D^\mu_{t+1}\le1$; if $x_t$ is odd then $d_t\ge1$ and
by (1) $D^\mu_{t+1}\ge \mu d_{t+1}=\mu(d_t-1)$, so
$\mu d_t+1-D^\mu_{t+1}\le 1+\mu$. Summing $e^\mu_t$ over $I$ telescopes
to $N+D^\mu_a-D^\mu_{a+N}$, and $x_{a+N}\le(3X+1)/2$ gives the stated
lower bound.

(4) Identical to (3) scaled by $2$ at $\mu=3/2$, noting that
$D_t+2-D_{t+1}=0$ whenever $D_t>3d_t$ (since then $D_t=D_{t+1}-2$).
$\square$

## 2. Proof of clause (a)

### Step 1. Shift-invariant word law under `H1`

Let $x_t=T^t(n)$ be a divergent orbit satisfying `H1`. Suppose $I_i=[a_i,a_i+N_i)$
is a sequence of intervals with values at most $X_i\ge 2$,
$B_i=\lceil\log_2(X_i+1)\rceil$, $N_i\to\infty$, and
$(\log_2 N_i)/B_i\to\sigma>0$ (note $B_i=O(\log N_i)$). Since a
divergent orbit takes distinct values, $a_i+N_i\to\infty$, and on any
fixed prefix $[0,T_0)$ the proportion of times in $I_i$ is at most
$T_0/N_i\to 0$.

For each $i$, let $m_i$ be the probability measure on $\{0,1\}^{\mathbb Z_{\ge0}}$
obtained by choosing $t\in I_i$ uniformly at random and reading the
infinite parity word $(w_{t+j})_{j\ge0}$. By compactness of
$\{0,1\}^{\mathbb Z_{\ge0}}$ in the product topology, pass to a
subsequence along which $m_i\to m$ weakly (on every cylinder set) and
$Z^\mu_r(I_i)$ converges. Because $m_i$ is shifted by one step on $I_i$
up to two boundary points (total variation at most $2/N_i\to0$), the
limit measure $m$ is shift-invariant. It satisfies three properties:

1. *(One-frequency $p$):* By Lemma 1.1(2) applied to $I_i\cap[t_\varepsilon,\infty)$
   and $\log_2 X_i/N_i\to0$, $m([1])=\lim_i O(I_i)/N_i=p$.
2. *(All-one atom at least $2/5$):* Fix any integer $\ell\ge1$. By `H1`,
   only finitely many pd times $c_\ell$ have $d_t<\ell$. Every pd time
   with $d_t\ge\ell$ starts $1^\ell$ by Lemma 1.1(1). By Lemma 1.1(4),
   $m_i([1^\ell])\ge (\#\mathrm{pd}(I_i)-c_\ell)/N_i \ge 2/5 - O((\log X_i + c_\ell)/N_i)$,
   so $m([1^\ell])\ge 2/5$ for every $\ell\ge1$. By monotone continuity,
   $m(\{1^\infty\})=\lim_{\ell\to\infty} m([1^\ell])\ge 2/5$.
3. *(Kolmogorov–Sinai entropy rate $h(m)\ge\sigma$):* For any fixed
   $L\ge1$, partition $B_i$ into $q_i=\lfloor B_i/L\rfloor$ blocks of
   length $L$ plus a remainder $s_i<L$. Because the $N_i$ values $x_t$
   ($t\in I_i$) are distinct integers in $[1,2^{B_i})$, their parity
   words of length $B_i$ are pairwise distinct (as $2^{B_i}T^{B_i}(x)=3^{O}x+C_w$
   determines $x\bmod 2^{B_i}$ uniquely). Letting $W_i$ be the length-$B_i$
   parity word at a uniform $t\in I_i$, subadditivity of Shannon entropy
   gives

   $$
   \log_2 N_i = H(W_i) \le \sum_{j=0}^{q_i-1} H(W_i|_{[jL,(j+1)L)}) + s_i.
   $$

   The marginal distribution of $W_i|_{[jL,(j+1)L)}$ differs from $m_i$'s
   length-$L$ marginal in total variation by at most $2 B_i/N_i\to 0$,
   so dividing by $B_i$ and taking $i\to\infty$ gives
   $\sigma\le \frac{1}{L} H_m(\text{length-}L\text{ cylinder})$. Taking
   $L\to\infty$ yields $h(m)\ge\sigma$.

### Step 2. Transfer matrix, Perron equation `(R)`, and Gibbs bound `(PR)`

Fix an integer $r\ge2$ and reals $b>0$, $v\in(0,1)$. Define a
nonnegative $r\times r$ matrix $M$ on states $\{0,1,\dots,r-1\}$ (the
current $1$-run length capped at $r-1$):

- from every state $h\in\{0,\dots,r-1\}$, reading a $0$ transitions to
  state $0$ with weight $b$;
- from state $h\in\{0,\dots,r-2\}$, reading a $1$ transitions to state
  $h+1$ with weight $v$;
- from state $r-1$, reading a $1$ stays at state $r-1$ with weight $1$.

For $\lambda>1$, the right-eigenvector system $M u=\lambda u$ normalized
by $u_0=1$ reads $\lambda u_{r-1}=b+u_{r-1}$ (so $u_{r-1}=b/(\lambda-1)$)
and $\lambda u_h=b+v u_{h+1}$ for $0\le h\le r-2$. Unrolling backward
from $h=0$ yields $u_0=1$ if and only if

$$
\text{(R)}\qquad \Phi(\lambda) := \sum_{h=0}^{r-2}\frac{b v^h}{\lambda^{h+1}} +
\frac{b(v/\lambda)^{r-1}}{\lambda-1} = 1.
$$

On $(1,\infty)$, $\Phi(\lambda)$ is continuous and strictly decreasing
with $\lim_{\lambda\to 1^+}\Phi(\lambda)=+\infty$ and
$\lim_{\lambda\to\infty}\Phi(\lambda)=0$, so `(R)` has a unique root
$\lambda>1$. Moreover, the corresponding eigenvector $u=(u_0,\dots,u_{r-1})$
has strictly positive entries ($u_h>0$ for all $h$). For any word
$w=(w_0,\dots,w_{L-1})\in\{0,1\}^L$, let $\omega(w)$ be its path weight
starting from state $0$ (each $0$ has weight $b$, each $1$ among the
first $r-1$ ones of its run has weight $v$, and every later $1$ in a run
has weight $1$). Since $u_h\ge u_{\min}>0$ for all $h$, summing over all
words of length $L$ gives

$$
Z_L := \sum_{w\in\{0,1\}^L} \omega(w)
= \mathbf{e}_0^\top M^L \mathbf{1}
\le \frac{u_0}{u_{\min}} \lambda^L = O(\lambda^L).
$$

Now let $\nu$ be any shift-invariant probability measure on
$\{0,1\}^{\mathbb Z_{\ge0}}$. Applying Gibbs' inequality to the
length-$L$ marginal $\nu_L$ against the probability distribution
$q_L(w):=\omega(w)/Z_L$ gives

$$
H(\nu_L) \le \log_2 Z_L - \sum_{w\in\{0,1\}^L} \nu_L(w)\log_2\omega(w).
$$

For each position $j\in[r-1,L)$, the weight factor of $w_j$ inside
$\omega(w)$ is $b$ if $w_j=0$, $1$ if $w_{j-r+1}=\dots=w_j=1$, and $v$
otherwise; only the first $r-1$ positions can differ from this rule
(contributing $O(r)$ in total). Dividing by $L$ and letting $L\to\infty$
yields

$$
h(\nu) \le \log_2\lambda - \nu([0])\log_2 b -
           \bigl(\nu([1])-\nu([1^r])\bigr)\log_2 v.
$$

Apply this bound to the decomposed shift-invariant law $m'$ defined by
$m = f\delta_1 + (1-f)m'$, where $f=2/5$ and $\delta_1$ is the Dirac
mass on $1^\infty$ (which is a probability measure because
$m(\{1^\infty\})\ge 2/5$). By affinity of Kolmogorov–Sinai entropy
($h(\delta_1)=0$), $h(m)=(1-f)h(m')$. Meanwhile
$(1-f)m'([0])=m([0])=1-p$ and
$(1-f)(m'([1])-m'([1^r])) = (m([1])-f)-(m([1^r])-f) = p - F_r$, where
$F_r:=m([1^r])$. Multiplying the Gibbs inequality for $m'$ by $1-f=3/5$
produces

$$
\text{(PR)}\qquad h(m) \le \frac{3}{5}\log_2\lambda - (1-p)\log_2 b -
(p - F_r)\log_2 v.
$$

### Step 3. Drop bound `(DR)` and clauses (a1)–(a2)

On each interval $I_i$ of length $N_i$ with all values at most $X_i$,
every time $t\in I_i$ with $d_t\ge r$ starts $1^r$ by Lemma 1.1(1) and
contributes at most $1+\mu$ to $\sum_{t\in I_i} e^\mu_t$ by Lemma 1.1(3).
Subtracting those times from the telescope of Lemma 1.1(3) yields

$$
N_i Z^\mu_r(I_i) = \sum_{t\in I_i,\, d_t<r} e^\mu_t
\ge N_i - \mu\log_2\!\left(\frac{3X_i+3}{2}\right) -
    (1+\mu)\,\#\{t\in I_i : w_t=\dots=w_{t+r-1}=1\}.
$$

Dividing by $N_i$ and taking $i\to\infty$ along the convergent
subsequence gives

$$
\text{(DR)}\qquad \liminf_i Z^\mu_r(I_i) \ge 1 - (1+\mu) F_r.
$$

- **Proof of (a1):** If all values on $I_i$ are at most $C N_i^2$, choose
  a subsequence achieving $\liminf_i Z^\mu_r(I_i)$ and then refine so
  $m_i\to m$ and $(\log_2 N_i)/B_i\to\sigma\ge 1/2$. Then
  $1/2\le\sigma\le h(m)$, so `(PR)` (since $-\log_2 v>0$) rearranges to
  $F_r\le U_r(b,v)$. Substituting into `(DR)` gives
  $\liminf_i Z^\mu_r(I_i)\ge 1-(1+\mu)U_r(b,v)$.
- **Proof of (a2):** Put $\sigma:=\limsup_{X\to\infty}(\log_2 R_n(X))/\log_2 X$.
  If $\sigma=0$, the claim is immediate. Otherwise pick $X_i\to\infty$
  and intervals $I_i$ of lengths $N_i=R_n(X_i)$ below $X_i$ with
  $(\log_2 N_i)/B_i\to\sigma>0$. Passing to a convergent subsequence,
  the upper Banach mean hypothesis gives $\lim_i Z^\mu_r(I_i)\le z_0$, so
  `(DR)` forces $F_r\ge (1-z_0)/(1+\mu)$. Substituting into `(PR)` (using
  $-\log_2 v>0$) gives

  $$
  \sigma \le h(m) \le \frac{3}{5}\log_2\lambda - (1-p)\log_2 b -
  \left(p - \frac{1-z_0}{1+\mu}\right)\log_2 v,
  $$

  which is strictly less than $1/2$ precisely because
  $(1-z_0)/(1+\mu)>U_r(b,v)$.

### Step 4. Certification of the three witnesses

- **$(r,\mu,b,v)=(4,1,1,1/4)$:** Equation `(R)` is
  $1/\lambda + 1/(4\lambda^2) + 1/(16\lambda^3) + 1/(64\lambda^3(\lambda-1))=1$,
  whose unique root above $1$ is certified in `evidence/main.py` in
  100-digit decimal arithmetic to lie in $(1.2710539503,1.2710539504)$
  (strictly below $12711/10000$), giving
  $U_4\in(0.4847373337,0.4847373338)$ and
  $1-2U_4\in(0.0305253324,0.0305253325)$.
- **$(r,\mu,b,v)=(4,1,9055/10000,2874/10000)$:** Certified in 100-digit
  decimal arithmetic in `evidence/main.py` to have
  $\lambda\in(1.2289464014,1.2289464015)$,
  $U_4\in(0.4815630559,0.4815630560)$, and
  $1-2U_4\in(0.03687388,0.03687389)>368/10000$.
- **$(r,\mu,b,v)=(10,6/5,2/3,1/3)$:** Summing the geometric series in
  `(R)` gives

  $$
  \frac{2}{3\lambda}\cdot\frac{1-(3\lambda)^{-9}}{1-(3\lambda)^{-1}} +
  \frac{2(3\lambda)^{-9}}{3(\lambda-1)} = 1
  \iff \frac{2}{3\lambda-1} + (3\lambda)^{-9}\left(\frac{2}{3(\lambda-1)}-\frac{2}{3\lambda-1}\right)=1
  $$

  $$
  \iff \frac{3(\lambda-1)}{3\lambda-1} = (3\lambda)^{-9}\frac{4}{3(\lambda-1)(3\lambda-1)}
  \iff (\lambda-1)^2 = \frac{4}{9}(3\lambda)^{-9}.
  $$

  `evidence/main.py` certifies $\lambda_{10}\in(1.0046536051,1.0046536052)$,
  $U_{10}\in(0.4542133645,0.4542133646)$, and
  $1-\frac{11}{5}U_{10}\in(0.0007305978,0.0007305979)>6/10000$. $\square$

## 3. Proof of clause (b)

Fix $m\in\{1,2,3,4,5,6\}$, put $k=128 m$, and let
$B=\lfloor (1024(m+1)-1)/5\rfloor$, so that
$128\lfloor 5B/1024\rfloor = k$ (explicitly
$B\in\{409,614,819,1023,1228,1433\}$). Choose block-aligned lengths
$d=128 a$ ($0\le a\le m$, $g=k-d$) and $f=128 b$ ($0\le b\le m$,
$r'=k-f$), together with a one-count $o\in[0,g]$ ($j=d+o$) such that:

1. *(Exact injectivity of $w\mapsto C_{1^d w}\bmod 3^j$):* For any
   binary word $w$ of length $g$ with $o$ ones,
   $C_{1^d w}=3^o(3^d-2^d)+2^d C_w$. Moving all $o$ ones of $w$ to the
   right end maximizes $C_w$, giving
   $0\le C_w\le 2^{g-o}(3^o-2^o)$. Whenever $g=0$ or
   $2^{g-o}(3^o-2^o)<3^j$, the residue $C_w\bmod 3^j$ uniquely recovers
   the integer $C_w$, which in turn uniquely recovers $w$ (the exact
   power of $2$ dividing $C_w$ gives the position of the first $1$ of
   $w$, and subtracting its term iterates). Since $\gcd(2^k,3^j)=1$,
   distinct words $w$ of length $g$ and weight $o$ determine
   $\binom{g}{o}$ pairwise distinct residue classes for $x\bmod 3^j$ via
   $2^k x\equiv C_{1^d w}\pmod{3^j}$.

2. *(Disjoint CRT classes mod $2^k 3^j$):* Consider words $v=1^f z$ with
   $|z|=r'=k-f$ and $|z|_1=m_z$. By Terras's bijection, distinct words
   $v\in\{0,1\}^k$ determine pairwise distinct residue classes for
   $x\bmod 2^k$ via $3^{|v|_1}x+C_v\equiv 0\pmod{2^k}$. Since
   $\gcd(2^k,3^j)=1$, whenever $2^k 3^j\le 2^B$, every pair $(w,v)$
   yields a disjoint residue class modulo $2^k 3^j$ containing at least
   $q_{\mathrm{full}}:=\lfloor 2^B/(2^k 3^j)\rfloor\ge 1$ integers in
   $[1,2^B]$.

3. *(Exact integer certificate for $J(u,v)\ge\frac{41}{50}k$):* Since $d$
   and $f$ are multiples of $128$, the first $d/128$ blocks of $u$ and
   the first $f/128$ blocks of $v$ are all-one blocks (each having
   $Q(1^{128})\ge 1/2$), while every other block $z_i$ has
   $Q(z_i)\ge\frac{1}{2}(3/8)^{|z_i|_1}(5/8)^{128-|z_i|_1}$. Put
   $N_1=o+m_z$, $N_0=(g-o)+(r'-m_z)$, and
   $M_2=3(N_1+N_0)+2k/128$. Then
   $2^k 3^j P(uv)\ge 2^{k-M_2} 3^{j+N_1} 5^{N_0}$, so $J(u,v)>\frac{41}{50}k$
   holds whenever the exact integer inequality

   $$
   \left(3^{j+N_1} 5^{N_0}\right)^{50} \cdot 2^{\max(0,\,50(k-M_2)-41k)}
   > 2^{\max(0,\,41k-50(k-M_2))}
   $$

   holds. Summing $\binom{r'}{m_z}$ over all $m_z\in[0,r']$ satisfying
   this exact inequality gives a count $V_{\mathrm{pass}}$ of certified
   $v$-words, and hence at least
   $N_{\mathrm{pass}}:=\binom{g}{o}\,V_{\mathrm{pass}}\,q_{\mathrm{full}}$
   distinct passing integers in $[1,2^B]$.

In `evidence/main.py`, explicit tuples $(m,k,B,d,o,f)$ are verified in
exact Python integer arithmetic for all six blocks $m=1,2,3,4,5,6$,
checking $2^{g-o}(3^o-2^o)<3^j$, the exact integer inequality for every
counted $m_z$, and $N_{\mathrm{pass}}^2 > 2^B$ strictly at every
$B\in\{409,614,819,1023,1228,1433\}$. Therefore any valid threshold $B_0$
in `L13495` section 8 must satisfy $B_0>1433$. $\square$

## 4. Proof of clause (c)

Let $B\ge1$ be an integer with $k=128\lfloor 5B/1024\rfloor\ge128$ and
$X=2^B$. For every pair $(u,v)\in\{0,1\}^k\times\{0,1\}^k$ satisfying
$J(u,v)=\log_2(2^k 3^{|u|_1} P(uv))\ge\frac{41}{50}k$, rearranging gives

$$
\frac{1}{2^k 3^{|u|_1}} \le 2^{-\frac{41}{50}k}\, P(uv).
$$

Summing over all such pairs and using that $P$ is a probability law on
$\{0,1\}^{2k}$ ($\sum_{u,v} P(uv)=1$) yields

$$
\sum_{J(u,v)\ge\frac{41}{50}k} \frac{X}{2^k 3^{|u|_1}}
\le X\, 2^{-\frac{41}{50}k}\sum_{u,v\in\{0,1\}^k} P(uv)
= 2^{B - \frac{41}{50}k}.
$$

When $B=8k/5$, $B-\frac{41}{50}k = (1-\frac{41}{80})B = \frac{39}{80}B < \frac{1}{2}B$.
In general, $B-\frac{41}{50}k < B/2 \iff \frac{41}{25}k > B$. Since
$k=128\lfloor 5B/1024\rfloor > \frac{5}{8}B - 128$, we have
$\frac{41}{25}k > \frac{41}{40}B - \frac{5248}{25}$, which exceeds $B$
whenever $\frac{1}{40}B \ge \frac{5248}{25}$, i.e. $B\ge 8396.8$; direct
check of $B\in[8192,8397]$ in `evidence/main.py` confirms
$41\cdot 128\lfloor 5B/1024\rfloor > 25 B$ for every integer $B\ge 8192$
(while failing at $B=8191$, where $k=4992$ and $41\cdot 4992 = 204672 < 204775 = 25\cdot 8191$). $\square$
