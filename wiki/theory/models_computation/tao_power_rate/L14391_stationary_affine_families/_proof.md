---
name: theory/models_computation/tao_power_rate/L14391_stationary_affine_families/_proof
desc: |
  Select linearly independent parity differences. Their sums
  force large joint entropy of the slopes. Counting words with
  equal intercepts then determines the law of the columns and
  identifies the omitted lines.
tags: []
sources: []
created: 2026-12-23T02:38:12Z
updated: 2026-12-23T02:38:12Z
---

# theory/models_computation/tao_power_rate/L14391_stationary_affine_families/_proof

***

We prove the [[theory/models_computation/tao_power_rate/L14391_stationary_affine_families/_index|classification of stationary laws]].
We use the argument for a biased choice at full agreement in the
[[research/models_computation/tao_power_rate/stationary_affine_families|report on the two working proofs]].
The key is to obtain entropy for the slopes jointly. Uniformity of
each slope separately would allow the slopes to be dependent.
For comparison, the [[theory/models_computation/tao_power_rate/L14162_joint_blocks_of_binary_digits_and_parities/_proof|proof of L14162]]
gives the shift average argument and the calculation for
conditioning on a single slope. We include the needed arguments
for the joint process below.

## 1. Reading the rows

Write $[x]_n$ for reduction modulo $2^n$. All slopes $a_i$ are
units in $\mathbb Z_2$ and all intercepts $b_i$ are in
$\mathbb Z_2$. Track zero has $(a_0,b_0)=(1,0)$. At each date set
$m_i=[b_i]_1$ and choose $e_0=1$ with probability $p$ if $m=0$
and $1/2$ otherwise, using fresh randomness. Then $e_i=e_0\oplus m_i$,
with $\oplus$ denoting addition modulo two. For $Y_i=a_iX+b_i$
and $[X]_1=e_0$, substitution into $T(x)=(3^e x+e)/2$ on parity
$e$ gives $T(Y_i)=a_i'T(X)+b_i'$ with
$$
 a_i'=3^{e_i-e_0}a_i,\qquad
 b_i'=(3^{e_i}b_i+e_i-a_i'e_0)/2.                            \tag{1}
$$
The numerator is even and the update loses at most one bit of
precision per step.

For each $n$ the first $n$ parities determine the starting
residue modulo $2^n$ bijectively. Indeed, replacing $x$ by
$x+2^n z$ preserves the first $n$ parities. At each step the
difference is multiplied by $1/2$ or $3/2$, so the change in
$T^nx$ is $3^k z$ if $k$ of the parities are odd. Thus the two
lifts of each residue have opposite next parities. Write $q$ for the inverse
on words, also on infinite words by compatibility. A first
difference at position $j$, counting from zero, gives a difference
of valuation exactly $j$ after decoding.

Any chosen first row therefore comes from a unique $X$, and (1)
produces the parities of $a_iX+b_i$ in every other row. This also
holds at precision $2^n$ for a block of length $n$. At $p=1/2$
the first row consists of independent fair bits conditional on the
initial state, so $X$ is Haar under that conditioning.

## 2. Stationary components

Realize a stationary law on all integer dates by giving each
finite interval its stationary forward law. Use $S$ for the shift
on these paths of states and parity columns. We explain the
passage to ergodic components since the choice probabilities
must hold within a component. Sums and products over $j<n$ start
at $j=0$ unless specified otherwise.

For bounded real $f$ the averages $A_n f=n^{-1}\sum_{j<n}f\circ S^j$
converge almost surely to the conditional mean given invariant
events. Indeed for bounded $g$ put
$L_n=\max(0,\max_{1\le k\le n}k A_k g)$ and $L_0=0$.
The recursion $L_n=\max(0,g+L_{n-1}\circ S)$ gives
$g\mathbf1_{\{L_n>0\}}\ge L_n-L_n\circ S$.
Integrating and passing to the limit shows
$\int_{\{\sup_n A_n g>0\}}g\ge0$. For the invariant upper limit
$\bar f$ of $A_n f$, take $g=f-\bar f+\delta$ with $\delta>0$.
The set of integration has full measure, so $\int\bar f\le\int f$
on sending $\delta$ to zero. Applying this to $-f$ gives the
opposite bound for the lower limit. The limits agree almost
surely. Integration on each invariant event identifies the limit.

Apply this to the countable algebra of cylinders given by finite
dates and finite precisions. The limits define conditional
probabilities given the invariant events. They give stationary
laws by consistency of the finite distributions, since shifting
each average changes only its ends. Write $\lambda_\omega$ for
the resulting law at path $\omega$. The conditional probability
identity extends from cylinders to all measurable sets by the
monotone class theorem.

For a cylinder $C$ let $f_C$ be the limiting frequency of $C$,
set to zero where the limit fails to exist. For each rational
$u$ the event $\{f_C>u\}$ is invariant, so
$$
 \lambda_\omega\{f_C>u\}=\mathbf1_{\{f_C(\omega)>u\}}
 \quad\text{almost surely}.
$$
There are countably many tests. Thus for almost every $\omega$,
under $\lambda_\omega$ all the frequencies equal their values
$f_C(\omega)=\lambda_\omega(C)$ almost surely. The limits exist
there since the set where they all exist has full conditional
probability. Integrating the averages over any invariant event
under $\lambda_\omega$ makes that event independent of every
cylinder and hence of itself. This proves ergodicity.

Every invariant event is measurable up to null sets from the
strict past. Approximate it in probability by a cylinder and shift
the cylinder into the past, preserving the error. Thus the
conditional choice rule given the past and current state survives
the decomposition. Indeed, multiplying its defining expectation
identity for any past and current state cylinder by the indicator
of any invariant event leaves the identity true. Conditioning and
using the countable cylinders proves the rule on almost every
component. The deterministic updates hold there as well.

Work on one such component. If the probability of any disagreement
at a date is zero, all rows agree forever almost surely. Thus
$(a_i-1)X=-b_i$ by decoding. For $0<p<1$ the common input has
no atoms given almost every initial state, since the chance of
any prescribed $n$ common bits is at most $\max(p,1-p)^n$.
A nonidentity line meets the identity line in at most one
point, so every line is the identity. For $p=0$ the input is
$0$, and for $p=1$ it is $-1$, since both are fixed by $T$.
Thus $b_i=0$ and $b_i=a_i-1$, respectively. All the states just
listed are fixed by (1), so their point masses are stationary.
On an ergodic component the fixed state is deterministic, since
each of its residues is invariant.

## 3. Selecting the differences

Suppose henceforth that a nonconstant column has positive
probability. The coset of each slope modulo
$G=\overline{3^{\mathbb Z}}\subset\mathbb Z_2^\times$ is
invariant and thus fixed. There are two cosets. For $n\ge3$ the
order of $3$ modulo $2^n$ is $Q=2^{n-2}$ since $3^2-1=8$ and
each further squaring adds one to the valuation of the difference
from one. The powers therefore occupy all the residues equal to
$1$ or $3$ modulo eight. The other coset is $5G$.

From the differences $e_i-e_0$ at date zero choose a basis
of their span as real random variables modulo almost sure
equality. Relabel the corresponding tracks as $1,\ldots,D$.
We have $D\ge1$. Denote their slopes
and intercepts at date $t$ by the vectors $A_t,B_t$, and set
$$
 \begin{aligned}
 W_t&=(e_0(t),\ldots,e_D(t)),\qquad M_t=[B_t]_1,\\
 \Delta_t&=(e_i(t)-e_0(t))_{1\le i\le D}=(1-2e_0(t))M_t.
 \end{aligned}
$$
Each omitted difference is the same fixed linear form in
$\Delta_t$ at all dates almost surely, by stationarity. Hence
$M_t=0$ detects full agreement even among the omitted tracks.
The choice rule is unchanged on the selected family. In particular
given the history $\mathcal F_t$ through the state at date $t$
before the choice, $\Delta_t$ is equally likely to be $M_t$ or
$-M_t$ when $M_t\ne0$, and is zero otherwise. Its second moment
matrix
$$
 \Sigma=\mathbb E(\Delta_t\Delta_t^\top)=\mathbb E(M_tM_t^\top)
$$
is positive definite by the basis property.

## 4. Joint entropy of the slopes

Use entropy $H$ in bits. We prove
$$
 H([A_0]_n)=Dn-o(n).                                         \tag{2}
$$
In each of the fixed cosets take representative $1$ or $5$.
Relative to those representatives write $Z_t$ for the exponents
of $3$ modulo $Q$ representing $[A_t]_n$. Then
$Z_{t+1}=Z_t+\Delta_t\bmod Q$. Let
$U_j=\sum_{0\le t<j}\Delta_t$ before taking residues, and let
$L$ be the full initial state. Conditional on $L$, the increments
are orthogonal in mean square by their zero conditional means, so
$\mathbb E(|U_j|^2\mid L)\le Dj$.

**Displacement on the scale $R$.** Almost surely
$j^{-1}\sum_{t<j}M_tM_t^\top\to\Sigma$ by Section 2.
For almost every $L$ the same event has conditional probability
one. Fix such a state and use the forward law from it. For
$\xi\in\mathbb R^D$ and $j=R^2$ the conditional characteristic
factor for increment $t$ is
$$
 c_t=\mathbb E\big(\exp(i\xi\cdot\Delta_t/R)\mid\mathcal F_t\big)
     =\cos(\xi\cdot M_t/R).
$$
For large $R$ the factors are positive and $1+O_\xi(R^{-2})$,
uniformly in $t$. Their product through $t<j$ tends almost
surely to $\exp(-\xi^\top\Sigma\xi/2)$ by expanding the log
cosine, with summed remainder $O_\xi(R^{-2})$. For $k\le j$,
$$
 \frac{\exp(i\xi\cdot U_k/R)}{\prod_{t<k}c_t}
$$
is a martingale of mean one bounded in modulus by a constant
depending only on $\xi,D$. At $k=j$ multiply back by the product.
Replacing it by its limit costs $o(1)$ in expectation. Thus the
conditional characteristic function $\phi_R(\xi)$ of $U_{R^2}/R$
tends to $\exp(-\xi^\top\Sigma\xi/2)$.

For fixed $K\ge2$ it follows that the largest conditional mass
of any translated cube of side $1/K$ for $U_{R^2}/R$ is at most
$$
 C_\Sigma K^{-D}+o(1).                                      \tag{3}
$$
Indeed on a cube centered at $u$ the function
$\exp(-K^2|x-u|^2/2)$ is at least $\exp(-D/8)$. This function
is the integral of $\exp(i\xi\cdot(x-u))$ against the centered
Gaussian density of covariance $K^2 I$, by the one-dimensional
Gaussian integral in each coordinate. Its conditional mean is
bounded by the integral of $|\phi_R|$ against this density,
uniformly in $u$. By dominated convergence the bound tends to
at most $(2\pi)^{-D/2}K^{-D}\int\exp(-\xi^\top\Sigma\xi/2)\,d\xi$.
The integral is finite by positive definiteness.

**Entropy inside a box.** Use powers of two $K\mid R\mid Q$.
For $z\in\mathbb Z^D$ let $C_b(z)=\lfloor z/b\rfloor$
coordinatewise. Represent $Z_t$ in $[0,Q)^D$ before applying
$C_b$. The box of side $R$ is determined by that of side
$R/K$. Stationarity and conditioning give, with $j=R^2$,
$$
 \begin{aligned}
 H(C_{R/K}(Z_0)\mid C_R(Z_0))
 &\ge H(C_{R/K}(Z_j)\mid C_R(Z_j),L)\\
 &=H(C_{R/K}(Z_j)\mid L)-H(C_R(Z_j)\mid L).
 \end{aligned}                                               \tag{4}
$$
The second term is bounded by a constant depending only on $D$.
Given $L$, the coarse box is determined by its unwrapped offset
$C_R(Z_0+U_j)-C_R(Z_0)$. This integer vector has bounded
conditional second moment by the bound for $U_j$. The same holds
for the winding vector $C_Q(Z_0+U_j)$ since $Q\ge R$. For either
vector the entropy bound follows by comparison with probabilities
proportional to $(1+|v|)^{-D-2}$ on $\mathbb Z^D$. Indeed Jensen's
inequality bounds entropy by the mean negative log of any such
comparison probabilities.

The fine box and winding vector together recover the unwrapped
fine box $C_{R/K}(Z_0+U_j)$. Hence (4) is bounded below by
$$
 H(C_{R/K}(Z_0+U_j)\mid L)-O_D(1).
$$
For fixed $L$, each such box restricts $U_j/R$ to a translated
cube of side $1/K$. Let $b_R(L)$ be the supremum of the
conditional masses over all translates in $\mathbb R^D$. The law of
$U_{R^2}$ given $L$ uses neither $n$ nor $Q$, so $b_R(L)$ is
the same bound for every $Q$. The error in (3) tends to zero
for almost every $L$, with no uniformity in $L$ needed.
The entropy at $L$ is at least $-\log_2 b_R(L)$. Applying
Fatou's lemma to this nonnegative lower bound gives
$$
 \liminf_{R\to\infty}\ \inf_{Q:\,R\mid Q}
 H(C_{R/K}(Z_0)\mid C_R(Z_0))
 \ \ge\ D\log_2 K-O_\Sigma(1).
$$
Here the infimum runs over the indicated powers of two and the
constant is independent of $K$.

For fixed $K$ sum the conditional entropies from width $Q$ to
$Q/K$, then $Q/K$ to $Q/K^2$, and so on. Keep the steps down
to any fixed sufficiently large cutoff for the preceding lower
bound with an extra loss of one bit per step. Their sum is at
most $H(Z_0)$ by the chain rule. There are
$(n-2)/\log_2 K-O(1)$ such steps for this law and $K$. Dividing by $n$,
then letting $n$ and finally $K$ tend to infinity, proves (2)
since $H(Z_0)=H([A_0]_n)\le D(n-2)$.

## 5. Information in a block

Put $W^n=(W_0,\ldots,W_{n-1})$, $P_n=[A_0]_n$ and $V_n=[B_0]_n$.
Let $s=\lim_n H(W^n)/n$ be the entropy rate. The limit exists
since by stationarity the successive conditional entropies in
the chain rule are nonincreasing. Write $h$ for the mean of
the entropy of the choice, one bit when $M_t\ne0$ and binary
entropy $H_2(p)$ when $M_t=0$. Thus $h>0$.

For fixed $k$, the chain rule for $H(W^n\mid P_k)$ has terms
$$
 H(W_t\mid W^t,[A_t]_k).
$$
Indeed the slope update is invertible given the columns.
Dropping the first column from the conditioning shows by
stationarity that these terms are nonincreasing in $t$. For
each fixed $k$ their average tends to $s$ since $P_k$ costs at
most $Dk$ bits. Thus the term at $t$ is at least $s$ for every
$t,k$. We can now take $k=n$ to get
$$
 ns\le H(W^n\mid P_n)\le H(W^n)=ns+o(n).                     \tag{5}
$$

Given $P_n,V_n$ and the columns before date $t<n$, (1)
determines $M_t$ and the conditional choice rule still applies.
Hence $H(W^n\mid P_n,V_n)=nh$. Conversely, given $P_n=a$ and
the word $w$ with rows $w_i$, one recovers $V_n$ as
$$
 \pi_a(w)=\left([q(w_i)-a_iq(w_0)]_n\right)_{1\le i\le D},
$$
where each difference is reduced modulo $2^n$. The chain rule
and (5) yield
$$
 H(V_n\mid P_n)=(s-h)n+o(n).                                 \tag{6}
$$

**Prefix probabilities.** Denote the law of $W^j$ by $\mu_j$.
For any fixed $0<\epsilon<\min(1,s)$, retain words of length
$n$ satisfying
$$
 \mu_j(w^j)\le 2^{-(s-\epsilon)j}
       \qquad(\epsilon n\le j\le n).                        \tag{7}
$$
Here $s\ge h>0$ by the preceding entropy identities. The retained
mass tends to one. We give the needed direction of the information
limit.

Let $\mathcal P$ be the entire column past at date zero and let
$g$ be minus the binary log of the conditional probability of the
realized $W_0$ given $\mathcal P$. Then $\mathbb E g=s$.
Indeed the conditional probabilities given successively longer
finite pasts converge in mean square to those given $\mathcal P$.
They are orthogonal projections onto increasing spaces whose union
is dense in the space of square integrable past functions, by
cylinder approximation. Entropy is bounded and continuous on this
finite probability simplex and the finite conditional entropies
decrease to $s$.

Write $\nu_j$ for the law of $W^j$ given $\mathcal P$. Then
$-\log_2\nu_j(W^j)=\sum_{t<j}g\circ S^t$ by the conditional
probability chain rule. The lower limit of its average is at least
$s$ almost surely by applying Section 2 to bounded truncations of
$g$ and using ergodicity. Also
$\mathbb E(\mu_j(W^j)/\nu_j(W^j)\mid\mathcal P)\le1$, by summing
on the support of $\nu_j$. For every $\delta>0$ the chances that
this ratio exceeds $2^{\delta j}$ are summable. Thus almost surely
$\liminf_j -j^{-1}\log_2\mu_j(W^j)\ge s$. This proves the
assertion about (7).

## 6. Counting equal intercepts

Compare the true joint law $\lambda$ of $(P_n,W^n)$ with the
law $\rho$ under which the slopes are independent uniform odd
residues and independent of a word of law $\mu_n$. The relative
entropy in bits satisfies
$$
 D_{\rm KL}(\lambda\Vert\rho)
 =D(n-1)-H(P_n\mid W^n)=o(n)                                \tag{8}
$$
by (2) and (5). For each slope vector $a$ put
$$
 r_a(z)=\sum_{\substack{w\ {\rm retained}\\ \pi_a(w)=z}}\mu_n(w)
$$
without renormalizing.

Take two distinct retained words $w,w'$ with exactly $j$ common
initial columns. All decoded differences are divisible by $2^j$
and at least one has valuation exactly $j$. A collision requires
$$
 q(w_i)-q(w'_i)\equiv a_i(q(w_0)-q(w'_0))\pmod{2^n}
                \qquad(1\le i\le D).
$$
Since the slopes are odd, every difference must then have
valuation $j$, including that of the first row. Dividing by
$2^j$ fixes each slope modulo $2^{n-j}$. Thus the chance over
the reference slopes is at most $2^{-D(n-j)+D}$.

For $j\ge\epsilon n$ the total mass of retained word pairs
sharing $j$ initial columns under two independent samples is
at most $2^{-(s-\epsilon)j}$ by (7), by fixing the first word.
This includes identical words at $j=n$. For $j<\epsilon n$
use mass at most one. Expanding the squares and summing over $j$
gives, with $\alpha=\min(s,D)$,
$$
 \mathbb E_{\rho}\sum_z r_{P_n}(z)^2
   \le (n+1)2^D\,2^{-(\alpha-D\epsilon)n}.                   \tag{9}
$$
Indeed for the short prefixes $D(n-j)\ge D(1-\epsilon)n$,
and for the others $D(n-j)+(s-\epsilon)j\ge(\alpha-\epsilon)n$.
Both bounds are at least $(\alpha-D\epsilon)n$ since $D\ge1$.

Fix $0<\beta<\alpha$ and take $\epsilon$ small enough that
$\alpha-D\epsilon>\beta$. For each $a$ mark the cells $z$ with
$\Pr_\lambda(V_n=z\mid P_n=a)>2^{-\beta n}$, marking none at
slopes of zero true mass. There are at most $2^{\beta n}$
marked cells per slope. Let $E$ be the event that a retained word
projects into a marked cell. By Cauchy–Schwarz in the cells and
then in the slopes,
$$
 \rho(E)\le\left(2^{\beta n}\mathbb E_\rho
                         \sum_z r_{P_n}(z)^2\right)^{1/2}.
$$
This decays exponentially by (9). When $\rho(E)>0$, grouping
the relative entropy by $E$ and its complement gives
$D_{\rm KL}(\lambda\Vert\rho)\ge\lambda(E)\log_2(1/\rho(E))-1$.
Indeed the conditional relative entropies are nonnegative by
Jensen's inequality and the entropy of the event is at most one.
A reference null event is also null under $\lambda$. Thus (8)
gives $\lambda(E)=o(1)$. The discarded words have mass $o(1)$
under both laws. Except on mass $o(1)$ the true conditional
information of $V_n$ given $P_n$ is therefore at least $\beta n$.

By (6), letting $\beta$ increase to $\alpha$ yields
$$
 s-h\ge\min(s,D).
$$
If $s\le D$ this would give $s-h\ge s$, impossible since
$h>0$. Hence $s>D$ and $s\ge D+h$. But
$s\le H(W_0)=H(M_0)+h\le D+h$, so equality holds throughout
this last chain. The mismatch vector is uniform on $\{0,1\}^D$.
Every successive conditional column entropy equals the first,
since they decrease to that same value. Thus the columns are
independent at nonnegative dates and, by stationarity, on all
integer dates.

## 7. Which rows coincide

With $e_0=0$ each nonzero binary vector occurs as $\Delta_t$
with positive probability. On such a column an omitted
difference must take value zero or one. Testing its linear form
on the coordinate vectors gives coefficients in $\{0,1\}$,
and testing on sums of two distinct coordinate vectors permits
at most one coefficient equal to one. The omitted track therefore
has the same parity at every date as a fixed selected track or
the reference track.

Equal future rows give equal inputs by decoding. For two unequal
lines at the initial state this specifies at most one value of
$X$, since $\mathbb Z_2$ is an integral domain. By Section 6
each column is nonconstant with probability $1-2^{-D}$,
independently at successive dates. Thus almost surely there
are infinitely many nonconstant columns, also conditional on
almost every initial state. For a fixed state and prescribed
$X$, every choice is specified. A prefix with $k$ nonconstant
columns has probability at most $2^{-k}$ under the choice rule.
The prescribed path with infinitely many such columns thus has
probability zero. This proves equality of the lines themselves.
Distinct selected tracks, including the reference, cannot
coincide with positive probability since their parities disagree
with probability $1/2$ independently at each date. Thus there are
exactly $D+1$ groups at date zero, with a fixed partition on the
component. By stationarity this same partition holds almost
surely at all dates.

## 8. The state law

Fix a precision $n\ge3$. For a nontrivial character $\chi$ of
$(\mathbb Z/Q\mathbb Z)^D$ set
$$
 F=\mathbb E(\chi(Z_0)\mid (W_t)_{t\in\mathbb Z}),\qquad
 J_t=\chi(\Delta_t).
$$
By stationarity and the exponent update,
$F\circ S^k=F\prod_{t<k}J_t$.
Also $|\mathbb E J_0|<1$ since $\Delta_0$ takes zero and every
coordinate vector with positive probability, including at the
endpoint biases. Hence
$$
 \mathbb E|F|^2
   =\mathbb E\left[(F\circ S^k)\overline F
                              \prod_{t=0}^{k-1}\overline{J_t}\right].
$$
Replace $F$ and its shift by their conditional expectations on
columns within distance $l$ of their respective dates. The error
is at most twice the mean absolute approximation error since
both functions have modulus at most one. For $k>2l+1$ the
$k-2l-1$ factors strictly between these windows are independent
of everything else in the approximation and of one another.
Its modulus is at most $|\mathbb E J_0|^{k-2l-1}$. Let $k$ tend
to infinity, then $l$ tend to infinity, using cylinder approximation
as in Section 5. We get $F=0$ almost surely. By finite Fourier
inversion the exponents are jointly uniform conditional on all
columns at every precision. This proves the independent Haar
slope laws on their cosets and independence from the record.

Given $P_n=a$, a word $w$ of length $n$ thus has probability
$2^{-Dn}$ times the product of its conditional choice probabilities
for the first row, since the mismatch vectors are independent
uniform vectors. At slopes $a$ and fixed intercept residues $z$
the compatible words are exactly those with $\pi_a(w)=z$, by
Section 1. Summed over these words the products equal one,
since they are the branch weights for the chain from these
residues. This remains true when some choices have weight zero.
Thus $\Pr(V_n=z\mid P_n=a)=2^{-Dn}$. Applying the same count
at any precision $N\ge n$ and reducing the intercepts modulo
$2^n$ gives $\Pr(V_n=z\mid P_N)=2^{-Dn}$. Since the slope
residues generate the full slope information, the intercepts
are independent Haar variables independent of the slopes.

Conversely start with these product laws and copy the lines
within each prescribed group. Write $B_0=M_0+2z$. The vector
$z$ is Haar independent of $M_0$ and the slopes. Given the column,
the slopes still have their product law and multiplication by the
specified powers of three preserves it. Given also the slopes,
each updated intercept in (1) is $3^{e_i}z_i$ plus a fixed
translation, hence the new intercept vector again has its
independent Haar law. This proves stationarity. Copies stay
identical, and mixing the stationary laws preserves stationarity.
The same calculation shows that from each such product law the
updated state is independent of the column. Iterating gives the
stated column law, and given the initial slopes the same argument
for the unread intercept bits gives the same record law.
