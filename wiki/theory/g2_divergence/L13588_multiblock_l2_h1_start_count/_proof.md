---
name: theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_proof
desc: |
  Complete proof of L13588: Terras's bijection, two-half decomposition of
  R(w)/2^L, multi-block Subspace separation via L13587, weighted Fejer L^2
  Parseval bound 8 |F_B| sqrt(W_max), sawtooth margin verification for every
  fixed M >= 2, and fixed-run share thresholds.
tags: []
sources: []
created: 2026-12-07T09:10:00Z
updated: 2026-12-07T09:24:43Z
---

# theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_proof

[[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|..]]

***

This proof depends only on
[[theory/g2_divergence/L13587_multiblock_subspace_separation/_index|L13587]]
(tier 0). All auxiliary facts (including Terras's bijection and the
weighted Fejér Parseval inequality) are proved in full below.

## 1. Preliminaries: affine formula and Terras's bijection

Let $T(x)=x/2$ for even $x\in\mathbb Z$ and $T(x)=(3x+1)/2$ for odd
$x\in\mathbb Z$. For a binary word $w=(w_0,\dots,w_{L-1})\in\{0,1\}^L$
and any subset $I\subset[0,L)$, write $O_w(I)=\sum_{i\in I}w_i$ and

$$
C_w := \sum_{i=0}^{L-1} w_i\, 2^i\, 3^{O_w([i+1,L))}.
$$

**Lemma 1.1 (Affine identity and Terras's bijection).** Let $L\ge1$.

1. For every integer $x$ whose first $L$ parity letters
   $(T^i(x)\bmod 2)_{i=0}^{L-1}$ form $w$,

   $$
   2^L T^L(x) = 3^{O_w([0,L))} x + C_w.
   $$

2. The map $x\bmod 2^L \mapsto (T^i(x)\bmod 2)_{i=0}^{L-1}$ is a
   bijection from $\mathbb Z/2^L\mathbb Z$ onto $\{0,1\}^L$. The unique
   residue $R(w)\in[0,2^L)$ mapping to $w$ satisfies

   $$
   R(w) \equiv -3^{-O_w([0,L))} C_w \pmod{2^L}.
   $$

3. For $L\ge B$, each word $w\in\{0,1\}^L$ has at most one positive
   integer start $x\in[1,2^B)$, and it has one if and only if
   $1\le R(w)<2^B$.

*Proof.* (1) Induct on $L$. For $L=1$, $2 T(x)=3^{w_0}x+w_0$ since
$w_0=x\bmod 2$. If $2^L T^L(x)=3^J x+C_w$ with $J=O_w([0,L))$, then
$2^{L+1}T^{L+1}(x)=2^L(3^{w_L}T^L(x)+w_L)=3^{J+w_L}x+(3^{w_L}C_w+w_L 2^L)$,
which is $C_{(w,w_L)}$.

(2) First show by induction on $L\ge1$ that for any integers $x,y$ and
any $0\le t\le L$, if $x\equiv y\pmod{2^L}$ then
$T^t(x)\equiv T^t(y)\pmod{2^{L-t}}$ and they share the same first $L$
parity letters: at $t=0$ this is given; if
$T^t(x)\equiv T^t(y)\pmod{2^{L-t}}$ with $t<L$, then $T^t(x)$ and
$T^t(y)$ have the same parity $w_t$, so
$2(T^{t+1}(x)-T^{t+1}(y))=3^{w_t}(T^t(x)-T^t(y))$ is divisible by
$2^{L-t}$, hence $T^{t+1}(x)\equiv T^{t+1}(y)\pmod{2^{L-t-1}}$. Thus the
map on $\mathbb Z/2^L\mathbb Z$ is well defined. For injectivity, if
$x,y\in\mathbb Z$ share the same word $w$ of length $L$, then by (1)
$3^{O_w([0,L))}(x-y)=2^L(T^L(x)-T^L(y))\equiv 0\pmod{2^L}$, so
$x\equiv y\pmod{2^L}$ because $3$ is odd. Since both sets have size
$2^L$, the map is a bijection. Reducing (1) modulo $2^L$ yields
$3^{O_w([0,L))}R(w)+C_w\equiv 0\pmod{2^L}$, giving the formula for
$R(w)$.

(3) Since $L\ge B$, $[1,2^B)\subset[0,2^L)$, so the residue class
$R(w)\bmod 2^L$ meets $[1,2^B)$ in the single integer $x=R(w)$ if
$1\le R(w)<2^B$, and in no integer otherwise. $\square$

## 2. Proof of clause (a)

Fix $K\ge1$, $\beta\in(0,1)$, and $\varepsilon\in(0,(1-\beta)/32)$. Put
$L=\lfloor 2B/(1+\beta)\rfloor$ and $E=L-B$. Notice first that for every
profile in $\mathcal F_B$, a sub-block boundary $c_{\mathrm{mid}}$ with
$|I_1|_{\mathrm{free}},|I_2|_{\mathrm{free}}\le F/2+r$ exists: take the
first sub-block boundary whose cumulative free length to its left is at
least $F/2$; since each sub-block has length at most $r$, the left free
length is in $[F/2,F/2+r]$ and the right free length is at most $F/2$.

Fix a single profile in $\mathcal F_B$. Let $W_1,W_2$ be the numbers of
words of the profile on the free intervals of $I_1$ and $I_2$,
respectively (setting $W_t=1$ if $I_t$ has no free intervals). Because
the free intervals of $I_1$ and $I_2$ are disjoint and the sub-block
one-counts are fixed independently on each sub-block, the total number of
words in the profile is $W=W_1 W_2\le W_{\max}$, and the uniform
distribution on words of the profile factors as independent uniform draws
$u$ on $I_1$ and $v$ on $I_2$. Moreover, because every letter outside
$\bigcup_m J_m$ is fixed and $c_{\mathrm{mid}}$ is a sub-block
boundary, the one-count $O([a,b))$ between any two interval or sub-block
endpoints (in particular $0,c_t,d_t,L$ and all free-interval endpoints
$s_m,s_m+h_m$) depends only on the profile and not on $w$.

### Step 1. Two-half decomposition of $R(w)/2^L$

For $t\in\{1,2\}$, if $I_t$ contains free intervals, let $C(I_t)$ be the
numerator of the restriction of $w$ to $[c_t,d_t)$:

$$
C(I_t) := \sum_{j=0}^{d_t-c_t-1} w_{c_t+j}\, 2^j\, 3^{O_w([c_t+j+1,d_t))}.
$$

If $I_t$ has no free intervals, set $C(I_t)=0$ and $\theta_t=0$. Because
all letters outside $[c_1,d_1)\cup[c_2,d_2)$ and the one-counts
$O([d_t,L))$ are fixed by the profile,

$$
C_w = C_{\mathrm{const}} + 2^{c_1} 3^{O([d_1,L))} C(I_1) +
      2^{c_2} 3^{O([d_2,L))} C(I_2),
$$

where $C_{\mathrm{const}}$ depends only on the profile. By Lemma 1.1(2),
multiplying by $-3^{-O([0,L))}\bmod 2^L$ and dividing by $2^L$ yields

$$
\frac{R(w)}{2^L} \equiv \gamma_0 - \theta_1 C(I_1) - \theta_2 C(I_2)
\pmod 1,
$$

where $\gamma_0\in[0,1)$ depends only on the profile, and whenever $I_t$
contains free intervals,

$$
Q_t := 2^{L-c_t}, \qquad P_{3,t} := 3^{O([0,d_t))}, \qquad
\theta_t := \frac{P_{3,t}^{-1}\bmod Q_t}{Q_t}.
$$

Indeed, for $t\in\{1,2\}$ with free intervals,
$2^{c_t} 3^{O([d_t,L)) - O([0,L))} / 2^L = 3^{-O([0,d_t))} / 2^{L-c_t} = P_{3,t}^{-1} / Q_t$,
and $P_{3,t}$ is odd, so reducing modulo $1$ replaces
$3^{-O([0,d_t))}\bmod 2^L$ by $(P_{3,t}^{-1}\bmod Q_t)/Q_t$.

Verify the domain conditions for
[[theory/g2_divergence/L13587_multiblock_subspace_separation/_index|L13587]]:
since $c_t<d_t\le c_{\mathrm{end}}\le L-4\varepsilon B$, we have
$L-c_t\ge 4\varepsilon B\ge 1$ for large $B$, so $Q_t>1$. Applying
hypothesis (2) at the left endpoint $i=c_t$ of the first free interval of
$I_t$ gives $c_t-\alpha O([0,c_t))\le c_t-2\varepsilon B$, hence
$\alpha O([0,d_t))\ge \alpha O([0,c_t))\ge 2\varepsilon B>0$, so
$P_{3,t}>1$. Finally $L<2B$ and $O([0,d_t))\le L<2B$, so
$Q_t P_{3,t}\le 2^{2B} 3^{2B}<2^{6B}$; thus `L13587` applies with $C=6$.

### Step 2. Size of sub-interval numerators

Let $J=[s,s+h)$ be any free interval in $I_t=[c_t,d_t)$ ($h\ge1$), and
put $R_{\max}(J):=\max_{w\in\mathrm{prof}} R_w(J)\in[0,\varepsilon B/(2K)]$
(nonnegative by setting $i=s+h$). For any word $w$ of the profile, its
numerator on $J$ is
$C(w|_J)=\sum_{j=0}^{h-1} w_{s+j} 2^j 3^{O_w([s+j+1,s+h))}$. For each
$0\le j<h$, setting $i=s+j$,

$$
\log_2\!\bigl(2^j 3^{O_w([i+1,s+h))}\bigr)
\le j + \alpha O_w([i,s+h))
= h + \bigl(\alpha O_w([i,s+h)) - (s+h-i)\bigr)
\le h + R_w(J) \le h + R_{\max}(J).
$$

Hence $0\le C(w|_J)\le h\, 2^{h+R_{\max}(J)}$. For any two words $u,u'$
of the profile, $d_J:=C(u|_J)-C(u'|_J)$ satisfies
$|d_J|\le D_J:=h\, 2^{h+R_{\max}(J)}\ge 2$.

### Step 3. Multi-block separation on $I_1$ and $I_2$

Put $H_0:=\lfloor 2^{E-2\varepsilon B}\rfloor$. Fix $t\in\{1,2\}$ such
that $I_t$ has free intervals, and let $J_1,\dots,J_{k_t}$
($1\le k_t\le K$) be the free intervals of $I_t$, with $J_m=[s_m,s_m+h_m)$.
Because all fixed letters in $[c_t,d_t)$ cancel in differences and the
one-count of every $J_m$ is fixed by the profile, any two distinct words
$u\ne u'$ on $I_t$ satisfy

$$
d := C(u) - C(u') = \sum_{m=1}^{k_t} c_m d_m, \qquad
c_m = 2^{s_m-c_t} 3^{O([s_m+h_m,d_t))}, \qquad
d_m = C(u|_{J_m}) - C(u'|_{J_m}).
$$

First, $d\ne 0$: if $C(u)=C(u')$, then $C(u)\equiv C(u')\pmod{2^{d_t-c_t}}$;
since $u$ and $u'$ have equal total one-count on $[c_t,d_t)$, Lemma 1.1(2)
gives $R(u)=R(u')$ and hence $u=u'$, contradiction. Let
$S=\{m\in\{1,\dots,k_t\}:d_m\ne0\}$, so $1\le |S|\le K$. Check both
hypotheses of `L13587` for $(c_m,d_m,D_m)_{m\in S}$ with $D_m=D_{J_m}$:

1. By hypothesis (1), $\sum_{m\in S} R_{\max}(J_m)\le k_t\frac{\varepsilon B}{2K}\le\frac{\varepsilon}{2}B$.
   Since $L>\frac{2}{1+\beta}B-1$, we have
   $\frac{1-\beta}{2}L-E = B - \frac{1+\beta}{2}L < \frac{1+\beta}{2}<1$,
   and $L>B$ for large $B$. Therefore

   $$
   \sum_{m\in S} h_m \le \frac{F}{2}+r
   \le \frac{1-\beta-16\varepsilon}{2}L + r
   < E + 1 - 8\varepsilon L + r
   < E + 1 - 8\varepsilon B + r.
   $$

   Since $H_0\ge 2^{E-2\varepsilon B-1}$ for large $B$ and $r=o(B)$,

   $$
   \prod_{m\in S} D_m \le L^K 2^{\sum_{m\in S}(h_m+R_{\max}(J_m))}
   \le L^K 2^{E+1-7.5\varepsilon B+r}
   \le 2^{E-3\varepsilon B-1} \le 2^{-\varepsilon B} H_0
   $$

   for all sufficiently large $B$.

2. For each $m\in S$, pick a word $w^*$ of the profile attaining
   $R_{\max}(J_m)=R_{w^*}(J_m)$. Because
   $O_{w^*}([s_m+h_m,d_t))=O([s_m+h_m,d_t))$ and
   $O_{w^*}([0,d_t))=O([0,d_t))$ do not depend on $w^*$,

   $$
   \log_2(c_m D_m)-\log_2 P_{3,t}
   = (s_m+h_m-c_t) + \alpha O_{w^*}([s_m+h_m,d_t)) + R_{w^*}(J_m) -
     \alpha O_{w^*}([0,d_t)) + \log_2 h_m
   $$

   $$
   = \max_{s_m\le i\le s_m+h_m}\bigl(i-\alpha O_{w^*}([0,i))\bigr) -
     c_t + \log_2 h_m
   \le -2\varepsilon B + \log_2 L \le -\varepsilon B
   $$

   by the first inequality of hypothesis (2), and similarly

   $$
   \log_2(c_m D_m)-\log_2 Q_t
   = (s_m+h_m-c_t) + \alpha O_{w^*}([s_m+h_m,d_t)) + R_{w^*}(J_m) -
     (L-c_t) + \log_2 h_m
   $$

   $$
   = \max_{s_m\le i\le s_m+h_m}\bigl(\alpha O_{w^*}([i,d_t))-(d_t-i)\bigr) -
     (L-d_t) + \log_2 h_m
   \le -2\varepsilon B + \log_2 L \le -\varepsilon B
   $$

   by the second inequality of hypothesis (2), for all large $B$.

Thus `L13587` applies uniformly across all profiles of $\mathcal F_B$
once $B\ge B_0(K,6,\varepsilon)$ (and large enough for the finite-size
asymptotics above), giving

$$
\|\theta_t(C(u)-C(u'))\| > \frac{1}{H_0}
\qquad \text{for all distinct words } u\ne u' \text{ on } I_t.
$$

### Step 4. Weighted Fejér $L^2$ Parseval

Write $e(x):=e^{2\pi i x}$ and define the nonnegative Fejér kernel

$$
K_{H_0}(x) := \frac{1}{H_0}\left|\sum_{n=0}^{H_0-1} e(nx)\right|^2
= \sum_{|n|<H_0}\left(1-\frac{|n|}{H_0}\right) e(nx).
$$

For $x\in[0,2^{-E})$, since $H_0 2^{-E}\le 2^{-2\varepsilon B}\le 1/6$
for large $B$, every term $0\le n<H_0$ has $0\le 2\pi n x\le \pi/3$, so
$\operatorname{Re} e(nx)\ge\cos(\pi/3)=1/2$ and
$K_{H_0}(x)\ge \frac{1}{4}H_0$. Consequently,

$$
\mathbf{1}_{1\le R(w)<2^B} \le \mathbf{1}_{0\le R(w)<2^B}
\le \frac{4}{H_0} K_{H_0}\!\left(\frac{R(w)}{2^L}\right)
= \frac{4}{H_0}\sum_{|n|<H_0}\left(1-\frac{|n|}{H_0}\right)
  e\!\left(n\frac{R(w)}{2^L}\right).
$$

Define $\phi_t(n):=W_t^{-1}\sum_u e(-n\theta_t C(u))$ for $t\in\{1,2\}$
(with $\phi_t(n)\equiv 1$ when $W_t=1$). Taking expectations over uniform
independent $(u,v)$ on $(I_1,I_2)$, using Step 1, and applying
Cauchy–Schwarz with the nonnegative weights
$\frac{1}{H_0}(1-|n|/H_0)$ gives

$$
\Pr(1\le R<2^B)
\le \frac{4}{H_0}\sum_{|n|<H_0}\left(1-\frac{|n|}{H_0}\right)
    |\phi_1(n)|\,|\phi_2(n)|
\le 4\sqrt{S_1}\sqrt{S_2},
$$

where for each $t\in\{1,2\}$,

$$
S_t := \frac{1}{H_0}\sum_{|n|<H_0}\left(1-\frac{|n|}{H_0}\right)|\phi_t(n)|^2
= \frac{1}{H_0 W_t^2}\sum_{u,u'} K_{H_0}\!\bigl(\theta_t(C(u)-C(u'))\bigr).
$$

If $W_t=1$, then $S_t=1=1/W_t<2/W_t$. Otherwise ($W_t\ge2$), fix $u$.
The diagonal term $u'=u$ contributes $K_{H_0}(0)=H_0$. By Step 3, the
$W_t$ points $\theta_t C(u')\bmod 1$ are pairwise separated by strictly
more than $1/H_0$. Identifying $\mathbb R/\mathbb Z$ centered at
$\theta_t C(u)$ with $(-1/2,1/2]$ and ordering the off-diagonal points
in $(0,1/2]$ and $(-1/2,0)$ by distance from $0$, the $j$-th point
($j\ge1$) on either side satisfies $\|x\|>j/H_0$. Because
$|\sin(\pi x)|\ge 2\|x\|$ for all real $x$,

$$
K_{H_0}(x) = \frac{\sin^2(\pi H_0 x)}{H_0\sin^2(\pi x)}
\le \frac{1}{4 H_0 \|x\|^2} < \frac{H_0}{4 j^2}.
$$

Summing over both sides yields

$$
\sum_{u'} K_{H_0}\!\bigl(\theta_t(C(u)-C(u'))\bigr)
< H_0\left(1 + 2\sum_{j=1}^\infty \frac{1}{4j^2}\right)
= H_0\left(1 + \frac{\pi^2}{12}\right) < 2 H_0.
$$

Averaging over $u$ gives $S_t<2/W_t$ in both cases. Therefore

$$
\Pr(1\le R<2^B) < 4\sqrt{\frac{2}{W_1}}\sqrt{\frac{2}{W_2}}
= \frac{8}{\sqrt{W_1 W_2}} = \frac{8}{\sqrt{W}}.
$$

By Lemma 1.1(3), each word of length $L\ge B$ has at most one start
$x\in[1,2^B)$, so the profile contributes at most
$W\cdot(8/\sqrt{W})=8\sqrt{W}\le 8\sqrt{W_{\max}}$ starts. Summing over
all profiles in $\mathcal F_B$ completes the proof of clause (a).
$\square$

## 3. Proof of clause (b)

Fix an integer $M\ge2$, put $L=\lfloor 10B/7\rfloor$ and
$\ell=\lfloor L/M\rfloor$, and let $\delta>0$ be arbitrary. Choose

$$
\varepsilon \in \left(0, \min\!\left(\frac{1}{30M}, \frac{7\delta}{320}\right)\right).
$$

Since $M\ge2$, $\varepsilon<1/60<3/160=(1-2/5)/32$, so $\varepsilon$
lies in the valid range of clause (a) for $\beta=2/5$.

**Trimming the tail.** Fix all binary letters on the last
$T:=\lceil 16\varepsilon L\rceil+2M$ positions of $[0,L)$, setting
$c_{\mathrm{end}}=L-T$. Since $L-M\ell<M=O(1)$ and
$T<\frac{8}{15M}L+O(M)<\frac{3}{5}\ell-O(1)$ for large $B$, the trimmed
suffix $[c_{\mathrm{end}},L)$ covers the tail $[M\ell,L)$ together with
a proper suffix of the final cell's free interval, and is disjoint from
all $M$ fixed $1$-runs. Because the $M$ fixed $1$-runs have total length
$M\lfloor 2\ell/5\rfloor>\frac{2}{5}M\ell-M>\frac{2}{5}L-\frac{7}{5}M$,
the total number of fixed positions (the $M$ fixed $1$-runs plus the
disjoint trimmed suffix of length $T$) is at least
$(\frac{2}{5}+16\varepsilon)L+\frac{3}{5}M>(\frac{2}{5}+16\varepsilon)L$,
forcing $F\le(1-2/5-16\varepsilon)L$. Fixing all letters in
$[c_{\mathrm{end}},L)$ also fixes the one-count in the trimmed part of
any sub-block cut by $c_{\mathrm{end}}$ and thus uniquely fixes the
one-count of its surviving left portion (which becomes the incomplete
end sub-block of cell $M-1$). Hence the sawtooth family decomposes into
$|\mathcal F_B|\le 2^{\lceil 16\varepsilon L\rceil+2M}$ profiles, each
having $K=M$ free intervals,
$c_{\mathrm{start}}=\lfloor 2\ell/5\rfloor=\frac{4}{7M}B-O(1)\ge 4\varepsilon B$,
and $L-c_{\mathrm{end}}=T\ge 4\varepsilon B$.

**Verification of hypotheses (1)–(2).**

- *(Internal rise):* On every sub-block of length $r$ (or incomplete end
  sub-block of length $r'<r$), the fixed one-count is
  $\lfloor q r\rfloor\le q r$ (or $\lfloor q r'\rfloor\le q r'$). Since
  $q=(p-2/5)/(3/5)<p$, we have $\alpha q<1$ (precisely
  $\alpha q=1-\frac{2}{3}(\alpha-1)$). Within any free interval $J$, the
  rise over any suffix $[i,s+h)$ can therefore come only from the single
  partial sub-block containing $i$, giving
  $R_w(J)\le\alpha r=O(r)=o(B)\le\varepsilon B/(2M)$ for large $B$.

- *(Height envelope):* Compare $f(t):=\alpha O_w([0,t))-t$ with the
  ideal piecewise-linear profile $f_{\mathrm{ideal}}(t)$ of the periodic
  sawtooth $1^{\lfloor 2\ell/5\rfloor}[\text{slope }\alpha q-1\text{ on }\ell-\lfloor 2\ell/5\rfloor]$:
  $f_{\mathrm{ideal}}(0)=0$, $f_{\mathrm{ideal}}$ rises with slope
  $\alpha-1$ on each $1$-run to peak
  $(\alpha-1)\frac{2\ell}{5}+O(1)$, and falls with slope
  $\alpha q-1=-\frac{2}{3}(\alpha-1)<0$ back to $0$ at each cell end
  $j\ell$. Across the at most $L/r+M$ sub-blocks, each floor
  $\lfloor q r\rfloor\in(q r-1,q r]$ introduces a non-positive drift of
  at most $\alpha$ per sub-block, so uniformly on $[0,M\ell]$,
  $|f(t)-f_{\mathrm{ideal}}(t)|=O(r+B/r)=o(B)$ (since $r\to\infty$ and
  $r=o(B)$), and for any $0\le i\le j\le M\ell$,
  $f(j)-f(i)\le f_{\mathrm{ideal}}(j)-f_{\mathrm{ideal}}(i)+O(r)$
  because the cumulative floor deficit on $[i,j)$ is non-positive. Hence:

  1. *(Lower / $P_3$ margin):* Since $f_{\mathrm{ideal}}(i)\ge 0$
     everywhere, $i-\alpha O_w([0,i))=-f(i)\le O(r+B/r)$. Meanwhile
     $c_2\ge c_1=\lfloor 2\ell/5\rfloor=\frac{4}{7M}B-O(1)>4\varepsilon B$,
     so $i-\alpha O_w([0,i))\le c_t-2\varepsilon B$ for both $t\in\{1,2\}$
     and all large $B$.

  2. *(Upper / $Q$ margin on $I_1$):* At $d_1=c_{\mathrm{mid}}$, the
     second half $I_2$ contains at least $F/2-r$ free positions plus the
     trimmed suffix $T$, so
     $L-d_1\ge \frac{3}{10}L+8\varepsilon L-O(r)\ge \frac{3}{7}B$. On the
     other hand,
     $\max_{i\in I_1}(f(d_1)-f(i))\le \max f_{\mathrm{ideal}} + O(r+B/r) \le (\alpha-1)\frac{2}{5}\cdot\frac{10}{7M}B + O(r+B/r)$.
     Because $M\ge2$ and $\alpha-1<0.585$,
     $(\alpha-1)\frac{4}{7M}B\le \frac{2}{7}(\alpha-1)B<0.168 B < \frac{3}{7}B - 2\varepsilon B$
     for all large $B$.

  3. *(Upper / $Q$ margin on $I_2$):* At $d_2=c_{\mathrm{end}}=L-T$,
     the last cell ends at $M\ell\le L$ where
     $f_{\mathrm{ideal}}(M\ell)=0\le f_{\mathrm{ideal}}(i)$, and
     $M\ell-d_2\le L-d_2=T$. Since $f_{\mathrm{ideal}}$ decreases on
     $[d_2,M\ell]$ with slope $-(1-\alpha q)$ (as $d_2$ lies inside the
     final cell's free interval),
     $f_{\mathrm{ideal}}(d_2)-f_{\mathrm{ideal}}(i)\le f_{\mathrm{ideal}}(d_2)-f_{\mathrm{ideal}}(M\ell)=(1-\alpha q)(M\ell-d_2)\le (1-\alpha q)(L-d_2)$.
     Since $\alpha q=1-\frac{2}{3}(\alpha-1)>0.61$, the $Q$-margin on
     $I_2$ is at least
     $(L-d_2)-(1-\alpha q)(L-d_2)-2\varepsilon B-O(r+B/r) = \alpha q\,T-2\varepsilon B-O(r+B/r) \ge 0.61\cdot 16\varepsilon\cdot\frac{10}{7}B - 2\varepsilon B - O(r+B/r) > 11.9\varepsilon B - O(r+B/r) > 0$
     for all large $B$.

**Conclusion of clause (b).** On every sub-block of length $r$,
$\binom{r}{\lfloor q r\rfloor}\le 2^{H_2(q)r+O(\log r)}$, and the total
free length is at most $\frac{3}{5}L$, so every profile satisfies
$W\le 2^{(3/5)H_2(q)L+o(B)}=2^{(10/7)s^* B+o(B)}$. Applying clause (a)
gives at most

$$
8\cdot 2^{\lceil 16\varepsilon L\rceil+2M}\sqrt{W_{\max}}
= 2^{\left(\frac{5}{7}s^*+\frac{160}{7}\varepsilon+o(1)\right)B}
\le 2^{\left(\frac{5}{7}s^*+\delta\right)B}
$$

starts in $[1,2^B)$ for all sufficiently large $B$ (since
$\frac{160}{7}\varepsilon<\delta/2$). Because $\delta>0$ is arbitrary,
the start count is $2^{(\frac{5}{7}s^*+o(1))B}$. The numerical
enclosures for $\frac{5}{7}s^*$ and $(4s^*-3/5)/3$ are certified in
`evidence/main.py`. $\square$

## 4. Proof of clause (c)

Under the hypotheses of clause (c), clause (a) bounds the number of
integer starts in $[1,2^B)$ by

$$
8\,|\mathcal F_B|\,\sqrt{W_{\max}}
\le 2^{o(B)}\cdot 2^{\frac{1}{2} h L + o(B)}
= 2^{\left(\frac{h}{1+\beta}+o(1)\right)B},
$$

since $L=\lfloor 2B/(1+\beta)\rfloor$.

- When $h=s^*$, the condition $s^*/(1+\beta)<1/2$ is equivalent to
  $\beta>2s^*-1$.
- When only $\beta L$ ones are fixed in at most $K$ runs and the global
  one-density is $p\in(\beta,1)$, the remaining $(1-\beta)L$ positions
  carry $(p-\beta)L$ ones, so the word entropy is
  $h(\beta)=(1-\beta)H_2((p-\beta)/(1-\beta))$. The function
  $g(\beta):=h(\beta)/(1+\beta)$ is continuous and strictly decreasing on
  $(0,p)$ (since $h(\beta)$ is strictly decreasing on $(0,p)$ and
  $1+\beta$ is strictly increasing), with $g(0)=H_2(p)>1/2$ and
  $\lim_{\beta\to p^-} g(\beta)=0$. Hence $g(\beta)=1/2$ has a unique
  root $\beta_0\in(0,p)$. `evidence/main.py` certifies in 100-digit
  decimal arithmetic that $2s^*-1\in(0.1537013559,0.1537013560)$ and
  $\beta_0\in(0.32999539,0.32999540)<2/5$. $\square$
