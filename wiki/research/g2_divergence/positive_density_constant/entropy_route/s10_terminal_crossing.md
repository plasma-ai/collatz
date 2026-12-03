---
name: research/g2_divergence/positive_density_constant/entropy_route/s10_terminal_crossing
desc: |
  The terminal first-crossing family after the fixed-length prefixes: global
  source heights, overlap of reachable windows with the onset
  X >= 2^(2^100) t_1, and a source-dependent terminal transfer that keeps
  sqrt(Z^term) > 1/40.
tags: []
sources: []
created: 2026-12-02T22:38:09Z
updated: 2026-12-03T04:29:09Z
---

# research/g2_divergence/positive_density_constant/entropy_route/s10_terminal_crossing

[[research/g2_divergence/positive_density_constant/entropy_route/_index|..]]

***

**Section 10: A sloped terminal crossing after fixed-length prefixes.** This is one section of
[[research/g2_divergence/positive_density_constant/entropy_route/_index|the entropy route to an explicit density constant]]. The
index page states the standing of the whole argument, author-recorded and not
independently reviewed, and says which page holds each numbered equation and
theorem.

## 10.1 The inherited terminal geometry

For an integer scale $z\ge256$, retain the definitions of
[[../library/lau_2026_explicit_positive_lower_density/_index|Lau's paper,
whose Section 5.1 sets up the first-crossing family]]:

$$
\ell_z=\left\lfloor 3z/5\right\rfloor,\quad d_z^-=z-\ell_z,\quad d_z^+=z+\ell_z,
\quad e_z=\left\lceil z/100\right\rceil,\quad B_0(a)=\left\lceil a\log_2 3\right\rceil,
$$

$$
r_z=2\ell_z-B_0(\ell_z)-2e_z,
\quad H_{z,u}(a)=2z+B_0((a-z)_+)-B_0((z-a)_+)+u-r_z.
$$

In particular,

$$
\frac{229}{1000}z-4<r_z\le\frac{23}{100}z,
\quad |H_{z,u}(a)-(2z+(a-z)\log_2 3+u-r_z)|<1.
\tag{46}
$$

The family $\operatorname{FC}_u(z,R)$ consists of words with
$d_z^-<|v|\le d_z^+$, partial degrees strictly below the line at lengths
$d_z^-,\ldots,|v|-1$, and final degree between $H_{z,u}(|v|)$ and
$H_{z,u}(|v|)+R$. It is finite and prefix disjoint.

For $0\le u\le2r_z$, the elementary crossing estimates give

$$
2^{-R-1+r_z-u}(3/4)^z<\operatorname{wt}(v)<2^{1+r_z-u}(3/4)^z,
\qquad0<\operatorname{off}(v)<2^z.
\tag{47}
$$

If its input $s\ge16^z$, then

$$
2^{u-r_z-2}(4/3)^zs<\operatorname{src}(v,s)
<2^{R+1+u-r_z}(4/3)^zs.
\tag{48}
$$

These follow immediately from the line error and the affine identity, as in
Lau's Lemma 5.2. The full-family omission is at most
$2^{116}z^{-6}+2^{-(R+1)}$ by Lau's Lemma 15.7: apply the geometric Chernoff
bound at the two coarse endpoints, then $e^{-x}\le6!x^{-6}$. The statements of
both lemmas were read on the print, as Lau's card records; their proofs are
not verified here. Only this terminal family uses a first-crossing stopping
rule.

## 10.2 Global source height replaces local prefix growth

Assume that the favorable odd root $t_1\ge16^p$. The full-prefix identity and
(31) give

$$
\log_2\operatorname{src}(w,t_1)>4p+\frac{83}{200}S_j-V_j-1.
$$

The certificate verifies that this is at least $4\delta_j$ for $0\le j<512$. For
later generations, (29) and $V_j\le\delta_j/10$ show that the difference is at
least

$$
\frac1{20}\delta_j+4p-
\frac{83}{200}\frac74d-\frac{83}{20}j-1>0.
$$

Substitution of $\delta_j\ge d(1+j/10)$ leaves a positive intercept and slope.
Hence

$$
\operatorname{src}(w,t_1)\ge16^{\delta_j}\qquad(w\in\Gamma_j\text{ valid at }t_1).
\tag{49}
$$

This global estimate is essential: a literal reuse of the old blockwise
source-growth argument would not be valid for the new valuation windows.

At a fixed generation, all prefix lengths agree and degrees range over an
interval of length $2V_j$. Their source ratios are consequently less than
$2^{2V_j+1}$, including the harmless offset ratio. For a prefix source $s_w$,
define

$$
X_z^-(s_w)=\tfrac14\,2^{-r_z}(4/3)^zs_w,
\qquad X_z^+(s_w)=\tfrac14\,2^{r_z}(4/3)^zs_w.
$$

Call $X$ reachable at generation $j$ if it lies in every interval
$(X_{\delta_j}^-(s_w),X_{\delta_j}^+(s_w)]$. Choose the least shift $u_w$ with
$2^{u_w}X_{\delta_j}^-(s_w)\ge X$. Then $0\le u_w\le2r_{\delta_j}$, and at most
$2V_j+2$ distinct shifts occur. Appending a word from
$\operatorname{FC}_{u_w}(\delta_j,1)$ places its source in $[X,32X)$ by (48).

## 10.3 Overlap and an explicit onset

We use terminal generations $j\ge J=512$. The late envelope (36) and exact
checks at 512, followed by $(j+1)/j<h$, imply

$$
S_j\ge9.99\delta_j,\qquad
V_j\le\delta_j/1000,\qquad V_j\le\delta_j/25000.
\tag{50}
$$

The last bound is kept separately because it is useful for the clocks. To check
either width bound, square it and compare $M^2j$ with $d^2h^j$ at 512, with
$M=1000\cdot34001$ or $M=25000\cdot34001$.

A regular extension increases a source by at most
$(4/3)^{\delta_j}2^{w(\delta_j)}$. Taking account of the spread of all parent
sources, overlap follows if

$$
r_{\delta_j}+r_{\delta_{j+1}}-
\delta_{j+1}\log_2(4/3)>w(\delta_j)+2V_j+1.
$$

The left side exceeds $(677/30000)\delta_j-101/12$, using $\log_2(4/3)<5/12$ and
(46). For $j\ge512$, the right side is at most $\delta_j/100$:
$w(\delta_j)<1501\sqrt j\,h^{j/2}$ and (36) bound it by $70000\sqrt j\,h^{j/2}$;
the squared comparison is checked at 512 and persists. Thus every lower endpoint
at generation $j+1$ is below every upper endpoint at generation $j$.

At 512, $\delta_J<2^{94}$ since $d+10<2^{20}$ and $h^{512}<2^{74}$. The
logarithm of any upper endpoint relative to $t_1$ is less than

$$
\log_2(4/3)(S_J+\delta_J)+V_J+r_{\delta_J}
<5\delta_J<2^{97}.
$$

The common interval is nonempty: its source spread is less than $2^{2V_j+1}$,
whereas $2r_{\delta_j}>2V_j+1$ follows from (46) and (50). The upper endpoints
tend to infinity by (49). Taking the first generation whose upper endpoints all
exceed $X$, and using overlap, proves the convenient onset

$$
X\ge2^{2^{100}}t_1\quad\Longrightarrow\quad
X\text{ is reachable at some }j\ge512.
\tag{51}
$$

The prefix family is nonempty by (41). Every reachable $X$ also obeys

$$
X>3^{k_j}=3^{\delta_j}.
\tag{52}
$$

Indeed its lower endpoint and (49) give
$\log_2X>(4+83/200-23/100)\delta_j-2>(317/200)\delta_j$.

## 10.4 A source-dependent terminal transfer

For the weighted terminal transfer, use the full family
$\operatorname{FC}_u(\delta_j,R_j)$ with $R_j=80+\left\lfloor j/4\right\rfloor$,
restricted by the mask

$$
2|v|\le H_{\delta_j,u}(|v|)+\left\lfloor \delta_j/100\right\rfloor.
\tag{53}
$$

The cap-one family above is used only after the last-letter reduction in the
census. A mask failure forces a downward partial-degree deviation of at least
$\delta_j/200$. A union over at most $2\delta_j$ lengths and the elementary
geometric tail bound give failure mass at most

$$
4\delta_j e^{-\delta_j/2560000}
\le4\cdot7!\cdot2560000^7\delta_j^{-6}<2^{164}\delta_j^{-6}.
$$

Including full-crossing and cap omissions gives

$$
\epsilon_j^{\rm term}\le2^{165}\delta_j^{-6}
+2^{-80}2^{-j/4}.
\tag{54}
$$

For each shift $u$, let $C_u$ be the masked terminal transfer of $\rho_{k_j}$ at
level $Q=d^+_{\delta_j}+k_j\le2.6\delta_j$. The prefix packing margin at this
larger precision is at least

$$
\left(\frac{83}{200}\frac{999}{100}
-\frac{317}{200}\frac{13}{5}\right)\delta_j-V_j
\ge\left(\frac{497}{20000}-\frac1{1000}\right)\delta_j>8.
$$

Thus the same histogram (34) applies at this precision. Let $B$ be the lift of
$\rho_{k_j}$; Lemma 7.1 gives
$\mathsf H(C_u,B)\le2\sqrt{E(k_j)}+\sqrt{\epsilon_j^{\rm term}}$.

Partition the actual prefixes by their source-dependent shift, writing $K_{j,u}$
for each restriction. A Euclidean direct sum over all prefixes before estimating
the groups gives, with $N_j\le2V_j+2$,

$$
\begin{aligned}
|\sqrt{Z^{\rm term}_{j,X}}-\sqrt{Z_j}|^2
&\le\sum_uK_{j,u}(\sqrt{C_u}-\sqrt B)^2\\
&\le H_j\sum_u\mathsf H^2(C_u,B)\\
&\le H_jN_j(2\sqrt{E(k_j)}+\sqrt{\epsilon_j^{\rm term}})^2.
\end{aligned}
\tag{55}
$$

No independence of source and shift is assumed. Since
$\sqrt{H_jN_j}\le2V_j+2<2^{18}\sqrt j\,h^{j/2}$ and $d>2^{18}$, the root error
is at most

$$
U_j=2^{48}\sqrt j\,h^{-5j/2}
+2^{-22}\sqrt j\,(h^{1/2}2^{-1/8})^j.
$$

Both terms decrease for $j\ge512$. At 512 they are below $2^{-107}$ and
$2^{-44}$, using $h^8>2$, $h^7<2$, and $\sqrt{512}<2^5$. Consequently

$$
|\sqrt{Z^{\rm term}_{j,X}}-\sqrt{Z_j}|<2^{-43},\qquad
\boxed{\sqrt{Z^{\rm term}_{j,X}}>\frac{31}{1000}-2^{-43}>\frac1{40}.}
\tag{56}
$$
