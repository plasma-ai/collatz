---
name: theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/_proof
desc: |
  Complete proof of L13615: single-overlap stammering criterion, Sturmian
  almost-commutativity and universal Branch 1/2 characteristic floor plus
  finite shifts, best-approximation all-Sturmian 7/29 overlap lemma, morphic
  index-0 overlap criterion for all k-bonacci words, and Baum-Sweet dyadic
  zero-run exclusion.
tags: []
sources: []
created: 2026-12-07T10:40:00Z
updated: 2026-12-07T10:40:00Z
---

# theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/_proof

[[theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/_index|..]]

***

This page gives the complete proof of
[[theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/_index|L13615]],
built directly on
[[theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/_index|L13614]]
(which depends solely on
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]).

Observe first that for any contiguous periodic overlap factor
$w[j_0 : j_1 + 1] = V^{r - 1} \cdot V'$ ($r \ge 3$, $V \in \Sigma^p$, $V'$ a
nonempty prefix of $V$, i.e. $1 \le |V'| \le |V|$) whose copy-$(r - 1)$ start
satisfies $W_{j_0 + (r - 1) p} = A + s + W(w[0 : j_0 + (r - 1) p]) < P'$,
every copy of $V$ has identical block strides
$(f_V, q'_V) = \sum_{i=0}^{p-1} (f_{V_i}, q'_{V_i})$ and weight $W(V)$. All
of copies $0, \dots, r - 2$ plus the leading term of copy $r - 1$ lie
strictly below weight $P'$, and the term slice of blocks $[j_0, j_1]$ (weight
$< P'$) has $W_{\mathrm{after}} = \min\bigl(P', A + s + W(w[0 : j_1 + 1])\bigr)$
and weight span $\Delta = W_{\mathrm{after}} - W_{j_0}$.

## Proof of clause (a)

Apply `L13614 (b)` (term-level local carry-restart) at term index $t_0$
corresponding to the leading term $(F_{j_0}, Q_{j_0})$ of block $j_0$. If
every base block satisfies $d' q'_c \ge \delta d f_c$ ($v_c \ge 1$), then

$$
\delta d F_{j_0} - d' Q_{j_0}
= (\delta A - s) + \sum_{i < j_0} (\delta d f_{w_i} - d' q'_{w_i})
\le \delta A \le \delta z
$$

(since $A + s \le z$), and $v_V = \prod_{i=0}^{p-1} v_{V_i} \ge 1$. Hence
`L13614 (b)(3)` gives
$\Delta < c_0^+(r)(z + \delta z) + 2 c_0^+(r) B' < c_0^+(r) \alpha_+ z + 2 c_0^+(r) B'$,
establishing (1). At arbitrary density, $\delta d F_{j_0} - d' Q_{j_0} \le \delta_+ W_0$
in `L13614 (b)(3)` directly yields (2).

## Proof of clause (b)

If $\theta \in (1/2, 1) \setminus \mathbb{Q}$, then
$\theta' := 1 - \theta \in (0, 1/2) \setminus \mathbb{Q}$ satisfies
$c_{\theta'}[m] = 1 - c_\theta[m]$ for every $m \ge 0$ (since
$(m + 1)\theta \notin \mathbb{Z}$); swapping $\mathcal{B}_0 \leftrightarrow \mathcal{B}_1$
preserves every hypothesis and conclusion. Assume without loss of generality
that $\theta = [0; a_1, a_2, \dots] \in (0, 1/2) \setminus \mathbb{Q}$ with
$a_1 \ge 2$ and $a_k \ge 1$ ($k \ge 2$).

Define the standard words $s_{-1} := 1$, $s_0 := 0$,
$s_1 := 0^{a_1 - 1} 1$, and $s_{n+1} := s_n^{a_{n+1}} s_{n-1}$ ($n \ge 1$),
with lengths $q_n := |s_n|$ ($q_0 = 1$, $q_1 = a_1 \ge 2$,
$q_{n+1} = a_{n+1} q_n + q_{n-1}$) and weights $w_n := W(s_n)$
($w_{-1} = \lambda_1$, $w_0 = \lambda_0$, $w_1 = (a_1 - 1)\lambda_0 + \lambda_1$,
$w_{n+1} = a_{n+1} w_n + w_{n-1}$ for $n \ge 1$). Then $w_{n-1} < w_n$ for
every $n \ge 1$, every $s_n$ ($n \ge 1$) is a prefix of $c_\theta$, and
$s_{n-1}$ is a prefix of $s_n$ for every $n \ge 1$.

**Almost-commutativity (3-line induction).** For every $n \ge 1$,
$s_n s_{n-1} = P_n a b$ and $s_{n-1} s_n = P_n b a$ for a common prefix
$P_n$ of length $q_n + q_{n-1} - 2$ and $\{a, b\} = \{0, 1\}$. Base $n = 1$:
$s_1 s_0 = 0^{a_1 - 1} 10$ and $s_0 s_1 = 0^{a_1 - 1} 01$ share
$P_1 = 0^{a_1 - 1}$ of length $a_1 - 1 = q_1 + q_0 - 2$. Induction
$n \to n + 1$: $s_{n+1} s_n = s_n^{a_{n+1}} (s_{n-1} s_n) = s_n^{a_{n+1}} P_n b a$
and $s_n s_{n+1} = s_n^{a_{n+1}} (s_n s_{n-1}) = s_n^{a_{n+1}} P_n a b$ share
$P_{n+1} := s_n^{a_{n+1}} P_n$ of length $q_{n+1} + q_n - 2$.

Now let $(Z, S)$ realize $c_\theta$ at any integer modulus
$P' \ge 40(\lambda_0 + \lambda_1)$. If $A + s \ge P'/2$, then
$z \ge A + s \ge P'/2$, so $P' \le 2 z$ satisfies every claimed inequality.
Assume $A + s < P'/2$, so
$W_{\mathrm{avail}} := P' - (A + s) > P'/2 \ge 20(\lambda_0 + \lambda_1)$.
Choose the largest integer $n \ge 0$ with $2 w_n < W_{\mathrm{avail}}$
(which exists since $2 w_0 = 2 \lambda_0 < 20(\lambda_0 + \lambda_1)$); by
maximality, $W_{\mathrm{avail}} \le 2 w_{n+1}$.

- **Branch 1A ($n \ge 1$ and $a_{n+1} \ge 2$).** Since $s_{n-1}$ is a prefix
  of $s_n$, the prefix $s_{n+1} = s_n^{a_{n+1}} s_{n-1}$ of $c_\theta$ is a
  prefix of $s_n^{a_{n+1} + 1}$. If $w_{n+1} < W_{\mathrm{avail}}$, then
  $s_{n+1}$ is an index-$0$ overlap of $s_n$ with $r = a_{n+1} + 1 \ge 3$
  copies (copy $a_{n+1}$ starts at weight
  $A + s + a_{n+1} w_n < A + s + w_{n+1} < P'$) and
  $W_{\mathrm{after}} = A + s + w_{n+1} \ge A + s + \frac{1}{2} W_{\mathrm{avail}} \ge \frac{1}{2} P'$.
  If $w_{n+1} \ge W_{\mathrm{avail}}$, let $m_{\max} \in [2, a_{n+1}]$ be
  largest with $m_{\max} w_n < W_{\mathrm{avail}}$; then all kept blocks of
  $S$ form $r = m_{\max} + 1 \ge 3$ copies of $s_n$ (leading term of copy
  $m_{\max}$ at weight $< P'$) covering $W_{\mathrm{after}} = P' \ge \frac{1}{2} P'$.

- **Branch 1B ($n \ge 1$, $a_{n+1} = 1$, and $q_{n-1} \ge 3$).** Here
  $s_{n+2}$ starts with $s_{n+1} s_n = s_n(s_{n-1} s_n)$, which by
  almost-commutativity agrees with $s_n^2 s_{n-1}$ on its first
  $2 q_n + q_{n-1} - 2 \ge 2 q_n + 1$ symbols; hence $c_\theta$ starts with
  the $r = 3$ overlap $s_n^2 \cdot s_{n, 0}$. Since
  $2 w_n < W_{\mathrm{avail}} \le 2 w_{n+1} = 2(w_n + w_{n-1}) < 4 w_n$, copy
  $2$'s leading term lies at weight $A + s + 2 w_n < P'$, and
  $W_{\mathrm{after}} > A + s + 2 w_n > A + s + \frac{1}{2} W_{\mathrm{avail}} \ge \frac{1}{2} P'$.

- **Branch 2 (remaining small-$n$ edge cases: $n = 0$; $n = 1, a_2 = 1$; or
  $n = 2, a_3 = 1, a_1 = 2$).**
  - If $n = 0$: $W_{\mathrm{avail}} \le 2 w_1 = 2((a_1 - 1)\lambda_0 + \lambda_1)$
    and $W_{\mathrm{avail}} > 20(\lambda_0 + \lambda_1)$ force
    $(a_1 - 1)\lambda_0 > \frac{9}{20} W_{\mathrm{avail}} > 9 \lambda_0$, so
    $a_1 - 1 \ge 10$. When $(a_1 - 1)\lambda_0 < W_{\mathrm{avail}}$, the
    prefix $0^{a_1 - 1}$ gives $r = a_1 - 1 \ge 10$ copies of $s_0 = 0$
    covering $W_{\mathrm{after}} = A + s + (a_1 - 1)\lambda_0 > \frac{9}{20} P' > 0.405 P'$;
    when $(a_1 - 1)\lambda_0 \ge W_{\mathrm{avail}}$, truncating $0^{a_1 - 1}$
    at weight $W_{\mathrm{avail}} > 20 \lambda_0$ leaves
    $r = \lceil W_{\mathrm{avail}}/\lambda_0 \rceil \ge 21 > 9$ copies of
    $s_0 = 0$ covering $W_{\mathrm{after}} = P' > 0.405 P'$.
  - If $n = 1, a_2 = 1$: $W_{\mathrm{avail}} \le 2 w_2 = 2(a_1\lambda_0 + \lambda_1)$
    with $\lambda_1 < \frac{1}{20} W_{\mathrm{avail}}$ gives
    $2 a_1 \lambda_0 > \frac{9}{10} W_{\mathrm{avail}}$ and $a_1 \ge 10$, so
    $0^{a_1 - 1}$ gives $r = a_1 - 1 \ge 9$ copies of $s_0 = 0$ covering
    $(a_1 - 1)\lambda_0 \ge \frac{9}{10} \cdot \frac{9}{20} W_{\mathrm{avail}} = 0.405 W_{\mathrm{avail}}$,
    hence $W_{\mathrm{after}} > 0.405 P'$.
  - If $n = 2, a_3 = 1, a_1 = 2$: $w_1 = \lambda_0 + \lambda_1$,
    $w_2 = a_2(\lambda_0 + \lambda_1) + \lambda_0$, and
    $20(\lambda_0 + \lambda_1) < W_{\mathrm{avail}} \le 2(w_2 + w_1) = 2(a_2 + 1)(\lambda_0 + \lambda_1) + 2\lambda_0$
    force $a_2 \ge 8$. Then $s_2 = s_1^{a_2} s_0$ is an index-$0$ overlap of
    $s_1 = 01$ with $r = a_2 + 1 \ge 9$ copies covering
    $w_2 \ge \frac{W_{\mathrm{avail}}}{2(1 + 1/a_2)} \ge \frac{4}{9} W_{\mathrm{avail}} > 0.405 W_{\mathrm{avail}}$,
    hence $W_{\mathrm{after}} > 0.405 P'$.

In Branch 1 (1A or 1B), applying `L13614 (a)` directly at index $0$ and
modulus $W_{\mathrm{after}} \ge \frac{1}{2} P'$ gives
$P' < 2 c_1(3) z + 2 c_0(3) B'$ (arbitrary $a, u$),
$P' < 2 c_0(3)(z + B')$ ($a = u = 0$), and the corresponding
$c_0^+(3) = 4, c_1^+(3)$ bounds when $v_0, v_1 \ge 1$. In Branch 2,
`L13614 (a)` at $r \ge 9$ and $W_{\mathrm{after}} > 0.405 P'$ gives
$c_0(9)/0.405 < 7.96 < 2 c_0(3)$, $c_1(9)/0.405 < 15.09 < 2 c_1(3)$,
$c_0^+(9)/0.405 < 5.65 < 8$, and $c_1^+(9)/0.405 < 11.42 < 2 c_1^+(3)$.
Therefore the Branch 1 symbolic inequalities hold universally for every
modulus $P' \ge 40(\lambda_0 + \lambda_1)$, and setting
$P' = P \ge \max(500{,}000, 40(\lambda_0 + \lambda_1))$ with
$B'/P \le 11/10000$ certifies all four numerical floors.

**Finite shifts $u_{\mathrm{pre}} \cdot c_\theta$.** Let
$W_{\mathrm{pre}} \le P/32$ and $P \ge \max(500{,}000, 80(\lambda_0 + \lambda_1))$.
If $A + s \ge P/4$, then $z \ge P/4$ satisfies the bound immediately.
Otherwise apply term-level local carry-restart (`L13614 (b)`) at the start of
$c_\theta$ (weight $W_0 = A + s + W_{\mathrm{pre}}$), producing a shifted
$c_\theta$-candidate $(\widetilde{Z}, \widetilde{S})$ at $a' = u' = 0$ and
modulus $\Delta = P - W_0 > \frac{23}{32} P > 40(\lambda_0 + \lambda_1)$ with
$\log_2 \widetilde{Z} < z + \delta_+ W_0 + B'$. Applying the general-modulus
$a' = u' = 0$ inequality above at $P' = \Delta$ yields
$P - A - s - W_{\mathrm{pre}} < 2 c_0(3)\bigl(z + \delta_+(A + s + W_{\mathrm{pre}}) + 2 B'\bigr)$;
substituting $A + s \le z$ gives
$P - (1 + 2 c_0(3)\delta_+) W_{\mathrm{pre}} < (1 + 2 c_0(3)\alpha_+) z + 4 c_0(3) B'$,
certifying $z > 0.0113\, P$.

## Proof of clause (c)

For $\theta \in (1/2, 1) \setminus \mathbb{Q}$, $\lfloor x \rfloor = -\lceil -x \rceil$
gives $s_{\theta, \gamma}[m] = 1 - (\lceil (m + 1)(1 - \theta) - \gamma \rceil - \lceil m(1 - \theta) - \gamma \rceil)$,
swapping $\mathcal{B}_0 \leftrightarrow \mathcal{B}_1$ and lower/upper
Sturmian at $1 - \theta \in (0, 1/2) \setminus \mathbb{Q}$. Assume without
loss of generality that $\theta = [0; a_1, a_2, \dots] \in (0, 1/2) \setminus \mathbb{Q}$
($a_1 \ge 2$) and treat lower and upper Sturmian words uniformly. Let
$p_n / q_n$ be the convergents of $\theta$ ($q_0 = 1$, $q_1 = a_1 \ge 2$,
$q_{n+1} = a_{n+1} q_n + q_{n-1}$) and
$\varepsilon_n := |q_n \theta - p_n| \in (0, 1/q_{n+1})$.

**Best-approximation separation (all $n \ge 0$).** Every integer
$1 \le k < q_{n+1}$ satisfies $\|k \theta\| \ge \varepsilon_n$. For $n = 0$
($q_0 = 1, q_1 = a_1 = \lfloor 1/\theta \rfloor$), $1 \le k \le a_1 - 1$
gives $\theta \le k \theta \le (a_1 - 1)\theta < 1 - \theta$, so
$\|k \theta\| \ge \theta = \varepsilon_0$. For $n \ge 1$, if
$|k \theta - p| < |q_n \theta - p_n|$ for some $p \in \mathbb{Z}$, write
$(k, p) = u(q_n, p_n) + v(q_{n+1}, p_{n+1})$ ($u, v \in \mathbb{Z}$, using
$p_{n+1} q_n - q_{n+1} p_n = (-1)^n$). Then $0 < k < q_{n+1}$ forces
$u \ne 0$, and $v \ne 0$ (else $|k\theta - p| = |u|\varepsilon_n \ge \varepsilon_n$),
so $u$ and $v$ have opposite signs. Because $q_n \theta - p_n$ and
$q_{n+1} \theta - p_{n+1}$ also have opposite signs, $u(q_n\theta - p_n)$
and $v(q_{n+1}\theta - p_{n+1})$ share the same sign, forcing
$|k\theta - p| = |u|\varepsilon_n + |v|\varepsilon_{n+1} > \varepsilon_n$,
a contradiction.

**Universal all-Sturmian overlap lemma (every $L \ge 30$).** For any
convergent $q_k$, writing $q_k \theta = p_k + \sigma \varepsilon_k$
($\sigma \in \{\pm 1\}$), $\lfloor x + \sigma \varepsilon_k \rfloor = \lfloor x \rfloor$
(resp. $\lceil x + \sigma \varepsilon_k \rceil = \lceil x \rceil$) holds
whenever $\{x\}$ avoids a single half-open interval $J_k \subset [0, 1)$ of
length $\varepsilon_k$ (`[1 - \varepsilon_k, 1)` or `[0, \varepsilon_k)` for
floor; `(1 - \varepsilon_k, 1]` or `(0, \varepsilon_k]` for ceil). Thus if
$\{s \theta + \gamma\} \notin J_k$ for $M \ge q_k + 2$ consecutive indices
$s \in [j, j + M - 1] \subseteq \{0, \dots, L - q_k\}$, then
$s[m + q_k] = s[m]$ for all $m \in [j, j + M - 2]$, producing an overlap
$V^{r - 1} \cdot V'$ ($r \ge 3$, $|V| = q_k$) inside $[0, L)$ of total
length $M + q_k - 1$. By best-approximation separation, any two distinct
hits of $J_k$ lie at distance at least $q_{k+1}$.

Given $L \ge 30$, pick the largest $n \ge 0$ with $3 q_n + 3 \le L$ (so
$L \le 3 q_{n+1} + 2$). Let $h$ be the number of hits of $J_k$ in
$\{0, \dots, L - q_k\}$ for the chosen index $k$. Whenever
$q_{k+1} \ge q_k + 3$ and $3 q_k + 3 \le L$:

- $h = 0$: $M = L - q_k + 1 \ge q_k + 2$, giving overlap length $L$;
- $h = 1$: the longer clean side has $M \ge \lceil (L - q_k)/2 \rceil \ge q_k + 2$,
  giving overlap length $M + q_k - 1 \ge (L + q_k - 2)/2 \ge (L - 1)/2 > \frac{7}{29} L$;
- $h \ge 2$: the interior gap between two consecutive hits has
  $M \ge q_{k+1} - 1 \ge q_k + 2$, giving overlap length at least
  $q_{k+1} + q_k - 2$.

Taking $k = n$ immediately meets $q_{n+1} \ge q_n + 3$ whenever
$q_{n-1} \ge 3$ ($n \ge 3$, or $n = 2$ with $a_1 \ge 3$), giving overlap
length $\ge q_{n+1} + q_n - 2 > \frac{1}{3}(3 q_{n+1} + 2) \ge \frac{1}{3} L > \frac{7}{29} L$
(since $q_n \ge 4 \implies q_n - 2 \ge 2 > 2/3$). In the remaining three edge
cases (with $L \ge 30$):

- $n = 0$: $3 q_1 + 2 \ge 30 \implies q_1 = a_1 \ge 10 \ge q_0 + 3$; taking
  $k = 0$ yields overlap length $\ge q_1 - 1 \ge \frac{9}{32}(3 q_1 + 2) \ge \frac{9}{32} L > \frac{7}{29} L$.
- $n = 1$: if $a_2 \ge 2$, then $q_2 = a_2 q_1 + 1 \ge q_1 + 3$ and $k = 1$
  gives $\ge q_2 + q_1 - 2 \ge q_2 \ge \frac{L - 2}{3} > \frac{7}{29} L$; if
  $a_2 = 1$, then $3(q_1 + 1) + 2 \ge 30 \implies q_1 \ge 9$, so taking
  $k = 0$ ($q_1 \ge q_0 + 3$, $L \le 3 q_1 + 5$) gives overlap length
  $\ge q_1 - 1 \ge \frac{7}{29}(3 q_1 + 5) \ge \frac{7}{29} L$.
- $n = 2, a_1 = 2$: if $a_3 \ge 2$, then $q_3 = a_3 q_2 + 2 \ge q_2 + 5$ and
  $k = 2$ gives $> \frac{1}{3} L$; if $a_3 = 1$, then
  $q_3 = q_2 + 2 \ge 10 \implies q_2 \ge 8$ (and $q_2 = 2 a_2 + 1$ is odd, so
  $q_2 \ge 9$), and taking $k = 1$ ($q_1 = 2$, $q_2 \ge 9 \ge q_1 + 3$,
  $L \le 3 q_2 + 8$) gives overlap length
  $\ge q_2 \ge \frac{9}{35}(3 q_2 + 8) \ge \frac{9}{35} L > \frac{7}{29} L$.

Thus every length-$L$ prefix ($L \ge 30$) contains an overlap of length at
least $\frac{7}{29} L$. Now let $P \ge \max(500{,}000, 60 \lambda_{\max})$.
If $A + s \ge P/3$, then $z \ge P/3$ satisfies (3) trivially. Otherwise
$W_{\mathrm{avail}} = P - (A + s) > \frac{2}{3} P \ge 40 \lambda_{\max}$, so
the number $L$ of complete blocks of $s_{\theta, \gamma}$ inside
$W_{\mathrm{avail}}$ obeys $L \lambda_{\max} > W_{\mathrm{avail}} - \lambda_{\max}$
and $L \ge 40 \ge 30$. The overlap covers weight
$\Delta \ge \frac{7}{29} L \lambda_{\min} > \frac{7}{29 \kappa}(P - A - s - \lambda_{\max})$.
Substituting into (1) at $r = 3$ ($c_0^+(3) = 4$) and using $A + s \le z$
gives (3), certifying $z > 0.0347\, P$ at $\kappa = 1$.

## Proof of clause (d)

**General morphic criterion.** Applying $\tau^{n - n_0}$ to
$u \succ T_{n_0}^2 \cdot 0$ gives
$u = \tau^{n - n_0}(u) \succ T_n^2 \cdot T_{n - n_0} \succ T_n^2 \cdot 0$ for
every $n \ge n_0$. If $A + s \ge P/2$, then $z \ge P/2$; otherwise
$W_{\mathrm{avail}} = P - (A + s) > P/2 \ge 2 w_{n_0}$. Taking the largest
$n \ge n_0$ with $2 w_n < W_{\mathrm{avail}}$ gives
$2 w_n < W_{\mathrm{avail}} \le 2 w_{n+1} \le 2 R_\tau w_n$, so
$W_{\mathrm{after}} > A + s + 2 w_n \ge \frac{1}{R_\tau} P$. Applying
`L13614 (a)` at index $0$, $r = 3$, and modulus $W_{\mathrm{after}}$ yields
both claimed inequalities.

**$k$-bonacci ($k \ge 3$).** Induction on $n \le k - 1$ gives
$T_n = T_{n-1} \cdots T_0 \cdot n$, whence
$T_k = \tau_k(T_{k-1}) = T_{k-1} \cdots T_1 T_0$, and applying $\tau_k^m$
gives $T_{k + m} = T_{k + m - 1} \cdots T_m$ for all $m \ge 0$. Since
$T_2 = 0102$ starts with $T_1 \cdot 0$ ($k \ge 3$) and
$T_0 \prec T_1 \prec \dots \prec T_{k+1}$, we have $T_{k+1} \succ T_1 \cdot 0$,
and therefore

$$
T_{k+3} \succ T_{k+2} T_{k+1}
= (T_{k+1} T_k \cdots T_2) T_{k+1}
\succ (T_{k+1} T_k \cdots T_2) T_1 \cdot 0
= T_{k+1}^2 \cdot 0.
$$

Furthermore, $0 < w_0 < w_1 < \dots$ implies
$w_{n+1} = w_n + (w_{n-1} + \dots + w_{n - k + 1}) < w_n + (w_{n-1} + \dots + w_{n - k}) = 2 w_n$
for every $n \ge k + 1$ and every choice of positive weights
$\lambda_0, \dots, \lambda_{k-1}$, giving $R_{\tau_k} \le 2$ uniformly.

**Baum–Sweet.** For every integer $m \ge 0$ and every
$n \in [5 \cdot 2^m, 6 \cdot 2^m)$, the binary expansion of $n$ begins with
`101`, which contains an isolated maximal run of zeros of odd length $1$;
hence $w_{\mathrm{BS}}[n] = 0$ identically on $[5 \cdot 2^m, 6 \cdot 2^m)$.
If $A + s \ge P/2$, then $z \ge P/2$ satisfies (4). Otherwise
$W_{\mathrm{avail}} = P - (A + s) > P/2 \ge 24 \lambda_{\max} \ge W(w_{\mathrm{BS}}[0 : 24))$.
Choosing the largest $m \ge 2$ with
$W(w_{\mathrm{BS}}[0 : 6 \cdot 2^m)) < W_{\mathrm{avail}}$ gives
$W_{\mathrm{avail}} \le W(w_{\mathrm{BS}}[0 : 6 \cdot 2^{m+1})) \le 12 \cdot 2^m \lambda_{\max}$.
Therefore the block $[5 \cdot 2^m, 6 \cdot 2^m)$ consists of
$r = 2^m \ge 4$ consecutive copies of $\mathcal{B}_0$ strictly inside
$W_{\mathrm{avail}}$, covering weight
$\Delta = 2^m \lambda_0 \ge \frac{\lambda_0}{12 \lambda_{\max}}(P - A - s)$.
Applying (1) with $c_0^+(4) = 3$ and substituting $A + s \le z$ yields (4),
certifying $z > 0.0158\, P$ at $\lambda_0 = \lambda_1$. $\blacksquare$
