---
name: theory/models_computation/tao_power_rate/L14312_early_meetings_near_a_translation/_proof
desc: |
  Match two fair walks at a common height. Cancellation between
  the ends of the intervals leaves a first difference of binomial
  masses. Compare integer endpoints after a delay, keeping the
  input bins and all required residues.
tags: []
sources: []
created: 2026-12-23T00:48:14Z
updated: 2026-12-23T00:51:34Z
---

# theory/models_computation/tao_power_rate/L14312_early_meetings_near_a_translation/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14312_early_meetings_near_a_translation/_index|L14312]].
We use [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
only to pass to integer orbits in Section 5. Logs are binary
unless written $\ln$. Put
$$
 \gamma=1-\theta/2,\quad \lambda=1/32,\quad
 B=3^{\lfloor\eta m\rfloor},\quad
 L=\lfloor 5m/16\rfloor,\quad P=\lfloor5m/8\rfloor.
$$

## 1. Refine the classes

Use $y=x+D$ whenever $v_2(x+D)>5\log m$. This costs at most
$O(m^{-5})$ of all inputs in (2). For each remaining valuation
$v$ put $K=k+1+v$. Pair each lower class modulo $2^K B$ with
its translate by $D$ in the upper interval. This is a partition
of the remaining integers on each side, since $K>v$. Translation
gives equal cardinalities and any matching inside a pair of
classes satisfies (1) of the card, even after division by $2^v$.

The first $K$ departure bits are fixed in each class. Indeed
on starts differing by $2^j$ the first $j$ bits agree and the
states after them differ by a power of three, hence by an odd number.
Thus the next bits differ, giving inductively a bijection from
residues modulo $2^j$ to words of length $j$. Write $a,a+d$
for the two counts of odd departures through $K$.
With weights equal to the actual class sizes divided by $D$,
$$
                  \mathbb E d^2\ll 1+k.                       \tag{4}
$$
In fact on each full interval the count through $k$ has second
moment about $k/2$ equal to $k/4+O(k^2 2^k/D)$ by rounding the
binary classes. Restriction can only reduce the unnormalized
second moment. The extra $K-k$ has bounded second moment since
the fraction divisible by $2^v$ is at most $2^{-v}+1/D$.
No independence of the two counts is used.

## 2. First passage for two continuous input laws

Work inside a single pair of classes. For now on each side take
$u$ continuous uniform on its full interval $[1,2)$ or $[2,3)$.
Use a real state $V$ starting at $Du$ and multiply by $1/2$
or $3/2$ according to the fixed bits through $K$, then according
to independent fair bits. On the first side the log height
relative to $D2^{-\lambda m}$ at date $K$ is
$$
                  \lambda m+\log u-K+\theta a.
$$
On the second side replace $a$ by $a+d$. Stop on first becoming
negative after $K$, or after $L$ additional steps if earlier
passage has not occurred. A passage has final relative height
$r\in[-1,0)$. We use the negative overshoot $r$ with its sign.

Set $\ell=\lceil C_0\log m\rceil$ for a sufficiently large
absolute $C_0$. Passage in fewer than $\ell$ steps is impossible
for large $m$. The chance of no passage by $L$ is exponentially
small since the mean decrease per step is $\gamma$ and
$10\gamma>1$. Here and below a sum of $n$ fair bits differs
from $n/2$ by at least $v$ with probability at most
$2\exp(-2v^2/n)$, by the exponential moment bound
$\cosh(t/2)\le\exp(t^2/8)$.

At each candidate date from $\ell$ through $L$ additional steps
test only that $-1\le r<0$ and the $\ell$ immediately preceding
heights are nonnegative. For fixed final word $w$ of length
$\ell$, this test depends just on $w,r$, identically on the
two sides. The extra mass counted over all dates is $O(m^{-4})$.
Indeed a previous negative height further back forces some
suffix of length $i>\ell$ in the fair part to have net decrease
less than one. Sum $O(\exp(-c i))$ over such lengths and the
$L$ dates. This bounds the expected number of spurious passages.

Let $h$ be the count of ones in $w$ and define
$$
 X=\lambda m-K+\theta a-\ell+\theta h-r,\qquad
 B_n(j)=2^{-n}\binom nj,\qquad
 g_I(s)=(\ln 2)2^s{\bf1}_{2^s\in I}.
$$
The binomial mass is zero off $0\le j\le n$. For any subinterval
$I$ of the first interval the density in $r$ contributed by
$u\in I$, before multiplying by $2^{-\ell}$ and the common
test indicator, is
$$
 F_I(X)=\sum_{0\le n\le L-\ell}\sum_{j\in\mathbb Z}
              B_n(j)g_I(n-\theta j-X).                       \tag{5}
$$
Here $n,j$ are the length and odd count between the fixed bits
and $w$. Solving for $\log u=n-\theta j-X$ gives the Jacobian
in $g_I$. The other side uses $F_I(X+\theta d)$ for subintervals
of $[2,3)$. In either case the argument is $\lambda m+O(\log m)$.

## 3. Uniform estimates for the sum

For $X=\lambda m+O(\log m)$ put
$$
 n_0=X/\gamma,\qquad t=j-n_0/2,\qquad z=t/\sqrt m,\qquad
 G_j=\sqrt{2/(\pi n_0)}\exp(-2\gamma^2t^2/n_0),\qquad
 L_j=4\gamma tG_j/n_0.
$$
We will use two estimates, one for the binomial weights and one
for their distribution modulo one.

**Binomial weights.** Write $s=n-\theta j-X$. For
$|s|\le12\log m$, $0\le n\le L-\ell$, and integral $|v|\le K+1$,
$$
 \begin{aligned}
 B_n(j)&=G_j+O((1+|s|)^2e^{-c z^2}/m),\\
 B_n(j-v)-B_n(j)&=vL_j+
 O((1+|v|)^2(1+|s|)^2 e^{-c z^2}/m^{3/2}).
 \end{aligned}                                                \tag{6}
$$
To see this, $n=n_0+\theta t+s$ and $j-n/2=\gamma t-s/2$.
For $|z|\le\log m$, $n$ is comparable to $m$. Stirling's
formula with the Taylor expansion at $1/2$ gives for $w'=j-n/2$
$$
 B_n(j)=\sqrt{2/(\pi n)}e^{-2(w')^2/n}
   \left(1+O\left(n^{-1}+(w')^2/n^2+(w')^4/n^3\right)\right).
$$
Replacing $n,w'$ in the Gaussian by $n_0,\gamma t$ changes
its log by $O((1+|z|)^3(1+|s|)^2/\sqrt m)$. This gives the
first line after decreasing $c$. For the difference use
$$
 \frac{B_n(j-1)}{B_n(j)}-1=\frac{2\gamma t-s-1}{n-j+1}.
$$
At $j-u$ in place of $j$ the right side is
$4\gamma t/n_0+O((1+|s|+|u|+z^2)/m)$ for $|u|\le K+1$.
Each $B_n(j-u)$ differs from $G_j$ by
$O((1+|u|)(1+|s|)^2e^{-c z^2}/m)$, by the first line applied
at $j$ and the product of at most $|u|$ adjacent ratios.
Telescoping the signed differences proves the second line.
For $|z|>\log m$ the fair bit tail bound at $j$ and $j-v$
absorbs all three powers of $\sqrt m$ upon decreasing $c$.

**Distribution modulo one.** For periodic functions $f$ of
period one with supremum norm and total variation both at most
one, uniformly in the translate $X$,
$$
 \begin{aligned}
 \sum_jG_j f(-\theta j-X)&=\gamma^{-1}\int_0^1 f+O(1/q),\\
 \sum_j\sqrt m L_j f(-\theta j-X)&=O(1/q).
 \end{aligned}                                                \tag{7}
$$
We give details to fix the scale $N$. The integral of the real Gaussian $G$
is $1/\gamma$, and $L_j=-G'(j)/\gamma$. For either weight
form the measure placing it at each $-\theta j-X$ on the
circle. Its Fourier coefficient at an integer $l$ is a sum
over $\xi\in l\theta+\mathbb Z$ of Gaussian transforms,
up to phases. Indeed periodize the real weight times
$\exp(2\pi i l\theta t')$ in its real argument $t'$ and
evaluate its absolutely convergent Fourier series at zero.
The Gaussian transform has modulus
$$
 \gamma^{-1}\exp(-\pi^2 n_0\xi^2/(2\gamma^2)),
$$
and differentiation multiplies this by $2\pi\sqrt m|\xi|/\gamma$
for the second weight. The same estimates hold for a positive
Gaussian of twice the width with unchanged integral, which
dominates both absolute weights up to a constant.

At $l=0$ the noncentral terms are exponentially small in $m$.
For $1\le |l|\le q/2$, a reduced convergent $a'/q$ gives
$\|l\theta\|\ge1/q-|l|/q^2\ge1/(2q)$, with $\|\cdot\|$
distance to the nearest integer. Absorb the derivative factor
in one quarter of the exponent. The nearest terms and the
exponentially smaller tail together cost
$$
 O\left(\exp\left(-\left(\frac{3\pi^2\lambda}{32\gamma^3}
               +o(1)\right)\frac{m}{q^2}\right)\right)=O(q^{-3}).
$$
Indeed $\gamma<5/24$ by $3^{12}>2^{19}$, so the coefficient
exceeds $3\ln2$ using $\pi>3$ and $\ln2<3/4$.

For completeness smooth the measures with the kernel proportional
to $(\sin(\pi H u)/\sin(\pi u))^4$ of integral one, where
$H=\lfloor q/4\rfloor$. Its degree is $2H-2$, its coefficients
have modulus at most one and its normalizing integral before
division is comparable to $H^3$. Indeed the quotient is
$O(\min(H,1/\|u\|))$ and at least a constant times $H$ in
modulus for $\|u\|\le1/(2H)$. Thus the normalized kernel has
first absolute moment $O(1/H)$ in circle distance. The smoothed
densities differ from the respective integral constants by
$O(q^{-2})$ uniformly. In particular the wider positive Gaussian
measure assigns $O(1/H)$ to every interval of length $1/H$ by
the kernel lower bound at its center. The variation measures
of both original measures therefore assign $O(v+1/H)$ to any
arc of length $v$. Translating $f$ by $u$ changes its integral
by $O(\|u\|+1/H)$, by integrating the variation of $f$ along
the intervening arcs. Averaging this estimate against the kernel
proves (7).

## 4. Match the full intervals before matching their parts

For any subinterval of either side the periodization
$\sum_{n\in\mathbb Z}g_I(n+u)$ has uniformly bounded variation
and supremum, and integral $|I|$. Use the first line of (6)
in (5). Each $j$ uses boundedly many $n$ and
$\sum_j e^{-cz^2}=O(\sqrt m)$. When extending the Gaussian
sum to all $n$, a term outside the original date range
requires $|t|\gg m$ since $n_0=\lambda m/\gamma+O(\log m)$
lies a linear distance from either boundary. Thus (7) gives
$$
                   F_I(X)=|I|/\gamma+O(1/q),                 \tag{8}
$$
also with $X+\theta d$ in place of $X$.

For the full intervals the difference is smaller. Put
$g(s)=(\ln 2)2^s{\bf1}_{s<0}$. Their kernels at a common
argument $s$ are $2g(s-1)-g(s)$ and
$3g(s-\theta)-2g(s-1)$. In the second kernel first replace
$s$ by $s-\theta d$. Reindexing (5) so every kernel is now
$g(n-\theta j-X)$ gives the coefficient of the difference
$$
 \begin{aligned}
 &2B_{n+1}(j)-B_n(j)-3B_n(j-d-1)+2B_{n+1}(j-d)\\
 &\hspace{18mm}=B_n(j-1)+B_n(j-d)-2B_n(j-d-1),
 \end{aligned}
$$
by Pascal's identity. The terms at the lower date boundary
have $2^s$ exponentially small since $j=O(\log m)$ there.
At the upper boundary $s<0$ requires $j>(n-X)/\theta$,
exceeding $n/2$ by a linear amount since
$\gamma L-\lambda m\gg m$. Shifts of size $O(\log m)$ leave
that cost exponentially small.

The terms with $s<-12\log m$ have total size $O(m^{-10})$
by counting the possible $n,j$. For the others (6) cancels
the common $B_n(j)$ and leaves
$(1+d-2(d+1))L_j=-(1+d)L_j$ as leading term. For every $j$,
$\sum_n g(s)(1+|s|)^2$ is bounded by a geometric sum.
Thus the remainders sum to $O((1+|d|)^2/m)$. In the leading
term extend the sum over $n$ to all integers. The part with
$s<-12\log m$ is negligible by the same geometric tail, and
the rest outside the date range costs exponentially little
as in (8). The periodization of $g$ has bounded variation
and supremum. Applying the second line of (7) proves
$$
 |F_{[1,2)}(X)-F_{[2,3)}(X+\theta d)|
 \ll \frac{1+|d|}{q\sqrt m}+\frac{(1+|d|)^2}{m}.             \tag{9}
$$

Restore the common test and the factor $2^{-\ell}$ for each
word. Integrating over $-1\le r<0$ and summing over the
$2^\ell$ words preserves the bound in (9). At each $w,r$
match the smaller of the two densities. Conditional on this
word and height in the tested measure, the input distribution
on each side has distribution function within $O(1/q)$ of
uniform by (8) divided by the full density $1/\gamma+O(1/q)$.
Using one uniform quantile for both gives
$|u_2-u_1-1|=O(1/q)$, including for distributions with atoms.
Sample the remaining path data conditionally on these choices.

Delete pairs that used a spurious date on either side. This
loses $O(m^{-4})$ more mass by Section 2. On the remaining
paths the designated date is unique, so both marginals are
bounded by the true first passage laws. Complete the remaining
marginals arbitrarily, including walks capped without passage.
This gives a coupling of the two continuous experiments.
Apart from mass bounded by (9) plus $O(m^{-4})$, they have
the stated spatial displacement and exactly the same real
state $D2^{-\lambda m+r}$ at their respective passage dates.

## 5. Compare the integer outputs

Use the following part of L13897 (1). For some $\delta_0>0$,
on an interval of $R$ consecutive positive integers, restricting
a uniform start to any one residue modulo an odd
$Q\le R^{\delta_0}$ changes the law of its state after any
integer $t\ge(\log R)/10$ by $O((\log R)^{-4})$ in total
variation. This uses progression step one and forgets the
odd count. Choose $\eta$ with $\theta\eta<\delta_0/2$.

Divide each normalized interval into $m^6$ equal bins. In the
continuous experiment write $s$ for the capped date including
the initial $K$ steps. Keep the bin of $u$ and the integer
output
$$
                    T^{P-s}\lfloor V_s\rfloor.               \tag{10}
$$
For a uniform integer $z$ in the corresponding refined class
keep the bin of $z/D$ and $T^P z$. We claim that these two
joint laws differ by $O(m^{-3})$ in total variation, uniformly
in the class.

First, bin weights differ in total by $O(m^6 2^K B/D)$ from
rounding. In one bin with fixed prefix count $a$, the image
after $K$ steps is one complete class modulo $B3^a$ on the
affine image interval. Indeed the state is
$3^a z/2^K+A/2^K$ on the class, with $0\le A\le3^K-2^K$
by iteration of the two branches. The image of successive
eligible inputs has spacing $B3^a$. The interval length is
$D m^{-6}3^a2^{-K}\ge2^m$ for large $m$, and the modulus fits
the preceding comparison since $K=O(\log m)$. Remove the
residue condition for the remaining $P-K$ steps at cost
$O(m^{-4})$. The shift $A/2^K$ is polynomially bounded.
Dropping it and replacing uniform integers by the floor of
the uniform real variable $V_K$ changes only a proportion
$O((1+(3/2)^K)2^{-m})$ in total variation. This works with
either prefix count.

Now replace one further step at a time by a fair multiplier.
After $h$ replacements use the output
$T^{P-\tau}\lfloor V_\tau\rfloor$ with $\tau=\min(s,K+h)$.
Only active paths change on the next replacement. Given the
bin, fair prefix and survival through $K+h$, $V_{K+h}$ is
uniform on an interval $J$. Each survival test cuts the input
bin by a linear inequality. The total conditional mass within
a bin of active prefixes with $|J|<2^m$ is at most
$$
             m^6\,2^{m+K+L}/D.
$$
Indeed the multiplier to this date is at least $2^{-K-L}$,
so this bound applies to the fraction of the bin for any such
prefix before weighting by its fair probability. Summing the
fair weights costs at most one. This error is exponentially
small since $1+5/16<\theta$.

Otherwise the integer parts on $J$ have parity weights
$1/2+O(1/|J|)$, and endpoint rounding contributes $O(1/|J|)$
in total variation. The even image fills the integer interval
in $J/2$ up to endpoint rounding. The odd image fills one
class modulo three in $(3J+1)/2$. Apply L13897 (1) to that
class for the remaining $P-K-h-1$ steps, and drop the half-unit
shift at cost $O(1/|J|)$. Thus the old output law is within
$O(m^{-4})$ of that using a fair multiplier followed by taking
the floor and continuing. All compared intervals have integer
lengths between $2^{m-2}$ and $2^{2m}$ for large $m$ since
$V_{K+h}\le3D(3/2)^{K+L}$. Every remaining time exceeds $m/4$.
The comparison therefore applies at every replacement. The
active weights sum to at most one per level. Telescoping
over $L$ levels proves the claim about (10).

## 6. From coupled paths to a bijection

Keep the joint continuous paths of Section 4. Couple each
side's bin and output maximally with its integer counterpart,
then draw the integer input conditionally on that counterpart.
This preserves both exact uniform class marginals. If the
matching in Section 4 and both comparisons succeed, write
$s_1,s_2$ for the passage dates and
$w_0=\lfloor D2^{-\lambda m+r}\rfloor$. At date $P$ the actual
states are $T^{P-s_1}w_0,T^{P-s_2}w_0$. Advance side $i$ by
$s_i-\min(s_1,s_2)$ steps to meet. Both dates are at most
$P+L<m$. Matching the bins changes the normalized displacement
by at most $2m^{-6}$, so (3) of the card holds.

Within a class pair multiply the coupling matrix by the
common cardinality. The row and column sums are one. Such a
matrix is a convex combination of permutation matrices. Indeed
every set of rows sees at least as many columns in its support
by summing the masses. This support inequality gives a matching
by induction on the size of the square. If a proper nonempty
set of rows sees just as many columns, match that square and
the complementary square separately. The latter satisfies the
inequality by adjoining the chosen rows to any set of remaining
rows. Otherwise choose any positive entry. Deleting its row
and column preserves the inequality for all remaining row sets.
This gives a supported permutation in either case.

Subtract the smallest entry on the permutation times the
permutation matrix, then rescale and repeat if mass remains.
Each step removes at least one positive entry. Choose a
permutation with at most the average fraction failing (3).

Combine these permutations and the frozen translations.
Averaging (9) using (4) and Cauchy–Schwarz, and adding
$O(m^{-3})$, gives (2) of the card. With
$k_*=\max_{N\le m\le2N} k(m)$ the summed fraction is
$$
 O_\eta\left(\sqrt{(1+k_*)\log N}+1+k_*\right)
$$
since $\sqrt N/q=O(\sqrt{\log N})$. This is $o(\log N)$
when $k(m)=o(\log m)$.

## 7. A finite distinction between the partners

For a control, modify the map only by fixing seven. Take
$D=81$, $x=98$, $x+D=179$, $y=197$. The upper sites are
odd and agree modulo nine. The two paths
$$
   98,49,74\qquad\text{and}\qquad197,296,148,74
$$
meet by date three and continue through $37,56,28,14,7$.
The translated site follows
$$
 179,269,404,202,101,152,76,38,19,29,44,22,11,17,26,13,20,10,5,8,4,2,1.
$$
Thus an early meeting need not give the translated site's
label in this modified map. This is a single pair with a
chosen modulus and gives no asymptotic frequency.
