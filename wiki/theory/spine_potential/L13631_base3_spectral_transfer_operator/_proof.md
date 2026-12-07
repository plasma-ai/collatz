---
name: theory/spine_potential/L13631_base3_spectral_transfer_operator/_proof
desc: |
  Proof of L13631: exact Base-3 shift-autocorrelation recurrence on Z/3^a Z,
  3-adic weight folding and block-L^k Minkowski contraction into the
  finite-rank Collatz-Wielandt operator on Z/(2*3^d)Z x Z/3^d Z, asymptotic
  rate bound, two-pass zero-FFT factored integer certification, and exact
  2-limb 72-bit cube and 3-limb 84-bit fourth-power identities.
tags: []
sources: []
created: 2026-12-07T12:19:40Z
updated: 2026-12-07T12:46:38Z
---

# theory/spine_potential/L13631_base3_spectral_transfer_operator/_proof

[[theory/spine_potential/L13631_base3_spectral_transfer_operator/_index|..]]

***

## Setup and distributional recurrence

Fix $y \in (0, 1)$. For every integer $a \ge 1$, the integer $2$ is a
primitive root modulo $3^a$ (by induction via $2^{2 \cdot 3^{j-1}} \equiv 1 + 3^j c_j \pmod{3^{j+1}}$
with $3 \nmid c_j$, starting from $2^2 = 4 \equiv 1 + 3 \pmod 9$), so
$P_a := \mathrm{ord}_{3^a}(2) = 2 \cdot 3^{a-1}$. For $g = (g_1, \dots, g_a) \in \mathbb{Z}_{\ge 1}^a$
with independent $\mathrm{Geom}(1 - y)$ coordinates
$\mathbb{P}(g_i = m) = (1 - y) y^{m-1}$, the normalized weight
$P_{a,y}(r) = ((1 - y)/y)^a G_{a,y}(r)$ is the exact probability mass
function of $X_a(g) \bmod 3^a$.

For $a \ge 2$, peeling off the first coordinate $g_1$ gives

$$
X_a(g_1, g_2, \dots, g_a)
= 2^{-g_1} + 3 \cdot 2^{-g_1} \sum_{j=2}^a 3^{j-2} 2^{-(g_2 + \dots + g_j)}
\equiv 2^{-g_1} \bigl(1 + 3 X_{a-1}(g_2, \dots, g_a)\bigr) \pmod{3^a}.
$$

Since $2^{-g_1} \bmod 3^a$ depends only on $e := g_1 \bmod P_a$, summing
$(1 - y) y^{m-1}$ over $m \ge 1$ with $m \equiv e \pmod{P_a}$ produces the
folded weights $w_a(e)$ ($\sum_{e \bmod P_a} w_a(e) = 1$) and the exact
distributional recurrence

$$
P_{a,y}(r)
= \sum_{e \in \mathbb{Z}/P_a\mathbb{Z}} w_a(e)
\sum_{\substack{r' \in \mathbb{Z}/3^{a-1}\mathbb{Z} \\ (3 r' + 1) 2^{-e} \equiv r \pmod{3^a}}}
P_{a-1,y}(r').
$$

Moreover, $G_{a,y}(r) = (y/(1 - y))^a P_{a,y}(r)$ gives
$B_{k,a}(y) = (y/(1 - y))^{2 k a} B_k[P_{a,y}]$, where
$B_k[P_{a,y}] = \sum_{x \bmod 3^a} \Gamma_{a,0}^{(3)}(x; y)^k$, and hence

$$
F_{k,a}^{(3)}(y) = \log_2\!\left(\frac{y}{1 - y}\right) + \frac{\log_2 B_k[P_{a,y}]}{2 k a}.
$$

## Proof of clause (a): exact Base-3 shift-autocorrelation recurrence

Fix $a \ge 2$, $\Delta \in \mathbb{Z}/P_a\mathbb{Z}$, and
$x \in \mathbb{Z}/3^a\mathbb{Z}$. Substituting the distributional recurrence
into both factors of
$\Gamma_{a,\Delta}^{(3)}(x; y) = \sum_{r \bmod 3^a} P_{a,y}(r) P_{a,y}(2^\Delta r + x)$
gives

$$
\Gamma_{a,\Delta}^{(3)}(x; y)
= \sum_{g, g' \in \mathbb{Z}/P_a\mathbb{Z}} w_a(g) w_a(g')
\sum_{\substack{r_1, r_2 \in \mathbb{Z}/3^{a-1}\mathbb{Z} \\ r \in \mathbb{Z}/3^a\mathbb{Z}}}
P_{a-1,y}(r_1) P_{a-1,y}(r_2)\,
\mathbf{1}_{(3 r_1 + 1) 2^{-g} \equiv r}\,
\mathbf{1}_{(3 r_2 + 1) 2^{-g'} \equiv 2^\Delta r + x},
$$

where congruences are modulo $3^a$. Eliminating $r$ from the two
indicators leaves the single congruence modulo $3^a$:

$$
(3 r_2 + 1) 2^{-g'} \equiv 2^{\Delta - g} (3 r_1 + 1) + x \pmod{3^a}.
$$

Multiply both sides by $2^{g'}$ (invertible modulo $3^a$) and put
$\Delta' := (g' - g + \Delta) \bmod P_a$:

$$
3 r_2 + 1 \equiv 3 \cdot 2^{\Delta'} r_1 + 2^{\Delta'} + 2^{g'} x \pmod{3^a},
$$

which rearranges to

$$
3(r_2 - 2^{\Delta'} r_1) \equiv 2^{\Delta'} - 1 + 2^{g'} x \equiv N_a(\Delta, g, g', x) \pmod{3^a}.
$$

For each fixed $(g, g', r_1)$, this congruence has a solution
$r_2 \in \mathbb{Z}/3^{a-1}\mathbb{Z}$ if and only if
$3 \mid N_a(\Delta, g, g', x)$, in which case $r_2$ is uniquely determined
modulo $3^{a-1}$ by

$$
r_2 \equiv 2^{\Delta'} r_1 + \frac{N_a(\Delta, g, g', x)}{3} \pmod{3^{a-1}}.
$$

Summing $P_{a-1,y}(r_1) P_{a-1,y}(2^{\Delta'} r_1 + N_a/3 \bmod 3^{a-1})$
over $r_1 \in \mathbb{Z}/3^{a-1}\mathbb{Z}$ gives
$\Gamma_{a-1,\Delta'}^{(3)}(N_a/3 \bmod 3^{a-1}; y)$ (since $P_{a-1} \mid P_a$,
$2^{\Delta'} \bmod 3^{a-1}$ depends only on $\Delta' \bmod P_{a-1}$). This
proves clause (a).

## Proof of clause (b): finite-rank Base-3 Collatz–Wielandt operator

Fix $d \ge 1$ and put $P_d' := 2 \cdot 3^d = \mathrm{ord}_{3^{d+1}}(2)$.
For every $a \ge d + 2$, we have $P_d' \mid P_{a-1} = 2 \cdot 3^{a-2}$ and
$P_d' \mid P_a = 2 \cdot 3^{a-1}$. Moreover, for every
$\bar{e} \in \{1, \dots, P_d'\}$, the geometric series of $w_a$ over the
coset $e \equiv \bar{e} \pmod{P_d'}$ folds exactly to $\tilde{w}_d(\bar{e})$:

$$
\sum_{\substack{e \in \mathbb{Z}/P_a\mathbb{Z} \\ e \equiv \bar{e} \pmod{P_d'}}} w_a(e)
= \sum_{\substack{m \ge 1 \\ m \equiv \bar{e} \pmod{P_d'}}} (1 - y) y^{m-1}
= \tilde{w}_d(\bar{e}).
$$

### Step 1: exact contraction for $a \ge d + 2$

Fix $a \ge d + 2$, $r \in \mathbb{Z}/P_d'\mathbb{Z}$,
$\Delta \in \mathbb{Z}/P_a\mathbb{Z}$ with $\Delta \equiv r \pmod{P_d'}$,
and $w \in \mathbb{Z}/3^d\mathbb{Z}$. Partition the residue class
$C_a(w) := \{x \in \mathbb{Z}/3^a\mathbb{Z} : x \equiv w \pmod{3^d}\}$
into its three lifts modulo $3^{d+1}$:

$$
C_a^{(c)}(w)
:= \bigl\{x \in \mathbb{Z}/3^a\mathbb{Z} : x \equiv w + c \cdot 3^d \pmod{3^{d+1}}\bigr\}
\qquad (c \in \{0, 1, 2\}).
$$

Fix $c \in \{0, 1, 2\}$ and a pair $(g, g') \in (\mathbb{Z}/P_a\mathbb{Z})^2$,
and let $\bar{g} = g \bmod P_d'$, $\bar{g}' = g' \bmod P_d'$, and
$\bar{\Delta}' = (\bar{g}' - \bar{g} + r) \bmod P_d'$, so
$\Delta' \equiv \bar{\Delta}' \pmod{P_d'}$. Because $3^{d+1} \mid 3^a$ and
$\mathrm{ord}_{3^{d+1}}(2) = P_d'$, for every $x \in C_a^{(c)}(w)$ we have

$$
N_a(\Delta, g, g', x)
\equiv 2^{\bar{\Delta}'} - 1 + 2^{\bar{g}'}(w + c \cdot 3^d)
\equiv \bar{N}(\bar{\Delta}', \bar{g}', w + c \cdot 3^d) \pmod{3^{d+1}}.
$$

Hence the divisibility indicator $\mathbf{1}_{3 \mid N_a(\Delta, g, g', x)}$
is constant on $C_a^{(c)}(w)$ and equals
$\mathbf{1}_{3 \mid \bar{N}(\bar{\Delta}', \bar{g}', w + c \cdot 3^d)}$.
When this divisibility holds, the map
$x \mapsto N_a(\Delta, g, g', x)/3 \bmod 3^{a-1}$ sends $C_a^{(c)}(w)$
bijectively onto
$\{x' \in \mathbb{Z}/3^{a-1}\mathbb{Z} : x' \equiv \bar{N}/3 \pmod{3^d}\}$
because $2^{g'}$ is invertible modulo $3^a$ and $x \mapsto x + 3^{d+1} t$
shifts $N_a/3$ by $2^{g'} 3^d t$.

Applying clause (a) and Minkowski's triangle inequality in $\ell^k(C_a^{(c)}(w))$
over $(g, g') \in (\mathbb{Z}/P_a\mathbb{Z})^2$ yields

$$
\begin{aligned}
\left(\sum_{x \in C_a^{(c)}(w)} \Gamma_{a,\Delta}^{(3)}(x; y)^k\right)^{1/k}
&\le \sum_{g, g' \in \mathbb{Z}/P_a\mathbb{Z}} w_a(g) w_a(g')\,
  \mathbf{1}_{3 \mid \bar{N}}\,
  \left(\sum_{\substack{x' \in \mathbb{Z}/3^{a-1}\mathbb{Z} \\ x' \equiv \bar{N}/3 \pmod{3^d}}}
  \Gamma_{a-1,\Delta'}^{(3)}(x'; y)^k\right)^{1/k} \\
&\le \sum_{\bar{g}, \bar{g}' \in \mathbb{Z}/P_d'\mathbb{Z}}
  \left(\sum_{g \equiv \bar{g}} w_a(g)\right)
  \left(\sum_{g' \equiv \bar{g}'} w_a(g')\right)
  \mathbf{1}_{3 \mid \bar{N}}\,
  \overline{W}_{a-1}^{(d)}\!\left(\bar{\Delta}', \frac{\bar{N}}{3} \bmod 3^d\right) \\
&= \bigl(M_c^{(3)} \overline{W}_{a-1}^{(d)}\bigr)(r, w).
\end{aligned}
$$

Raising to the $k$-th power, summing over $c \in \{0, 1, 2\}$, taking the
$k$-th root, and maximizing over $\Delta \equiv r \pmod{P_d'}$ proves
clause (b.1).

### Step 2: Collatz–Wielandt asymptotic Base-3 rate bound

The operator $\mathcal{T}_{d,y,k}^{(3)}$ is order-preserving and positively
homogeneous of degree $1$ on $\mathbb{R}_{\ge 0}^{P_d' \times 3^d}$. Given
$V > 0$ and $\Lambda > 0$ with $\mathcal{T}_{d,y,k}^{(3)}(V) \le \Lambda V$,
put $C_0 := \max_{r, w} \overline{W}_{d+1}^{(d)}(r, w) / V(r, w) < \infty$.
Induction using clause (b.1) gives
$\overline{W}_a^{(d)} \le C_0 \Lambda^{a - (d+1)} V$ for every $a \ge d + 1$,
so

$$
B_k[P_{a,y}]
= \sum_{w \in \mathbb{Z}/3^d\mathbb{Z}} \sum_{x \in C_a(w)} \Gamma_{a,0}^{(3)}(x; y)^k
\le C_0^k \Lambda^{k(a - d - 1)} \sum_{w \in \mathbb{Z}/3^d\mathbb{Z}} V(0, w)^k.
$$

Substituting into $F_{k,a}^{(3)}(y) = \log_2(y/(1 - y)) + (\log_2 B_k[P_{a,y}])/(2 k a)$
yields

$$
F_{k,a}^{(3)}(y) \le \log_2\!\left(\frac{y}{1 - y}\right) + \frac{1}{2}\log_2 \Lambda +
\frac{\log_2\!\bigl(C_0^k \Lambda^{-k(d+1)} \sum_{w \bmod 3^d} V(0, w)^k\bigr)}{2 k a}.
$$

Taking $\limsup_{a \to \infty}$ and absorbing the $O(1/a)$ term below any
$\varepsilon > 0$ for all $a \ge a_0$ proves clause (b.2).

## Proof of clause (c): zero-FFT factored exact integer certification

Fix $1 \le K_{\mathrm{cut}} < P_d'$, $W_1 \in \mathbb{Z}_{\ge 1}$
($W_p = W_1^2$), $V \in \mathbb{Z}_{\ge 1}^{P_d' \times 3^d}$ with
$V_{\max} = \max V$, and integers $\overline{w}(e) \ge W_1 \tilde{w}_d(e)$
($1 \le e \le K_{\mathrm{cut}}$) and
$\tau_{\mathrm{tail}} \ge W_p (1 - S_{\mathrm{head}}^2) V_{\max}$.

Split the double sum defining $(M_c^{(3)} V)(r, w)$ over
$(\bar{g}, \bar{g}') \in (\mathbb{Z}/P_d'\mathbb{Z})^2$ into the head set
$H := \{1, \dots, K_{\mathrm{cut}}\}^2$ and its complement $H^c$.

- *Tail bound:* Since every entry of $V$ is at most $V_{\max}$ and
  $\mathbf{1}_{3 \mid \bar{N}} \le 1$,
  $$
  \sum_{(\bar{g}, \bar{g}') \in H^c} \tilde{w}_d(\bar{g}) \tilde{w}_d(\bar{g}')\,
  \mathbf{1}_{3 \mid \bar{N}}\, V\!\left(\bar{\Delta}', \frac{\bar{N}}{3} \bmod 3^d\right)
  \le V_{\max} \left(1 - \Bigl(\sum_{e=1}^{K_{\mathrm{cut}}} \tilde{w}_d(e)\Bigr)^2\right)
  = V_{\max} (1 - S_{\mathrm{head}}^2)
  \le \frac{\tau_{\mathrm{tail}}}{W_p},
  $$
  where $\sum_{e=1}^{K_{\mathrm{cut}}} \tilde{w}_d(e) = \frac{1 - y}{1 - y^{P_d'}} \sum_{e=1}^{K_{\mathrm{cut}}} y^{e-1} = (1 - y^{K_{\mathrm{cut}}})/(1 - y^{P_d'}) = S_{\mathrm{head}}$.

- *Factored head bound:* On $H$, we have $\tilde{w}_d(\bar{g}) \tilde{w}_d(\bar{g}') \le \overline{w}(\bar{g}) \overline{w}(\bar{g}') / W_p$.
  For each fixed $(\bar{g}, \bar{g}') \in H$, putting $s := (r - \bar{g}) \bmod P_d'$
  gives $(s + \bar{g}') \bmod P_d' = (\bar{g}' - \bar{g} + r) \bmod P_d' = \bar{\Delta}'$.
  Substituting into the definition of $S_c$ and $\mathrm{acc}_c$ yields
  $$
  \begin{aligned}
  \mathrm{acc}_c(r, w)
  &= \sum_{g=1}^{K_{\mathrm{cut}}} \overline{w}(g)
    \sum_{g'=1}^{K_{\mathrm{cut}}} \overline{w}(g')\,
    \mathbf{1}_{3 \mid \bar{N}((r - g + g') \bmod P_d', g', w + c \cdot 3^d)}\,
    V\!\left((r - g + g') \bmod P_d', \frac{\bar{N}}{3} \bmod 3^d\right) \\
  &\ge W_p \sum_{(\bar{g}, \bar{g}') \in H} \tilde{w}_d(\bar{g}) \tilde{w}_d(\bar{g}')\,
    \mathbf{1}_{3 \mid \bar{N}}\, V\!\left(\bar{\Delta}', \frac{\bar{N}}{3} \bmod 3^d\right).
  \end{aligned}
  $$

Combining the head and tail bounds gives
$(M_c^{(3)} V)(r, w) \le (\mathrm{acc}_c(r, w) + \tau_{\mathrm{tail}})/W_p \le U_c(r, w)$
entrywise for $c \in \{0, 1, 2\}$.

If $p_R, q_R \in \mathbb{Z}_{\ge 1}$ satisfy
$\sum_{c=0}^2 U_c(r, w)^k \le \lfloor p_R V(r, w) / q_R \rfloor^k$ at every
$(r, w)$, then since $\lfloor p_R V / q_R \rfloor \le (p_R / q_R) V$, taking
$k$-th roots gives $\mathcal{T}_{d,y,k}^{(3)}(V) \le (p_R / q_R) V$, and
clause (b.2) yields
$\limsup_{a \to \infty} F_{k,a}^{(3)}(y) \le \log_2(y/(1 - y)) + \frac{1}{2}\log_2(p_R / q_R)$.

Finally, we verify the exact multi-limb integer identities used for
overflow-free signed 64-bit checks:

- *2-limb 72-bit cube ($0 \le x < 2^{24}$):* write $x^2 = 2^{24} q + r$
  with $0 \le q, r < 2^{24}$ (here $x^2 < 2^{48}$). Put
  $\mathrm{hi} := q x + \lfloor r x / 2^{24} \rfloor$ and
  $\mathrm{lo} := (r x) \bmod 2^{24}$. Then $r x < 2^{48}$,
  $q x < 2^{48}$, $\mathrm{hi} < 2^{48}$, and
  $2^{24} \mathrm{hi} + \mathrm{lo} = 2^{24} q x + r x = x^3$. Summing three
  pairs $(\mathrm{hi}_c, \mathrm{lo}_c)$ with carry propagation modulo
  $2^{24}$ stays below $3 \cdot 2^{48} + 2 < 2^{50} \ll 2^{63} - 1$.

- *3-limb 84-bit fourth power ($0 \le x < 2^{21}$):* write
  $x^2 = 2^{21} q + r$ with $0 \le q, r < 2^{21}$ (here $x^2 < 2^{42}$). Put
  $\mathrm{lo} := r^2 \bmod 2^{21}$,
  $m_{\mathrm{raw}} := 2 q r + \lfloor r^2 / 2^{21} \rfloor$,
  $\mathrm{mid} := m_{\mathrm{raw}} \bmod 2^{21}$, and
  $\mathrm{hi} := q^2 + \lfloor m_{\mathrm{raw}} / 2^{21} \rfloor$. Every
  intermediate stays below $2^{43} + 2^{21} \ll 2^{63} - 1$, and
  $2^{42} \mathrm{hi} + 2^{21} \mathrm{mid} + \mathrm{lo} = 2^{42} q^2 + 2^{21}(2 q r) + r^2 = (2^{21} q + r)^2 = x^4$.
  Summing three triples with base-$2^{21}$ carry propagation stays below
  $3 \cdot 2^{43} \ll 2^{63} - 1$. $\square$
