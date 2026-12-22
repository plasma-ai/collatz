---
name: theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_proof
desc: |
  Proof of L13719 using a Padé profile and grid kernels constructed from
  polynomials of degree at most 79 for c > 0.04824224714425, the
  quadratic-band dual wall for triangular cost c < 4933/100000, exact b = 1/2 endpoint local
  renewal with linear horizon, finite-k coupling (-1/4 k ln k) and
  pinned-bridge B_pin, exceptional-moment bracket (281723/62212, 225/49]
  of width < 0.064, and exhaustive exact M_11 = 3,118,956,667,413,107,126,283.
tags: []
sources: []
created: 2026-12-08T15:10:00Z
updated: 2026-12-17T07:48:43Z
---

# theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_proof

[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_index|..]]

***

## Standing notation

Set $\alpha := \log_2 3$, $\delta := \alpha - 1$, $q_0 := 2/3$, and
$\lambda_b := 8 / 3^b$ for $b \in \{2, 3, 4\}$ with letter probabilities
$p_2 = p_4 = 1/4$ and $p_3 = 1/2$. Put $g(x) := (3 + \cos(2\pi x))/4$,
$z_0 = x$, $z_{j+1} = \lambda_{b_{j+1}} z_j$,
$\Phi_n(x) := \mathbb{E}\prod_{j=0}^{n-1} g(z_j)$, and
$\phi(x) := \mathbb{E}\prod_{j \ge 0} g(z_j)$. In the `L13506` paid-move
game, a paid move satisfies $8 y = 3^b x + d$ ($b \in \{2, 3, 4\}$,
$|d| \le 44$, $y \ge 1$) and a free move is $x \mapsto 27 x / 8$ when
$8 \mid x$; $M_k$ is the maximum reachable in $k$ paid moves from $1$.

---

## Proof of (a): uniform covering record `c > 0.04824224714425` and quadratic-band wall

### Column-shortened Padé shell inequality and positive-Fourier kernels

Fix $(D, e, V, a) := (29882, 12929, 50683, 23259) / 10^5$, flat grid
radius $M := 19/654 + 10^{-10}$, and $B_0 := 2\alpha M$. For slack
$\eta > 0$, put $w := D - \eta$, $\kappa := \delta - \eta$,
$\theta := (1 - (1 + 3\delta) D)/\delta - \eta$, $s := \theta + w$,
$T := 1 + \theta$, $E := \theta - 1 + V + a$,
$J := (D + e)\ln(1 + e/D) - e$, and choose $C > 0$ so that

$$\kappa(s + 2 w - 1) - \eta - B_0(2 - 3 w + 2 J) - \frac{C}{2}\bigl(a^2 + (V - a)^2 + E^2\bigr) \;=\; 0.$$

(At $\eta = 0$, all 17 strict positivity gates
$a, D - a, V - a, 1 - D - V + a, s - e, 1 - D - e, 1 - V - e, E, s - E, \theta, 1 - \theta, B_0, C, \delta - B_0 e / D - C E, \delta + B_0 - C a, 1 - \delta - B_0, \delta(1 + D) - \alpha D > 0$
hold in 192-bit `flint.arb` ball arithmetic, hence persist for all
sufficiently small $\eta > 0$.) Put $f(y) := B_0 (e - y)_+ / (D + y)$,
$g_0(y) := C(y - 1 + V)_+$, and $b(y) := B_0 + f(y) + g_0(y)$, with
allowed grid radius $b(y)/(2\alpha)$. Set $r := s - p$ and define input
and output budgets

$$K_1(p) := \kappa + B_0 - C(a - p + \theta)_+ \quad (\theta \le p \le s),$$

$$K_2(p) := \kappa - f(r) - C(r - 1 + V - w + a)_+ \quad (0 \le p \le s),$$

$$G(s + t) := \kappa + 2 B_0 + f(t) + C(t - 1 + w + V - a)_+ \quad (0 \le t \le 1 - w).$$

Integrating $\int_0^e f = B_0 J$ and the three linear positive parts
shows that the input integral minus the output integral equals $\eta > 0$.

For $v \ge 2$, $K := \lfloor \log_{3/2} v \rfloor$, and
$a_j := \operatorname{round}(v q_0^{K - j})$, the defects
$d_j := 2 a_{j+1} - 3 a_j$ are integers of magnitude at most
$\lfloor(2+3)/2\rfloor=2$ by the two rounding errors. The adjacent
values $8/5,12/5,18/5$ round to $2,2,4$, giving defects $-2,2$.
On any shell of length $n$ starting at $j_0 = D n + O(1)$ we have

$$Z + \sum_{i < n} d_{j_0+i} q_0^i \;=\; V_*, \qquad Z := 3 a_{j_0}, \quad V_* := 3 q_0^n a_{j_0 + n},$$

with $Z, V_* = 2^{\delta D n + O(1)}$ and $v_2(V_*) \ge n$. Grouping
events at nearest grid indices of
order $m_0$ and stride $H = n / m_0$ into $S(X)$ ($S(1) = V_* - Z$),
index $j$ of budget $k$ carries weight
$q_0^{\lfloor H j \rfloor} 6^{-\lfloor H k / (2\alpha) \rfloor}$ times an
integer of $\le H k + O(1)$ bits, clearing displacements of either sign
up to $H k / (2\alpha)$. Indeed, for displacements $|u|\le R$
each date occurs once, so the cleared coefficient has magnitude at most
$2\sum_{u=-R}^R 2^{R+u}3^{R-u}\le6\cdot9^R$.
Form free $L$ on $[\theta, s] m_0$ (budget $K_1$)
and $P_2 = \sum_j A_j X^j$ on $[0, s] m_0$ (budget $K_2$); set
$d_r := \min((r - 1 + V)_+, w - a)$,
$S_j := S_{\le \lfloor m_0(r - d_r) \rfloor}$,
$P_1 := L - 2\sum_j A_j X^j S_j$,
$P_0 := -(P_1 S + P_2 S^2)_{\le \lfloor s m_0 \rfloor}$, and
$F := P_0 + P_1 Y + P_2 Y^2$. Then $\operatorname{ord}_X F_Y(X, S) \ge \theta m_0 - O(1)$,
every surviving pair in row $s + t$ from $(S - S_j)^2 - S_j^2$ has
indices between $r - d_r$ and $t + d_r$ (convexity gives
$f(r - d_r) = f(r)$, $f(t + d_r) \le f(t)$, and
$g_0(r - d_r) = C(r - 1 + V - w + a)_+$, matching $G$), and linear terms
match via $s + t - p - 1 + V = (a - p + \theta) + (t - 1 + w + V - a)$.
When floor/cover errors $O(1 + H/m_0 + \Delta + \ln n)$ are $o(\eta H)$,
the surplus $\eta > 0$ gives a nonzero difference with
$\operatorname{ord}_X F(X, S) \ge T m_0 - O(1)$.

Specialization $F(1, -Z) = F(1, S(1)) - V_* F_Y(1, S(1)) + V_*^2 P_2(1)$
has $v_2 \ge T n - O(H + \Delta + \ln n)$, denominator dividing
$2^{O(H + \Delta + \ln n)} 3^{s n + O(H + \Delta + \ln n)}$, and magnitude
$\le 2^{2\delta D n + o(n)}$; since $T - \alpha s - 2\delta D = (1 + 2\delta)\eta > 0$,
we get $F(1, -Z) = 0$. If $P_2 \ne 0$, first-digit dominance
($K_2 \le \delta - \eta$) gives $|P_2(1)| \ge 2^{-\delta s n - O(\cdot)}$,
contradicting $D > w$ against the $F(1, S(1))$ and $V_* F_Y(1, S(1))$
tails; if $P_2 = 0$, the last nonzero digit of $L$ survives $3$-adic
clearing ($\sup K_1 < \alpha$) and carries $2^{\theta n - O(\cdot)}$,
giving $|L(1)| \ge 2^{(\theta - \alpha s) n - O(\cdot)}$, contradicting
$\delta(1 + D) > \alpha w$.

To select the grid multiplier $m_0$, for coprime $2 \le m \le 80$ and
$18 m \le q \le 35 m$, let $P(\cos 2\pi x) = \sum p_j e^{2\pi i j x}$ be
the monic polynomial with roots $\cos(2\pi h / q)$ at paired floor/ceiling
indices $h \in \{\lfloor q j / m \rfloor, \lceil q j / m \rceil\}$
($1 \le j < m/2$) plus the single root $\cos(2\pi \lfloor q/2 \rfloor / q)$
when $m$ is even. Coprimality makes the two indices in each pair
distinct. No grid point of order $q$ lies strictly inside a root pair
or below the single root when present. Thus $P(\cos(2\pi k/q))\ge0$
for all $k$ and $P(1)>0$. The degree is $m-1$, so both grid averages
of orders $q$ and $m$ equal $p_0>0$. Tent-interpolating $p_j / p_0$ at
$j / q$ produces a kernel of value $1$ at $0$, support radius $m / q$,
nonnegative Fourier coefficients
$\frac{\operatorname{sinc}^2(\pi k / q)}{q p_0} P(\cos(2\pi k / q)) \ge 0$,
and mean $P(1)/(q p_0) = m / (q \cdot \mathrm{den})$ where
$\mathrm{den} = 1 + 2 \sum_{1 \le j < m/2} P(\cos 2\pi j/m)/P(1) + \mathbf{1}_{2 \mid m} P(-1)/P(1)$.
Let $\mu(y)$ be the maximum available kernel mean at radius $\le b(y)/(2\alpha)$
(including the triangular kernel of mean equal to its radius). Fejér
averaging the product kernel over integer multiples of the shell
representatives (after an initial multiplier $\lceil P_*^6 \rceil$,
$P_* := 2 + \log_2(K / (1 + \Delta))$) forces

$$\sum_i \ln\frac{1}{\mu(y_i)} \;\ge\; \ln\frac{n}{1 + \Delta} - O_\eta(\ln P_*),$$

otherwise a nonzero multiplier realizes the grid tolerance with stride
$> (1 + \Delta) P_*^8$, contradicting the Padé exclusion above. Averaging
disjoint shells of ratio $1 + 1/D$ over logarithmic starting phase gives
each representative mean charge $I / \ln(1 + 1/D)$ where
$I = \int_0^1 \ln(1/\mu(y))\,dy/(D + y)$, and summing over shells as
$K / (1 + \Delta) \to \infty$ then $\eta \downarrow 0$ yields
$C_\Delta(\mathcal{A}(v)) \ge (c - o(1))(\log_2(K / (1 + \Delta)))^2$
with $c = (\ln 2)^2 / (2 I)$.

Live 192-bit `flint.arb` certification in [evidence/main.py](evidence/main.py)
verifies all 17 positivity gates, all 33,405 coprime kernels
($2 \le m \le 80$, $18 m \le q \le 35 m$), and the outward-rounded lower-mean
quadrature with 65,536 cells per varying piece and exact logarithmic weights
$\ln((D + v)/(D + u))$, proving

$$c \;>\; \frac{4824224714425}{10^{14}} \;=\; 0.04824224714425.$$

### Even dates on a fixed positive shortcut orbit

For coprime positive integers $p,d$ with $d$ odd and $x=p/d$,
write $\mathcal E_N(x)$ for the even input dates of the shortcut
orbit in $[0,N)$. We claim that as $N/(1+\Delta)\to\infty$,
$$
C_\Delta(\mathcal E_N(x))\ge
(c-o_x(1))\left(\log_2\frac{N}{1+\Delta}\right)^2.
$$

Keep the odd denominator $d$ fixed. Reduction by an odd factor preserves
numerator parity. Write $p_0=p$,
$2p_{t+1}=p_t$ for even $p_t$ and $2p_{t+1}=3p_t+d$ otherwise.
Let $E_t=\#\mathcal E_t(x)$ and $w_t=3^{E_t}(p_t+d)$. Then
$q_0 w_{t+1}-w_t=d\,3^{E_t}\mathbf1_{2\mid p_t}$.
With $v=w_N$ this gives
$$
q_0^{N-t}v-w_t
=d\sum_{\substack{t\le j<N\\2\mid p_j}}3^{E_j}q_0^{j-t}.
$$
The exponents $E_j$ in the sum run once through
$E_t,\ldots,E_N-1$. Hence $p+d\le q_0^N v\le(p+d)3^{E_N}$.
Put $h=\lceil\log_{3/2}((p+d)3^{E_N})\rceil$. Then $0\le J:=K-N\le h$.

If $0\le t<N$ and $[t,t+h]$ contains no date of $\mathcal E_N(x)$,
the error above at both $t$ and $t+1$ is at most
$d q_0^h(3^{E_N}-1)/2<1/2$. Thus $a_{J+t}=w_t$ and
$a_{J+t+1}=w_{t+1}$, giving zero defect. Extend each interval
covering $\mathcal E_N(x)$ by $h$ to the left and translate by $J$.
One more interval covers the prefix $[0,J)$. Consequently
$$
C_{\Delta+h}(\mathcal A(v))\le 1+F,\qquad
F=C_\Delta(\mathcal E_N(x)).
$$
Write $L=\log_2(N/(1+\Delta))$. It suffices to consider
$F\le(c+1)L^2$. Then $E_N\le(1+\lfloor\Delta\rfloor)F$, so
$1+\Delta+h=O_x((1+\Delta)(1+L)^2)$. Since $K\ge N$,
$$
\log_2\frac{K}{1+\Delta+h}\ge L-2\log_2(1+L)-O_x(1).
$$
Applying the uniform rounded bound proves the claim.

Fixing the start matters. For $p=2^N-1$, $d=1$, we have
$p_t+1=3^t2^{N-t}$ up to $N$, so the first $N$ inputs are all odd.

### Transfers to `A` and `B`

- **Transfer to $A$:** Reverse a $k$-move `L13506` path $1 \to M_k$, let
  $D_j$ be cumulative $b - 3$, and lift reference states by $3^{k + D_j}$
  (initial size $3^k M_k$). Every free macrostep splits into three
  integral $2/3$ steps, and paid additive errors $O(3^{2 k})$ decay below
  $1/4$ in $O(k + 1)$ free steps, covering the deterministic defects by
  $k + O(1)$ intervals of diameter $O(k + 1)$. Applying the covering
  bound yields $A \le (\ln 2)/\sqrt{c} = \sqrt{2 I} < 3155816165081 / 10^{12}$.
- **Transfer to $B$:** Put $H_1 := \lceil 1 + \ln|\xi|/\ln(9/8) \rceil$,
  $L_* := \log_2 H_1$, and run the crossing blocks of (b)(i) until phase
  drops below $16$. Outside probability $\exp(-\Omega((\ln H_1)^4))$
  (by $\cosh u \le e^{u^2/2}$ and a union bound), every length-$t$
  subinterval has centered drift $O(\sqrt{t}(\ln H_1)^2)$. More than
  $K_0 L_*^3$ blocks already beat $B$ by fixed contraction. Otherwise,
  marking crossings with $s \ge H_1^\gamma$ on shells of residual time
  $[t, (1 + 1/D) t]$ and lifting rounded states by $3^{W + D_j}$
  ($W = O(\sqrt{t}(\ln H_1)^2)$) covers deterministic defects with
  widths $W_t = (H_1^\gamma + \sqrt{t})\operatorname{polylog} H_1$.
  At $p = \ln t / \ln H_1 > \gamma$, the shell inequality charges
  $(p - \max(\gamma, p/2))\ln H_1 - O(\ln\ln H_1)$. Integrating over
  $\gamma \in [0, p]$ and $p \in [0, 1]$ gives
  $\int_0^1 (\int_0^{p/2} \frac{p}{2}\,d\gamma + \int_{p/2}^p (p - \gamma)\,d\gamma)\,dp = \int_0^1 \frac{3 p^2}{8}\,dp = \frac{1}{8}$,
  yielding $\sum \ln_+(s / s_*) \ge (c/4 - o(1)) L_*^2 \ln H_1$. By
  Clause (b)(i), compensating each block by
  $\exp(a_0 + \frac{1}{2}\ln_+(s / s_*))$ gives a supermartingale, so
  stopping proves $B \ge c \ln 2 / 8 > 4179872198 / 10^{12}$.

### Shifted/shortened quadratic-band obstruction (`c < 4933/100000`) and box factorization

Here the continuum termwise budget model uses the triangular mean
$b(y)/(2\alpha)$ and cost $\ln(2\alpha/b(y))$. In this subsection $I$
denotes the integral of this cost against $dy/(D+y)$ and
$c=(\ln 2)^2/(2I)$. Allowing a larger mean $\mu(y)$ decreases the
cost, so a lower bound on this $I$ need not hold for the integral
using the best available kernels.

In this model any constraint
$\int_0^1 k(y) b(y)\,dy < A$ ($k > 0$ a.e., $L := \ln(1 + 1/D)$) obeys
Jensen's inequality under the probability measure $dy / (L(D + y))$
applied to $b(y) k(y) L(D + y)$ in the form

$$I \;=\; \int_0^1 \frac{\ln(2\alpha / b(y))}{D + y}\,dy \;>\; L\ln\frac{2\alpha L}{A} + \frac{L}{2}\ln(D(1 + D)) + \int_0^1 \frac{\ln k(y)}{D + y}\,dy.$$

Pair a quadratic band $[l,u]$ with a linear band $[s-w,s]$. Take
$D>0$, $0\le w\le s$, $0\le l<u\le s$, and $0<b(y)\le2\alpha$ on
$[0,1]$. Put $R=s-u$, $h=u-l$ and $U=1-2w$. We assume
$$
 s\le1+w,\qquad R\ge(w-D)_+,\qquad
 R+h\le(1-w)/\delta-2D,\qquad \alpha w<\delta(1+D).
$$
In particular $w<1/2$. Let the nonnegative integrable input budgets
$L_1(r),L_2(r)$ at $s-r$ have domains $[0,w]$ and $[R,R+h]$,
respectively, with $L_2\le\delta$. Require an integrable output budget
$G(t)$ at $s+t$, $0\le t\le1-w$, satisfying pointwise
$$
 G(t)\ge L_1(r)+b(r+t),\qquad
 G(t)\ge L_2(r)+2b((r+t)/2)
$$
on the respective column ranges, and require
$$
 \int_0^{1-w}G(t)\,dt<
 \int_0^w L_1(r)\,dr+\int_R^{R+h} L_2(r)\,dr .
$$
The second inequality on $G$ uses just the diagonal term. Both copies of
an event lie on the same side of its column cutoff, giving coefficient
$+1$ or $-1$. Additional row constraints only restrict this model.

If $h\le U$,
matching linear columns to $t = U + r$ and averaging quadratic columns
over $[R, R + h] \times [0, U]$ leaves unused quadratic coefficient
$1 - U/h \le 0$, precluding positive surplus. For $h > U$, matching
linear columns $0 \le r \le R/3$ to $t = r$ and the rest to $t = U + r$,
and taking $r = R + \frac{h}{U}(t - R/3)$ on $R/3 \le t \le R/3 + U$
leaves unused input mass $\le \delta B$ ($B := h - U$). Setting
$E := D + 2 R / 3$ and $K := 8 U / (2 U + B)$, Jensen's inequality gives

$$I \;>\; \frac{L}{2}\ln\frac{\alpha^2 L^2 D(1 + D)}{\delta^2 B^2} + (\ln K)\ln\frac{E + U}{E} + \ln(1 + K)\ln\frac{E + U + B/2}{E + U}.$$

The right side decreases in $B$ (derivative $\le -L/B + (\ln 5)/(2 E + 2 U + B) < 0$),
so it suffices to bound it at $B = \min(3 w, (1 - w)/\delta - 1 + 2 w - 2 D) - R$.
Exact-integer branch-and-bound box enclosure in
[evidence/main.py](evidence/main.py) (treating $D < 3/100$ by evaluating
the weight at $3/100$ with $D = 0$ width, valid since $\ln(2\alpha/b) \ge 0$)
certifies $2 \cdot 4933 \cdot I > 100000 (\ln 2)^2$ on every admissible
box, proving $c < 4933/100000 < 1/20$.

Finally, for any continuous positive-definite $F\ge0$ supported on
$E \times D$, $g(x) := \int F(x, y)\,dy$ is positive definite on $E$ and
$h(y) := F(0, y)$ is positive definite on $D$, giving
$\iint F = \int g \le T(E) g(0) = T(E)\int h \le T(E) T(D) F(0, 0)$,
and products of nonnegative kernels approaching the two suprema give
the reverse bound. Thus $T(E \times D) = T(E) T(D)$.

---

## Proof of (b): exact endpoint renewal (`b = 1/2`) and game–transform coupling

### Part (i): exact `b = 1/2` local renewal with linear horizon

**Small initial block gain.** Starting a block at $z = 3^s u + e$
($3 \nmid u$, $|e| \le 1/2$, $s = v_3(\operatorname{round}(z)) \ge 0$,
with $s = \infty$ if $\operatorname{round}(z) = 0$), let
$J := \min\{r \ge 1 : S_r > s\}$ be the crossing time ($S_r = \sum_{i=1}^r b_i$).
Since every letter $b_i \ge 2$, we have $J \le \lfloor s/2 \rfloor + 1$
deterministically. For overshoot $d \in \{1, 2, 3, 4\}$ and crossing
letter $b$, $\Pr(J = j + 1, b_{j+1} = b, S_{j+1} = s + d) = p_b 4^{-j}\binom{2 j}{s + d - b - 2 j} = O((1 + s)^{-1/2})$,
with mass $O(s^{-10})$ outside $O(\sqrt{s}\ln(2 + s))$ indices around
$s / 3$ (by ratio comparison $\binom{2 j}{j + w}/\binom{2 j}{j} \le e^{-w^2 / (2 j)}$).
At the crossing, $z_J$ differs from $8^{j + 1} u / 3^d$ by
$O((8/9)^{s/4})$. Skip the first post-crossing mask and take
$k := \lfloor (\log_3 s)/10 \rfloor$ following masks. Expanding the
product of $k$ masks for fixed future letters, every nonconstant Fourier
term has a uniquely highest ternary denominator $3^\nu$ ($\nu \ge 3$,
since the first mask was skipped). Because
$\operatorname{ord}_{3^\nu}(8) = 2 \cdot 3^{\nu - 2}$ (inducting via
$(1 + 3^m v)^3 \equiv 1 + 3^{m + 1} v \pmod{3^{m + 2}}$ from
$8^2 = 1 + 7 \cdot 9$), powers of $8$ fill the two residue classes
$\pm 1 \bmod 9$ modulo $3^\nu$, so every nonconstant term averages to $0$
over one period dividing $2 \cdot 3^{d + 4 k} = O(s^{2/5})$, giving exact
period mean $(3/4)^k$. Summing over the central $O(\sqrt{s}\ln(2 + s))$
indices with $4^{25} > 3^{30}$ yields block expected product
$O(s^{-1/50})$, with deterministic block duration
$\le \lfloor s/2 \rfloor + k + 3 = \lfloor s/2 \rfloor + O(\ln(2 + s))$.
Uniformly across all $s \ge 0$, at the crossing edge the two adjacent
rounded integers $n, n'$ cannot satisfy $8 n = 3^b n'$ (since $S_J > s$),
so $\max(|n - z_{J-1}|, |n' - z_J|) \ge 1/(8 + 3^b) \ge 1/89$; including
both adjacent masks yields a uniform fixed contraction $\rho < 1$. Start
each next block after the last mask used.

**First-passage induction with exact coefficient `1`.** It suffices to
prove (b)(i) when $|I| = n = M$. Define the uniform supremum

$$F(M) \;:=\; \max\!\left(1,\; \sup_{\substack{3 \nmid a,\; 1 \le d \le 4 \\ |I| = M}} \sum_{j \in I} \Phi_M\!\left(\frac{8^j a}{3^d}\right)\right), \qquad F_{\le x} := \max_{1 \le m \le x} F(m).$$

Fix $q := 99/100$, $\theta := 199/200$, $v_0 := \lceil M^q \rceil$,
$V := \lceil 19 M / 10 \rceil$, and $K_0 := \lceil C_0 \ln M \rceil$
with $C_0 := 3 / \ln(1/\rho)$. For any fixed $3 \nmid a$, $1 \le d \le 4$,
and interval $I$ of length $M$, run successive blocks from
$z_0 = 8^j a / 3^d$ and stop at the stopping time $\tau$ immediately
before the first block entrance with valuation $s_\tau \ge v_0$, or after
$K_0$ completed blocks (whichever occurs first). Because every completed
block before $\tau$ has entrance valuation $< v_0$, the stopping time
obeys the **deterministic** bound
$\tau \le T := K_0(\lfloor v_0 / 2 \rfloor + O(\ln M)) = O(M^q \ln M) = o(M^\theta)$.

Observe the following arithmetic separation fact: if at some time
$t \le T_0$ along some letter path from $8^j a / 3^d$, the rounded phase
$n_t = \operatorname{round}(z_t)$ is divisible by $3^v$, then
$E_j := 8^{T_0 - t}(8^{j + t} a - 3^{d + S_t} n_t)$ is a nonzero integer
(as $3 \nmid a$) satisfying $|E_j| \le 8^{T_0 - t} \cdot 3^{4 + 4 t} / 2 \le 81^{T_0 + 1}$
and $E_j \equiv 8^{j + T_0} a \pmod{3^v}$. For any two hitting indices
$j < j + h$ (even along different letter paths and times $t, t' \le T_0$),
if $(8^h + 1) 81^{T_0 + 1} < 3^v$, then $3^v \mid (E_{j + h} - 8^h E_j)$
forces $E_{j + h} = 8^h E_j$ as integers, whence
$8^h \le |E_{j + h}| \le 81^{T_0 + 1}$ and $h \le 3(T_0 + 1)$.

Partition each sample path into three disjoint outcomes at $\tau$ (for
all sufficiently large $M \ge M_0$):

1. **Block cap reached ($\tau$ at $K_0$ blocks):** each $j \in I$ pays
   $\le \rho^{K_0} \le M^{-3}$, summing over $M$ indices to $\le M^{-2}$.
2. **Medium hit ($v_0 \le s_\tau < V$):** even in the worst-case all-$2$
   path, the next complete block fits inside horizon $M$ because
   $\tau + \lfloor V/2 \rfloor + O(\ln M) = \frac{19}{20} M + o(M) < M$.
   By the Markov property at $\tau$, conditional on $\mathcal{F}_\tau$
   the next complete block pays $O(s_\tau^{-1/50}) = O(M^{-q/50})$.
   Split possible hit times $\tau = t$ into $t = 0$ and dyads
   $U \le t < 2 U$ ($U = 2^r \le T$). For each dyad, dropping the hit
   indicator and all masks from $U$ to $\tau - 1$ bounds the pre-hit
   product by $\Phi_U(8^j a / 3^d)$. When $2 U \le v_0 / 40$, partition
   $I$ into $\lceil M / \lfloor v_0/4 \rfloor \rceil$ stretches of length
   $\lfloor v_0/4 \rfloor$: inside each stretch,
   $(8^{v_0/4} + 1) 81^{2 U + 1} < 3^{v_0}$, so the arithmetic fact
   confines all hitting $j$ in that stretch to ONE interval of length
   $\le 6 U + 4 \le 7 U + 1$ (split into $\le 8$ intervals of length
   $\le U \le M^\theta$, each summing to $\le F(U) \le F_{\le M^\theta}$).
   When $2 U > v_0 / 40$, direct subdivision into intervals of length $U$
   already gives $O(1 + M / v_0)$ intervals. At $t = 0$, $3^{v_0}$ forces
   at most $O(1 + M / v_0)$ singletons, each paying $O(M^{-q/50})$.
   Summing over $O(\ln M)$ dyads bounds the medium-hit contribution by
   $O\bigl((1 + M / v_0) M^{-q/50} \ln M\bigr) F_{\le M^\theta}$.
3. **Huge hit ($s_\tau \ge V$):** let $J_{\mathrm{huge}} \subset I$ be
   the deterministic set of indices $j \in I$ for which a huge hit at
   some $t \le T$ has positive probability. Since $V = \lceil 19 M / 10 \rceil$,
   $3^{19} > 8^{10}$, and $T = o(M)$, we have
   $(8^M + 1) 81^{T + 1} < 3^V$ for all $M \ge M_0$. By the arithmetic
   fact applied to the entire interval $I$ with $T_0 = T$, every pair
   $j, j' \in J_{\mathrm{huge}}$ obeys $|j' - j| \le 3(T + 1) < \lfloor M^\theta \rfloor$.
   Thus $J_{\mathrm{huge}}$ is contained in a **single** interval
   $I_{\mathrm{huge}} \subset I$ of length $m_* := \lfloor M^\theta \rfloor \le M$.
   Because $0 \le \mathbf{1}_{\text{huge}} \le 1$ and $0 \le g \le 1$,
   dropping the indicator and all masks after index $m_* - 1$ yields
   $$\sum_{j \in J_{\mathrm{huge}}} \mathbb{E}\!\left[\mathbf{1}_{\text{huge}}(j)\prod_{r=0}^{M-1} g(z_r)\right] \;\le\; \sum_{j \in I_{\mathrm{huge}}} \Phi_{m_*}\!\left(\frac{8^j a}{3^d}\right) \;\le\; F(m_*) \;\le\; F_{\le M^\theta},$$
   with exact leading coefficient $1$.

Taking the supremum over $3 \nmid a$, $1 \le d \le 4$, and $|I| = M$,
since $q(1 + 1/50) - 1 = 49/5000 > 0$, we obtain for $\eta := 9/1000 > 0$
and $M \ge M_0$:

$$F(M) \;\le\; \bigl(1 + C_1 M^{-\eta}\bigr) F_{\le M^\theta} + M^{-2} \;\le\; \bigl(1 + C_2 M^{-\eta}\bigr) F_{\le M^\theta}$$

(using $F_{\le M^\theta} \ge 1$). Choosing $m_1 \le M^\theta$ attaining
$F_{\le M^\theta}$ and iterating down to $m_r \le M_0$, the logarithms
$\ln m_i$ grow at least geometrically backwards by factor $\theta^{-1} > 1$,
so $\prod_{i=0}^{r - 1} (1 + C_2 m_i^{-\eta}) \le \prod_{j \ge 0}(1 + C_2 M_0^{-\eta \theta^{-j}}) < \infty$.
Hence $F(M) = O(1)$ uniformly. Subdividing any interval $I$ into blocks
of length $n$ proves $\sum_{j \in I} \Phi_n(8^j a / 3^d) \ll 1 + |I| / n$.
Decomposing the crossing-time distribution into intervals of length
$\lceil \sqrt{1 + s} \rceil$ with Gaussian tail $O(e^{-c h^2} / \sqrt{1 + s})$
and summing yields expected crossing cost $O((1 + s)^{-1/2})$ on the
linear horizon $\lceil \sqrt{1 + s} \rceil$.

### Part (ii): finite-$k$ coupling (`-(1/4) k ln k`)

On an optimal $k$-move path $1 \to M_k$ with free stretch lengths
$\ell_i$, put $a_i := 1 + \ell_i$ and $T_i := \sum_{j \le i} a_j$. On
the reverse path, prescribing the paid letters and requiring each free
word to have total $3\ell_i$ keeps all reference phases integral (since
the entrance integer is divisible by $27^{\ell_i}$) with word
probability $4^{-\ell_i}\binom{2\ell_i}{\ell_i} \ge \frac{1}{2\sqrt{1 + \ell_i}}$
(by induction via $(2 j + 1)^2 \ge 4 j (j + 1)$). Each reverse paid step
injects phase error $\le 44/9$ that contracts geometrically by $\le 8/9$,
contributing $O(k)$ total Lipschitz mask loss and giving
$-\ln\phi(M_k) \le O(k) + \frac{1}{2}\sum_{i=1}^k \ln a_i$. Since every
paid move obeys $x \le (8 y + 44)/9 \le 6 y$ and $M_i \ge 10^i$ (via
$x \mapsto 10 x + \lfloor x/8 \rfloor$), the forward state after stretch
$i$ is $\ge 6^{-i}(27/8)^{T_i - i}$, yielding $T_i \le C \ln M_i$.
Integrating $dt / t$ gives $\sum_{i=1}^k a_i / T_i \le 1 + \ln T_k$, so
AM–GM gives $\sum_{i=1}^k \ln a_i \le \sum_{i=1}^k \ln T_i + k\ln((1 + \ln T_k)/k)$.
Since $\ln\ln M_k = O(\sqrt{k})$ by Clause (a),
$\ln(1 + \ln T_k) \le \frac{1}{2}\ln k + O(1)$, proving
$-\ln\phi(M_k) \le \frac{1}{2}\sum_{i=1}^k \ln\ln M_i - \frac{1}{4} k \ln k + O(k)$
and recovering $A^2 B \le (\ln 2)^3 / 3$.

### Part (iii): pinned central bridges `B_pin` and sharp gap-log infimum

Set $H_1 := \lceil 1 + \ln|\xi|/\ln(9/8) \rceil$ and $L := \log_2 H_1$.
At each block entrance write $n = \operatorname{round}(z) = 3^s u$
($3 \nmid u$), stop the block at $J = \min\{j : S_j > s\}$ with completed
free length $\ell := J - 1$, and stop the sequence of blocks at the first
crossing endpoint with $|z| < 16$ (using $|\xi|$ for negative frequencies).
Let $\mathcal{P}$ be the event that $|S_\ell - 3\ell| \le L^3$ on every
completed free run (interior fluctuations unrestricted), and put
$\phi_{\mathrm{pin}}(\xi) := \mathbb{E}[\mathbf{1}_{\mathcal{P}} \prod_{i \ge 0} g(z_i)]$
and $B_{\mathrm{pin}} := \liminf_{|\xi| \to \infty} (-\ln\phi_{\mathrm{pin}}(\xi))/L^3$.

- **Lower bound ($B_{\mathrm{pin}} \ge c \ln 2 / 6 > 0.005573162931$):**
  Since $s - 3 \le S_\ell \le s$ and $|S_\ell - 3\ell| \le L^3$, there
  are at most $L^3 + 2 \le 3(1 + L^3)$ allowed values of $\ell$, and for
  each such $\ell$ we have $4\ell \ge S_\ell \ge s - 3 \implies 1 + \ell \ge (1 + s)/4$.
  For fixed $\ell$, $S_\ell = 2\ell + \operatorname{Bin}(2\ell, 1/2)$ has
  largest atom $4^{-\ell}\binom{2\ell}{\ell} \le (1 + \ell)^{-1/2}$
  and at most $4$ values in $[s - 3, s]$, so the conditional pin
  probability is at most
  $\min\bigl(1,\; 3(1 + L^3) \cdot 4 \cdot 2 / \sqrt{1 + s}\bigr) = \min\bigl(1,\; 24(1 + L^3)/\sqrt{1 + s}\bigr)$.
  Paths with $> K L^3$ crossings pay fixed contraction $\rho$ per
  crossing; taking $K$ large beats the target. On $\le K L^3$ crossings,
  rearrange each free word to use letters $3$ plus $|S_\ell - 3\ell|$
  copies of $2$ or $4$, preserving the endpoint and divisibilities while
  capping cumulative centered drift $D_i = S_i - 3 i$ uniformly by
  $W := O_K((1 + L)^6)$. Lifting to $y_i := 3^{W + D_i} n_i$ obeys
  $27 y_{i + 1} = 8 y_i - e_i 3^{W + D_i}$ ($|e_i| \le 44$, $e_i = 0$
  outside crossings), placing all deterministic signed-digit defects of
  $y_0$ ($\log_{3/2} y_0 \asymp H_1$) within $O(W + 1)$ steps of
  crossings. Grouping crossing positions with successive gaps $\le u$
  fits each cluster in diameter $O_K(L^3 u + W + 1)$. Applying Clause (a)'s
  covering constant $c > 0.04824224714425$ at $u = H_1^\gamma$ and
  integrating $\int_0^1 (1 - \gamma)^2 d\gamma = 1/3$ yields
  $\sum_{\mathrm{blocks}} \ln_+((1 + s)/s_*) \ge (c/3 - o(1)) L^2 \ln H_1$
  (as $s \asymp \ell$). Multiplying the conditional pin bounds via the
  stopped supermartingale inequality yields
  $B_{\mathrm{pin}} \ge c \ln 2 / 6 > 0.005573162931$.
- **Reverse coupling ($A^2 B_{\mathrm{pin}} \le (\ln 2)^3 / 3$):**
  Along any `L13506` record subsequence with $A > 0$, $k = O(L^2)$, and
  every prescribed central free word has zero net drift. Phase error
  against the integer reference is $\le 44$, and $44(8/9)^{40} < 1/2$,
  so actual rounded defects stay within $O(1)$ steps of paid edges with
  cumulative drift $O(k + 1) \ll L^3$. Hence every free run satisfies
  $\mathcal{P}$, preserving the reverse upper cost
  $O(k + 1) + \frac{1}{2}\sum_{i \le k} \ln(1 + \ln M_i / \ln 8)$ and
  yielding $A^2 B_{\mathrm{pin}} \le (\ln 2)^3 / 3$.
- **Sharp gap-log infimum:** For any set $\mathcal{A} \subset [0, H]$
  satisfying $C_\Delta(\mathcal{A}) \ge (c - o(1))(\log_2(H / (1 + \Delta)))^2$
  ($0 < c < (\ln 2)^2 / 2$), one may assume $m = O((\log H)^3)$ points
  (each gap costs $\ge \ln 2$); chaining gaps $\le u$ gives
  $C_{m u}(\mathcal{A}) \le 1 + \#\{g_i > u\}$, and integrating $du / u$
  gives $\sum \ln(1 + g_i) \ge \frac{c\ln 2}{3}(\log_2 H)^3 - o((\log_2 H)^3)$
  (and when the covering lower bound holds with exact constant $c$ without
  $-o(1)$, i.e. $C_\Delta(\mathcal{A}) \ge c(\log_2(H / (1 + \Delta)))^2$,
  the same integration tightens the remainder to
  $-O_c((\log H)^2\log\log H)$). Matching gaps
  $g_i := \lceil H 2^{-\sqrt{i/c}} \rceil$
  ($1 \le i \le \lfloor c(\log_2 H)^2 \rfloor$) satisfy the exact $c$
  covering bound, have sum $\le 2 c H / (\ln 2)^2 + O((\log H)^2) < H$, and
  attain the same leading term $\frac{c\ln 2}{3}(\log_2 H)^3 + O_c((\log H)^2)$.

---

## Proof of (c): exceptional-moment bracket `(281723/62212, 225/49]`

### Lower floor `281723/62212` (wholly zero-import)

Let $\mu$ be the random translation law whose Fourier transform is $\phi$
(independent digits $-1, 0, 1$ of weights $(1, 6, 1)/8$ before each
letter $b \in \{2, 3, 4\}$). Track $4$ independent copies of $\mu$ by
sorted relative ternary exponents $s = (0, s_2, s_3, s_4)$ of span
$\le 34$ together with a folded nonnegative integer carry $c$ in the
support of the digit histogram
$H_s(z) := \sum_{\sum d_i 3^{s_4 - s_i} = z} 6^{\#\{i : d_i = 0\}}$
($\sum_z H_s(z) = 4096$). Retain transitions with $8 \mid (c + z)$ and
next carry $c' = 3^{\max(s + b) - \max s} |c + z| / 8$ inside the support,
tilted by $(\prod \lambda_{b_i})^{-h}$ at $h := 500/2263$. Live
zero-float integer certification in
[evidence/util/perron_carry_cert.c](evidence/util/perron_carry_cert.c)
(with exact 2263rd-root tilts verified in [evidence/main.py](evidence/main.py);
`284,842` states, `10,584` auxiliary rows, `731` sweeps) constructs a
strictly positive vector $v$ expanding every coordinate with minimum
floored ratio `1000000318 / 10^9 > 1`. Strict expansion persists at some
$h' < h$; reweighting by $v_j / v_i$ and stopping when geometric mean
contraction first falls below $r$ (overshoot $\ge 8/81$, carry and tails
$O(3^{34} r)$) gives four-copy diagonal mass $\gg r^{4 h'}$, so Fejér
summation yields $S_4(X) := \sum_{|m| \le X} \phi(m)^4 \gg X^{1 - 4 h'}$.

For the first-moment upper bound, fold centers by symmetry on
$C = 10{,}240$ cells of width $1/512$ over $[0, 20]$ and apply the
inverse self-similarity operator taking the maximum over child cells
covering $|x - d| 3^b / 8$ with upward-rounded weight
$p_b q_d \lambda_b^{-\beta}$ at $\beta := 28/125$. Live exact-integer
iteration in [evidence/main.py](evidence/main.py) (`11` sweeps, minimum
margin `5139249574 > 0`) produces a strictly contracting positive vector.
Induction until expanded radius reaches $1$ (terminal radius $\le 81/8$
with $\operatorname{supp}\mu \subset [-9, 9]$, dropping centers beyond
$20$) proves $\mu(B(x, r)) \ll r^\beta$, whence Fejér integration gives
$S_1(X) \ll X^{1 - \beta}$. For any admissible $\sigma \ge 4$
(smaller $\sigma$ are already excluded by $S_4$), Hölder interpolation
between $S_1$ and $S_\sigma$ gives

$$\sigma \;\ge\; 4 + \frac{3(1 - 4 h')}{4 h' - \beta} \;>\; 4 + \frac{3(1 - 4 \cdot 500/2263)}{4 \cdot 500/2263 - 28/125} \;=\; \frac{281723}{62212} \;=\; 4.528435028611... .$$

### Upper bound `225/49` (published Shmerkin 2019, Proposition 6.8)

Place the independent digits after each letter; the resulting transform
$\psi$ satisfies $\phi = g\psi \le \psi$. For $n$ letters, let $\pi_s$
be the probability of letter sum $s$, and let $A_{s, d}$ be the unscaled
maximum conditional residue probability modulo $3^s$ of $d$ independent
translations conditioned on all $d$ tracks having letter sum $s$. Reading $d \in \{4, 5\}$ tracks backwards, after $k$
emissions a track's unit is $8^{-k} \bmod 81$; since
$8^9 \equiv -1 \pmod{81}$ and the digit law is symmetric, keeping
$k \bmod 9$, delay $\in \{0, 1, 2, 3\}$, zero-sum phase-orbit
representatives ($d = 4, 5$ are invertible mod $9$), and folded target
modulo $27$ (choosing each lift mod $81$ before averaging emitted digits)
defines a finite upward-rounded 4-place ternary Bellman operator (with
factor $3$ per decoded place and factor $u_d$ per emission).

Live zero-float C certification in
[evidence/util/ternary_decoder_cert.c](evidence/util/ternary_decoder_cert.c)
proves strict contraction on every coordinate:

- $d = 4$, $u_4 = 57040 / 10^5$ (`768` sweeps, `9,139` states, `43,890`
  edges): $\max T v / v < r_4 := 999664 / 10^6$ (exact floor
  `999663128907 / 10^12`);
- $d = 5$, $u_5 = 67465 / 10^5$ (`650` sweeps, `73,112` states, `509,124`
  edges): $\max T v / v < r_5 := 998693 / 10^6$ (exact floor
  `998692279404 / 10^12`).

Iterating over $s$ ternary places bounds the $u_d$-weighted probability
of any residue target modulo $3^s$ by $O(3^{-s} r_d^s)$ (since each
decoded place contributes a factor $3$ inside the Bellman operator).
Restricting to all $d$ tracks finishing their $n$-th gap at depth $s$ has
emission factor $u_d^{d n}$ and probability $\pi_s^d$, giving
$u_d^{d n} \pi_s^d A_{s, d} \ll 3^{-s} r_d^s$. Because every letter is
$\ge 2$, we have $s \ge 2 n$, so $r_d^s \le r_d^{2 n}$ and

$$\sum_s \pi_s^d A_{s, d} \frac{3^s}{8^n} \;\ll\; (2 n + 1)\left(\frac{r_d^2}{8 u_d^d}\right)^n.$$

Putting effective numerators $a_4 := 57049$ and $a_5 := 67500$, exact
integer arithmetic confirms
$57049^4 \cdot 999664^2 \le 57040^4 \cdot 10^{12}$ and
$67500^5 \cdot 998693^2 \le 67465^5 \cdot 10^{12}$, i.e.
$r_d^2 / u_d^d \le (10^5 / a_d)^d$, together with the period-49 mixing
gate ($20$ copies of $d = 4$ and $29$ copies of $d = 5$, mean $225/49$):

$$8^{49} \cdot 57049^{80} \cdot 67500^{145} \;>\; 100000^{225}.$$

Now group a period of twenty $4$-copy and twenty-nine $5$-copy blocks,
choosing each block's depth $s$ with probability $\pi_s^d / Z_d$
($Z_d := \sum_s \pi_s^d \ge (2 n + 1)^{1 - d}$) and its $d$ independent
conditional translations with contraction $\lambda_s = 8^n / 3^s$. This
defines a finite self-similar measure $\nu^{(j)}$ for each of the $49$
cyclic shifts $j \in \{0, \dots, 48\}$. By the period-49 gate, the
expected product of $A_{s, d} / \lambda_s$ across a period is $< 1$ for
large $n$. Stop at the first period boundary with total contraction
$\le 2^{-m}$. Given the sequence of depths, clearing denominators modulo
the final block's $3^s$ annihilates earlier blocks and multiplies the
final translation by a unit; inducting over blocks bounds each prefix
atom mass by $\prod A_{s, d}$. Stopping the product supermartingale
therefore bounds every unconditional stopped atom mass by $2^{-m}$,
while all stopped atoms lie on a common $3^{-O_n(m)}$ mesh (as the
stopped letter count is $O_n(m)$).

At a sufficiently fine fixed resolution $R m$, the stopped $q$-moment is
$O(2^{-m(q - 1)})$. At any differentiability point $q > 1$ of the $L^q$
spectrum $\tau_{\nu^{(j)}}(q)$ where $\tau(q) < q - 1$, published
**Shmerkin (2019, *Ann. of Math.* 189, Proposition 6.8, pp. 372–374)**
(journal-only; Section 6 is unextracted in the local library card)
identifies the discretized stopped $q$-moment exponent as $\tau(q)$, a
contradiction. Concavity and continuity force $\tau_{\nu^{(j)}}(q) = q - 1$
for all $q > 1$; taking $q$ large yields the Frostman bound
$\nu^{(j)}(B(x, r)) \ll_\varepsilon r^{1 - \varepsilon}$ for every
cyclic shift $j$.

Finally, truncate $\psi$ at $N$ blocks, rounding
$\ln X / (n \ln(9/8))$ up to a period boundary (physical tail $O(1/X)$).
Since all Fourier masks are nonnegative, expanding over depth words and
applying the power-mean inequality costs at most $(2 n + 1)^{N(\sigma - 1)}$
($\sigma = 225/49$). For each depth word, the $\sigma$-th power equals
the geometric mean of the $49$ cyclically shifted integer-exponent
products; Hölder over words and then frequencies bounds the Fejér sum by
the $49$ cyclic prefix sums (with $Z_d \le 1$). Coupling each prefix law
to $\nu^{(j)}$ gives the same interval bound at scale $r \ge 1/X$;
integrating the Fejér bound $\min(O(X), O(1/(X \|t\|^2)))$ on dyadic
annuli about the integers (modulation by $b$ has modulus $1$) gives
$O_\varepsilon(X^\varepsilon)$ before the power-mean cost
$X^{O(\ln n / n)}$, which is absorbed by choosing $n$ after $\varepsilon$.
Thus $\sup_{b \in \mathbb{Z}} \sum_{|m - b| \le X} \phi(m)^{225/49} \ll_\varepsilon X^\varepsilon$,
with bracket width
$225/49 - 281723/62212 = 193273/3048388 = 0.063401706082... < 0.064$.

---

## Proof of (d): exact 22-digit `M_11`

Direct integer arithmetic verifies that starting from $1$ with multiplier
$81$ ($b = 4$) and applying the 11 pairs $(d_i, f_i)$ given by
$(-25, 0)$, $(41, 0)$, $(-12, 2)$, $(20, 3)$, $(41, 1)$, $(3, 3)$,
$(30, 1)$, $(-13, 4)$, $(15, 1)$, $(-23, 1)$, $(-24, 4)$ reaches
$V := 3{,}118{,}956{,}667{,}413{,}107{,}126{,}283$ exactly.

To certify the exact two-move backward cutoff, fix two free depths
$f, g \ge 0$, final paid multiplier $c \in \{9, 27, 81\}$, and final
defect $|d| \le 44$. Writing the first paid output as $8^f t$
($D := 8^{g + 1}$, $K := c \cdot 27^f$), reaching $\ge V + 1$ on the
second move requires

$$t \;\ge\; \max\!\left(1,\; \left\lceil \frac{D \lceil (V + 1) / 27^g \rceil - d}{K} \right\rceil\right), \qquad t \;\equiv\; -d K^{-1} \pmod{D},$$

forcing the initial state to be at least $\lceil (8^{f + 1} t - 44)/81 \rceil$.
Since the explicit two-move witness `326,629,611,646` via
`(81, 34, 10) -> (27, -24, 6) -> 3,163,040,831,695,898,967,237 > V`
already lies below $2^{39}$, any strictly smaller state $< 2^{39}$ has
first paid output $< (81 \cdot 2^{39} + 44)/8 < 2^{43}$ (forcing
$f \le 14$) and second pre-paid state $< 2^{43} (27/8)^{14} < 2^{68}$
(forcing $g \le 23$). Exhaustive finite minimization over
$0 \le f \le 14$, $0 \le g \le 23$, $c \in \{9, 27, 81\}$, $|d| \le 44$
proves that `326,629,611,646` is the least state from which two paid
moves can exceed $V$.

For the remaining exhaustive proof, one paid multiplier $c \in \{9, 27, 81\}$
sends any integer interval $[l, h]$ to the full interval
$[\max(1, \lceil (c l - 44)/8 \rceil), \lfloor (c h + 44)/8 \rfloor]$
(consecutive numerator windows overlap since $c \le 81$). On any
interval $[a, b]$, the deepest available free depth $f$ is
$\lfloor \operatorname{msb}(b \oplus (a - 1)) / 3 \rfloor$, which
attains the maximum free descendant since $27\lfloor t / 8 \rfloor \ge t$
for all $t \ge 8$ (and $8^{24} > V + 1$ caps $f \le 23$). A paid self-loop
at $1$ covers paths using fewer than $11$ paid moves. Live zero-float
128-bit C execution of [evidence/util/m11_exact_cert.c](evidence/util/m11_exact_cert.c)
rebuilds $R_1, \dots, R_7$ from $1$ and exhaustively checks all
`438,710,165` surviving branch-and-bound nodes through move 11 with zero
exceedances, proving
$M_{11} = 3{,}118{,}956{,}667{,}413{,}107{,}126{,}283$. $\blacksquare$
