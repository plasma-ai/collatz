---
name: theory/models_computation/tao_power_rate/L14092_integer_endpoints_at_hidden_return_counts/_proof
desc: |
  Separate short words by support. Compare the long words by
  two filtrations of the ternary digits and invert the real
  averaging kernel on Lipschitz tests.
tags: []
sources: []
created: 2026-12-18T00:56:38Z
updated: 2026-12-18T00:56:38Z
---

# theory/models_computation/tao_power_rate/L14092_integer_endpoints_at_hidden_return_counts/_proof

[[theory/models_computation/tao_power_rate/L14092_integer_endpoints_at_hidden_return_counts/_index|..]]

***

Use the experiment and notation of the statement. All ternary
averages below are against uniform digits. Write $P_i$ for
conditional expectation given the first $i$ low trits.
Finite residues are lifted by adjoining uniform high digits.

## 1. Keeping the actual integer

Put $Q_n=3^{n+e}$ and $Q_*=\max_{\pi_n>0}Q_n$. Let $f_{nh}$
be the density of the $h$ slice of $\mu_n$ against uniform
residues, of integral $p_{nh}=\Pr(H_n=h)$. Then
$G_{nh}=P_n f_{nh}$ is the slice density for $\nu_n$. Write
$$
 a_{nh}=c(n+e)-h,\qquad \gamma_{nh}=3^n2^{-h}.
$$
Use $v$ uniform modulo $Q_*$, real $z$ with Lebesgue measure
and label $a$ with counting measure. Up to first norm error
$O(t/L^2+2^{-L/3})$ per law, uniformly in the row, the two
experiments have densities
$$
 \sum_{n,h}\pi_n K(a\mid n,h) k(z-a_{nh})
 \begin{cases}
 f_{nh}(v-\gamma_{nh}r)&\text{in row }r,\\
 G_{nh}(v)&\text{without restriction}.
 \end{cases}                                               \tag{7}
$$
The fractions in a trit argument use modular inverses of two.

Indeed a word of gaps of sum $h$ prescribes one odd input
class modulo $2^{h+1}$. The first gap $j$ prescribes the
unique lift for which $3x+1$ is $2^j$ modulo $2^{j+1}$.
Varying the input by $2^{j+1}$ varies the next odd integer by
six, which permits induction on the remaining binary digits.
The output equals $\gamma_{nh}x+Z_n$ with the gaps read
backwards in $Z_n$. In row $r$ its progression has spacing
$2Q_n$ and residue $Z_n+\gamma_{nh}r$. Its interval is
$[\ell,2\ell)+Z_n$, where $\ell=3^n2^{M-h}$. Without the
row restriction the spacing is $2\cdot3^n$ and all the high
$e$ trits occur equally in complete periods.

Partition the positive line into cells of length $2Q_*$
starting at zero. Retain the residue of the output and replace
its real coordinate by a uniform point $y$ in its cell. This
common randomization preserves both distances exactly. The cell
and the residue recover its unique odd integer. For
$|h-2n|\le L/2$ we have $\ell/Q_*\ge2^{L/3}$ eventually,
and the real shift satisfies $0<Z_n\le\sum_{i=1}^n3^{i-1}2^{-i}
< Q_*$. In complete cells the relative normalization error
against mass $2^{-h}$ uniform on $[\ell,2\ell)$ with the
indicated residues is $O(3^e2^{-M})$ by counting the inputs.
The shift and boundary cells cost $O(Q_*/\ell)$ relatively,
by the progression spacing. Sum by word mass. The remaining
mass in the gap law is $O(t/L^2)$ by variance, hence the same
bound plus the central error works in the integer law by
subtraction. Finally $z=\log_2 y-M+ce$ has kernel
$k(z-a_{nh})$ on the replacement interval. This gives (7).
For squared Hellinger distance the replacement costs $o(1)$
by $(\sqrt u-\sqrt v)^2\le |u-v|$ and the triangle inequality.

## 2. The short part and the common low digits

At each $z$ and date $n$ only
$h=h_n(z)=\lceil c(n+e)-z\rceil$ can contribute. The mass
on $z\ge0$ in (7) is $p+O(t^{-1/2})$ on both sides, since
$p_{nh}=\binom{h-1}{n-1}2^{-h}$ for $h\ge n$ has peak
$O(t^{-1/2})$ by Stirling's formula. Take
$m=\lfloor t^{1/4}/4\rfloor$. By
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof|L13756, Step 1 of (a), (E2)]],
for every fixed $A>0$,
$$
 \sum_h\|G_{nh}-P_m f_{nh}\|_1\ll_A t^{-A}.                 \tag{8}
$$
For $z\ge t^{1/4}+1$, each date uses at most $2^h$ residues
modulo $Q_n$ in the row density. Their combined support has
uniform measure $O_C(\sqrt t\,2^{-t^{1/4}})$, ignoring labels.
The projected reference uses slice densities at most
$3^m p_{nh}$. Its mass there on that support is negligible
by integration and (8). The omitted strip at $z\ge0$ has
mass $O(t^{-1/4})$. Thus the contribution on $z\ge0$ to
half the first norm is $p+O(t^{-1/4})$, uniformly in $r$.
The affinity there is $o(1)$ by Cauchy on and off the support,
so the squared Hellinger contribution is $p+o(1)$.

Write $W$ for the density of $Z_m$ modulo $3^m$. We also have
$$
 \sum_h\|G_{nh}-p_{nh}W\|_1=o(1).                           \tag{9}
$$
Indeed the low digits use only the first $m$ gaps. In the total,
replace their sum by an independent copy. A shift of one in
the remaining unimodal clock costs twice its peak in first
norm. The mean absolute shift is $O(\sqrt m)$ and the peak
is $O(t^{-1/2})$. Apply (8). We can make the same replacement
of $G_{nh}$ in
$$
 f_{nh}(v-\gamma_{nh}r)=G_{nh}(v)R_n(h,v-\gamma_{nh}r)
$$
at the same cost. The ratio has mean one on every $n$-trit
fiber even after translation. These errors sum independently
of the label alphabet.

## 3. A finite comparison for shifted densities

Let $v,r$ have independent uniform trits, optionally fixing the
low $m$ trits of $v$. For distinct indices $i\ge m$ let
$u_i=v-\gamma_i r$, with $v_3(\gamma_i)=i$. Use a common
finite precision above all indices and sufficiently many digits
of $r$ to realize all shifts. Let $P_i R_i=1$, $R_i\ge0$.
For weights $b_i\ge0$ summing to one, put
$Y_i=b_i R_i(u_i)$ and $Y=\sum_i Y_i$. We claim
$$
 H=\mathbb E(\sqrt Y-1)^2\asymp
 J_0=\sum_i\mathbb E g(Y_i-b_i),                            \tag{10}
$$
where $g$ is as in (4). The constants do not depend on the
number of indices or on the precision.

Cap $Y_i$ at four and subtract the conditional mean of the cap
given the first $i$ digits of $u_i$. Denote this centered
variable by $f_i$, and put
$$
 F=\sum f_i,\quad V=\sum\mathbb E f_i^2,\quad
 a_0=\sum\mathbb E(Y_i-4)_+ .
$$
Then $1+F\ge0$, $\mathbb E|Y-1-F|\le2a_0$, and
$a_0\le4H$ since any discard requires $Y>4$.
Also $a_0\le J_0$ by $g(x)\ge |x|-1$. We have $V\le5J_0$
by comparing the capped variable with $b_i$ before centering.
Conversely $J_0\le V+2a_0$ by the unit Lipschitz bound for
$g$ and $g(x)\le x^2$.

The difference at digit $j$ in the filtration of $v$ vanishes
on $f_i$ for $j\le i$. For $j>i$ that difference lies entirely
in the difference at digit $j-i$ of $r$. Indeed the last digit
of $r$ permutes the three children of the parent in $u_i$.
Hence the two digit indices separate all summands, yielding
$\mathbb E F^2=V$ and
$$
 \|F\|_4\le27\left\|\Big(\sum_i f_i^2\Big)^{1/2}\right\|_4 .
$$
For detail, compare the terminal value with the square function
in $v$, then use the same comparison in $r$ for the vector of
$v$ differences. The sum of squares of double differences is
exactly the sum over $i,j$ of the squares of the $v$ differences
of $f_i$. Compare back in $v$ for the vector $(f_i)_i$.
Each comparison costs at most three. For a finite Hilbert
space martingale starting at zero with terminal and square
function fourth norms $A,B$, telescope the squared norms.
The cross term $2\sum_j\langle M_{j-1},M_j-M_{j-1}\rangle$
has second norm at most $2\|\max_j\|M_j\|\|_4 B$ by
orthogonality and Cauchy. Doob's inequality gives
$|A^2-B^2|\le8AB/3$, as required.

Conditional on $u_i$, each $u_j$ for $j\ne i$ is uniform
above the first $\min(i,j)$ digits since the valuation of
$\gamma_i-\gamma_j$ is exactly that minimum. Thus
$\mathbb E(f_j^2\mid u_i)\le4b_j$ by the cap and the fiber
mean. With $|f_i|\le4$ this gives
$\mathbb E F^4\le K_0 V$ for $K_0=20\cdot27^4$.
Writing $H'=\mathbb E(\sqrt{1+F}-1)^2$ we obtain
$$
 V^2\le H'\mathbb E[F^2(\sqrt{1+F}+1)^2]
       \le (4+2\sqrt{K_0})H'V .
$$
Here the second bound uses $\mathbb E|F|^3\le\sqrt{K_0}V$.
Now $H'\le V$ and $|\sqrt H-\sqrt{H'}|\le\sqrt{2a_0}$.
Together the bounds give (10), also for $V=0$.

## 4. Averaging over rows

In (7) on $z<0$ use (9). The common reference is the auxiliary
law of $z,a$ times $W$. Given $z,a$ the ratio becomes
$$
 \sum_n q_n R_n(h_n(z),v-\gamma_{n,h_n(z)}r).
$$
Apply (10) at each fixed low residue. The shift for date $n$
uses only $e$ digits of $r$ at precision $n+e$, so adjoining
extra independent digits to apply the lemma has no effect.
On averaging, replace $p_{nh}W$ back by $G_{nh}$ in the cost
using (9). This costs $o(1)$ since
$g(q_n(R_n-1))\le q_n|R_n-1|$ and the latter has fiber mean
at most $2q_n$. In fact with $x=R_n-1$ the identity
$$
 g(q_nx)=q_n\frac{q_n x^2}{1+q_n|x|}
$$
gives precisely (1) on integrating against the auxiliary law.
This proves the squared Hellinger bounds in (2) after adding
the short contribution. On the long part alone half the
first norm lies between the squared Hellinger contribution
and the square root of twice that contribution, by Cauchy.
Average and add back the short part to prove (2).

## 5. A rate for a finite set of labels

Work directly with (7). It suffices to bound the first norm
of the difference for $d=h-c(n+e)\ge1$. The other terms have
mass at most $p+O(t^{-1/2})$ per side, and Section 2 gives
the lower bound uniformly. Thin $f_{nh}$ to
$$
 F_{nh}=f_{nh}\min(1,P_m f_{nh}/G_{nh})
$$
with zero on null fibers. The discarded mass summed over $h$
is negligible by (8). Use $P_n F_{nh}$ in the reference,
at the same cost. Write $\widetilde D_{nh}=F_{nh}-P_n F_{nh}$.

For a dyadic block $R\le d<2R$, let $A_R$ denote the length
of the $2^{-R}$ neighborhood of the closed set of all admitted
finite real offsets at a given infinite ternary address. The
average over uniform addresses satisfies
$\mathbb E A_R\ll R^{-1/2}$ by
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, Section 2]].
All words of fixed $n,h$ at one residue modulo $Q_n$ have
distinct real offsets spaced by at least $Q_n 2^{-h}=2^{-d}$.
Indeed the integer $2^h Z_n$ has terms at distinct binary
positions with odd coefficients. Its lowest valuation gives
the last position. Subtract that term and repeat to recover
the word. Every offset at this residue is admitted for each
address agreeing through $n$ trits. Put a right interval of
length $2^{-d}$ at each. The intervals are disjoint up to
endpoints and lie in the indicated neighborhood. Their total
length equals $f_{nh}$ at the residue. Hence
$f_{nh}\le P_n A_R$ and, averaging first on the $n$-trit
fibers,
$$
 P_m \widetilde D_{nh}^2\le P_m F_{nh}^2
 \le P_m((P_n A_R)P_n F_{nh})
 \le (P_m A_R)(P_m f_{nh}).                               \tag{11}
$$

At fixed $z,a$ write $Z$ for the sum in (7) in this block
with summands $\widetilde D_{nh}(v-\gamma_{nh}r)$ and the same weights.
At fixed low $m$ digits of $v$ the summands at distinct dates
are orthogonal over $v,r$ by Section 3. There is at most one
total per date. The range of $z$ has length $O(R)$. Cauchy
over the labels, $z$ and remaining digits, followed by (11),
gives
$$
 \mathbb E_r\left(\sum_a\int P_m |Z|\,dz\right)^2
 \ll BR(P_m A_R)\sum_n\pi_n^2\sum_{h\ {\rm in\ block}}P_m f_{nh}.
$$
Indeed $\int k^2\ll1$ and $\sum_a K(a\mid n,h)^2\le1$.
Take square roots and use Minkowski over low digits, then
Cauchy on their two factors. The block first norm in root
mean square over rows is at most
$$
 \ll \sqrt B\, R^{1/4}
 \left(\sum_n\pi_n^2\Pr(R\le H_n-c(n+e)<2R)\right)^{1/2}.
$$
The probability is $O_{s,C}(\min(1,t/R^2))$ by variance and
$|2n-c(n+e)|=O_{s,C}(\sqrt t)$. Summing the geometric bounds
on either side of $\sqrt t$ and restoring the transfer and
short errors proves (3).

## 6. Removing the posterior in a narrow window

Now take the narrower date range and no report as in (4).
The central limit theorem gives $p\to\Phi(s)$. Write $P$
for the Gaussian density of mean $c(t+e)-2t$ and variance
$2t$. Uniformly in the window,
$$
 \sum_h|p_{nh}-P(a_{nh})|=o(1).
$$
Here and below one can sum over all integers $h$ using zero
gap mass for impossible totals. Indeed on any fixed number of
standard deviations Stirling's formula in the binomial mass
gives $(4\pi n)^{-1/2}\exp(-(h-2n)^2/(4n))(1+o(1))$
uniformly. The means differ on the $a$ scale by $o(\sqrt t)$.
Outside, use variance and Gaussian tails and increase the fixed
cutoff. Similarly the integral cost of using $P(z)$ instead
of $P(a_{nh})$ on the unit cells is $O(\int |P'|)=o(1)$.

Thus after (9) we can replace $p_{nh}$ in (7) at $z$ by
$P(z)$ at integrated first norm cost $o(1)$, also for the row
because of the fiber means. Put the ratio equal to one on
impossible totals. The weights in (10) are now proportional
to $\pi_n k(z-a_{nh})$, hence between $\pi_n/2$ and
$2\pi_n$. Their normalizing sum lies between $\ln2$ and
$2\ln2$. Changing the argument of $g$ by a factor between
one half and two changes its value by at most a factor four
in either direction. Integrate on $z<0$ and undo the reference
replacement in this cost. The cells cut by zero cost
$O(t^{-1/2})$ in total by the peak bound and fiber means.
This proves (2) with (4).

When $\max\pi_n\to0$, on $\pi_n R_n>\eta$ we eventually have
$R_n>2$ and $g(\pi_n(R_n-1))\gg_\eta\pi_n R_n$. There the
reverse upper bound holds with constant one. On the complement
use $g(y)\le(\eta+\max\pi_n)|y|$ for $y=\pi_n(R_n-1)$
and sum the absolute masses, at most two. Let $\eta$ decrease
to zero. This proves the equivalence with (5).

## 7. Testing a single row

Fix any $r$. Index the long atoms by $i=(n,h)$ with
$a_i=a_{nh}<0$. Set $P_i^*=P(a_i)$ and
$$
 t_i=\pi_n(R_n(h,v-\gamma_{nh}r)-1),\qquad
 \sigma_v=\sum_i P_i^*t_i\,\delta_{a_i},
$$
where $\delta_{a_i}$ is a point mass. Use expectation
$\mathbb E_W$ against the density $W(v)$. By Sections 1, 2
and 6, with the Gaussian sampled at the left edge,
$$
 2(\delta_r-\Phi(s))=\mathbb E_W\|k*\sigma_v\|_1+o(1),
 \qquad J=\mathbb E_W\sum_i P_i^*g(t_i)+o(1).                \tag{12}
$$
The translation preserves the integral in the second equality.
Extending the convolution across $z=0$ costs only one clock
cell per date. Restrict both sums to indices within $t^{3/4}$
of the Gaussian mean at cost $o(1)$ by the fiber means.
Then $P_j^*\le2P_i^*$ at distance at most one.

For any test $\phi$ of supremum norm and Lipschitz constant
at most one, put $b(x)=\sum_{j\ge1}2^{-j}\phi(x-j)$.
It has the same bounds. With $\lambda=\ln 2$, integration
of the derivative of $2^u b(a+u)$ gives for every $a$
$$
 \int_0^1 k(u)(b+b'/\lambda)(a+u)\,du=2b(a+1)-b(a)=\phi(a).
$$
Thus $(1+1/\lambda)\|k*\sigma_v\|_1\ge\int\phi\,d\sigma_v$.

Let $\rho=o(1)$ be the uniform additive arc error. Use
$$
 l_i=\min((t_i)_+,1)/(8D),\qquad
 \phi(x)=\max_i(l_i-|x-a_i|)_+,
$$
taking zero for an empty list. Each positive atom contributes
at least $P_i^*t_i l_i$. For the negative contribution bound
the maximum by the sum. Since $(-t_j)_+\le\pi_{n_j}$, the
loss from tent $i$ is at most
$$
 l_i\sum_{|a_j-a_i|\le l_i} P_j^*\pi_{n_j}
 \le 2P_i^*l_i(2D l_i+\rho).
$$
The interval contains at most one total per date, and the
phases lie in a translated arc of length $2l_i$. Now
$4D l_i\le(t_i)_+/2$ and
$\sum_i P_i^*\mathbb E_W l_i=O(1)$. Also
$(t_i)_+l_i\ge g((t_i)_+)/(8D)$. Negative atoms contribute
$o(1)$ to the cost since there $g(t_i)\le\pi_{n_i}^2$ and
the arc bound forces $\max\pi_n\to0$. This gives
$\mathbb E_W\int\phi\,d\sigma_v\ge J/(16D)-o(1)$.
Apply (12) to obtain (6).
