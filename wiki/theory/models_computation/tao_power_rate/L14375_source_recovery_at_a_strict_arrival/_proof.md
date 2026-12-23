---
name: theory/models_computation/tao_power_rate/L14375_source_recovery_at_a_strict_arrival/_proof
desc: |
  Compare each strict suffix row on a short interval with
  its mass in one ternary class. Group the exact observations
  before summing errors. Source spacing and a hypergeometric
  count give the transition for a single guess.
tags: []
sources: []
created: 2026-12-23T00:40:58Z
updated: 2026-12-23T00:40:58Z
---

# theory/models_computation/tao_power_rate/L14375_source_recovery_at_a_strict_arrival/_proof

***

For [[theory/models_computation/tao_power_rate/L14375_source_recovery_at_a_strict_arrival/_index|L14375]]
use the strict integer rows of L14031 and the comparison in
L13897. The low-width part of the resampling test additionally
uses L13794. Keep the notation of the statement, put
$\sigma=1/128$ and extend the fair binomial masses
$p_s(i)=2^{-s}\binom si$ by zero outside $0\le i\le s$.

## 1. A strict row split by residue

Write $K_z(s,i)$ for the sum of $z/u$ over positive $u$ with
$T^s u=z$, $J_s(u)=i$ and $T^r u>2^{\sigma(s-r)}z$ at $0\le r<s$.
Allow even sources. The terminal here may be any positive integer
prime to three, even or odd. In
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, proof section 1]]
the integer calculation before the condition on excess gives
$$
 K_z(s,i)=\sum_{0\le h\le r\le s} E_{z,h}(r)p_{s-r}(i-h),
 \quad
 \sum_{r\ge v,\ 0\le h\le r}|E_{z,h}(r)|\ll(1+v)^{-8},
 \quad \kappa_z=\sum_{r,h} E_{z,h}(r)\asymp1 .
$$
Consequently, uniformly in $i,z$,
$$
 K_z(s,i)=\kappa_z p_s(i)+O((1+s)^{-1}).                       \tag{5}
$$
Indeed the first spatial difference of $p_v$ has supremum
$O((1+v)^{-1})$ by integrating $O(|t|)|\cos(t/2)|^v$ on
$[-\pi,\pi]$ in Fourier inversion. The binomial recurrence
therefore bounds a shift with $r\le s/2$ by $O(r/(1+s))$.
Sum using the absolute first moment, then use the absolute tail
for $r>s/2$. In particular $K_z(s,i)\ll(1+s)^{-1/2}$ everywhere
and $K_z(s,i)\asymp_C s^{-1/2}$ in the central range.

Take $N=n-d$, $h=k-l$, $m=N-\theta h$ and $q=3^{l+b}$.
Choose $\delta$ small enough that $m\ge\gamma n/2$ for every
$0\le l\le d$ and large $n$. Denote restriction of the row to
$U\equiv u\bmod q$ by a further argument $[u]_q$. We claim
$$
       qK_z(N,h,[u]_q)=K_z(N,h)+O(n^{-4})                       \tag{6}
$$
for every $u$. In proving this we use only $N=n-d$,
$m\ge\gamma n/2$, $0\le h\le N$ and $q$ odd with
$\log q\le 2\theta\delta n$.

Read the suffix backwards from $z$ with $u_N=U$, $u_0=z$,
$Tu_i=u_{i-1}$. Put $w_i=3^{J_i(u_i)}2^{-i}$. Then
$w_i u_i\le z$ and $w_i<2^{-\sigma i}$ for $i>0$.
The additive and multiplicative forms of the recursion give
$$
 z-2^{-m}U=\tfrac13\sum_{i:\ u_i\ {\rm odd},\ 1\le i\le N}w_i
             \ll 1,\qquad
 \frac{z2^m}{U}=\prod_{i:\ u_i\ {\rm odd},\ 1\le i\le N}
                     (1+1/(3u_i))\ll1 .
$$
The product bound uses $u_i>z2^{\sigma i}$. Intersect the two
bounds. The resulting interval has length $O(2^m)$ independently
of $z$, and throughout it $U\asymp z2^m$.

For the first $v=\lfloor\gamma n/8\rfloor$ departures the strict
inequalities hold everywhere on this interval by halving at
worst, since $m-v-\sigma n$ is positive and linear in $n$.
The pair $(T^vU,J_v(U))$ decides the rest of the row conditions.
Use blocks of $D=2^{\lfloor m/2\rfloor}$ consecutive integers and
apply [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
with step one, error exponent 5 and time coefficient $\gamma/8$.
Indeed $v\ge(\gamma/8)\log D$ eventually. If its exponent is
$\delta_0$, take $2\theta\delta<\gamma\delta_0/5$, so that
$q\le D^{\delta_0}$ with room to spare. The row fraction in
a class differs from the block fraction by $O(n^{-5})$.
Scaling the class by $q$ costs an additional $O(q/D)$ in
fractions from rounding. Within each block $z/U\asymp2^{-m}$
has relative oscillation $O(D2^{-m})$. Sum the weighted errors
over the interval and bound a last incomplete block trivially by
$O(qD2^{-m})$. This proves (6).

## 2. Fixing a word and the source trits

Every chronological parity word $w$ of length $d$ corresponds
to one starting class modulo $2^d$. Indeed two lifts differing
by $2^r$ of a length $r$ class differ after $r$ steps by the
odd number $3^{J_r}$, so their next parities differ.
For a word starting with one and containing $l$ ones write
$$
 2^d U=3^l x+B_w,\qquad F_w=2^{-d}B_w,\qquad D_l=d-\theta l .
$$
The offset $F_w$ starts at zero and each bit updates it to
$F/2$ or $(3F+1)/2$. Thus $0\le F_w\le(3/2)^d-1$.
For $r\bmod 3^b$ the word and trit condition $x\equiv r\bmod3^b$
are possible at $U$ precisely when
$$
             U\equiv 2^{-d}(B_w+3^l r)\pmod{3^{l+b}}.           \tag{7}
$$
In fact this gives the integer $x=2^{D_l}(U-F_w)$. To see
its word, invert the last step. For a final zero take $2U$.
For a final one, reduction modulo three gives $3\mid2U-1$,
so take $(2U-1)/3$, an odd integer. The remaining equation
has the shorter word and one fewer factor of three in this
second case. Induction proves the assertion.

On the strict suffix $F_w/U\ll2^{-c n}$ for an absolute
$c>0$ after shrinking $\delta$. Thus
$x\asymp z2^{n-\theta k}$, and $x2^{-d}>z2^{\sigma n}$.
All the lifted sources are positive and satisfy the missing
strict inequalities. Their weights are
$$
        z/x=2^{-D_l}(z/U)(1+O(2^{-c n})).
$$
Using (6) at the one class (7), the total weight of $w,r$ is
$$
         2^{-d}3^{-b}\big(K_z(n-d,k-l)+O(n^{-4})\big).         \tag{8}
$$
For later use this argument also works with even $z$ prime to
three and a noncentral $k$ when both $m$ and $n-\theta k$ are
at least $\gamma n/2$ and $0\le h\le N$.

Sum over trits and use (5). The word weights differ from
$2^{-d}\kappa_z p_{n-d}(k-l)$ by $O(1/n)$ in summed absolute
error. The latter weights sum over words starting with one to
$\kappa_z(k/n)p_n(k)$ by counting length $n$ words with $k$
ones. This proves the total weight estimate. The normalized
prefix law differs by $O_C(n^{-1/2})$ in total variation from
the first $d$ letters of a uniform such word with first letter
one. Also (8) and the upper row bound give pointwise domination
by $O_C(1)$ times the fair word law with first bit one.

## 3. Counting and entropy

For fixed $U,l$, the two residues determine $j$ and there
are at most $M$ possible labels. If $\Delta\le t$ the lower
tail in (1) is empty. Otherwise the cells in that tail use
at most $M2^{\Delta-t}=2^{D_l-t}$ sources in total for
this $U,l$. Each has weight $\ll 2^{-D_l}z/U$. Sum over $U$
by (5) and over $l$ by counting the $d+1$ possibilities.
Division by the total weight proves the first bound of (1).

For the other bound the fair word law has bounded
$\mathbb E\sqrt{F_w}$. Indeed after the first bit the recursion
bounds the next mean by the current mean times
$(1+\sqrt3)/(2\sqrt2)<1$ plus one. The domination just proved
transfers the bound, so $F_w>2^{t/2}$ costs $O_C(2^{-t/4})$.
All other sources in a fixed cell lie in one interval of length
$2^{D_l+t/2}$ and in a single class modulo $M$. They number
at most $1+2^{\Delta+t/2}$. For $t\ge6$ this is less than
half the cell if $Q>2^{\Delta_++t}$. When $\Delta\le-t$
at most one such source occurs. Thus on either event in the
second line of (1) at least half the sources are exceptional.
Weights within the cell are comparable. Charging the cell to
these sources proves (1). Taking $t$ a sufficiently large
multiple of $\log(2d)$ and summing over $a,b$ gives the
simultaneous bound.

Comparability also gives
$H(x\mid U,l,j,R)=\mathbb E\log Q+O(1)$, since each conditional
point mass is $O(1/Q)$. Integrating (1) bounds this entropy by
$\mathbb E\Delta_+$ up to $O_C(\log(2d))$ in either direction.
At $(a,b)=(1,0)$ both labels and $j$ are fixed, so this gives
$H(x\mid U,l)=\mathbb E(D_l)_++O_C(\log(2d))$. Subtract the
two identities and use $j$ determined by $R$ and
$H(j\mid U,l)\le\log(d+1)$. Since $l=k-J_{n-d}(U)$ this proves
both forms of (2). Domination by the fair word law gives
$\mathbb E|l-d/2|\ll_C\sqrt d$, proving the leading term.

## 4. The transition for recovery

Under the approximating word law of section 2, $l-1$ is
hypergeometric with population $n-1$, $k-1$ successes and
$d-1$ draws. Its mean is $\mu-1$. Its exact variance is
$s^2(n-1)/(n-2)$. For a direct normal estimate write
$b_r(v)=\binom rv p^v(1-p)^{r-v}$. The probability at $l$
is
$$
              \frac{b_{d-1}(l-1)b_{n-d}(k-l)}
                         {b_{n-1}(k-1)} .
$$
Here $p$ stays bounded away from zero and one. For
$u=l-\mu$ with $|u|\le C_1\sqrt{d\ln d}$ apply Stirling's formula
to both numerator terms. At displacement $\pm u$ from $rp$
the natural log of each is
$$
 -\tfrac12\ln(2\pi rp(1-p))-\frac{u^2}{2rp(1-p)}
      +O_C\big((1+|u|)/r+|u|^3/r^2\big)
$$
by Taylor expansion of the entropy exponent. Use zero
displacement in the denominator. Since $n-d\gg d$ the ratio
is $s^{-1}\varphi(u/s)$ with relative error
$O_C((1+\ln d)^{3/2}/\sqrt d)$ for fixed $C_1$, where
$\varphi$ is the standard normal density. Outside this range
the ratio is dominated by a constant times the first binomial
mass because $n-d\asymp n$. A binomial tail bound and the
normal tail cost $O(d^{-2})$ for sufficiently large $C_1$.
Summing the normal density on the lattice costs $O(1/s)$
in distribution functions by bounded variation. Restore the
$O_C(n^{-1/2})$ word law error.

Take $t=20\log(2d)$. By (1), on $\Delta\le-t$ the total
probability of nonuniqueness is $O_C(2^{-t/4})$. On
$\Delta\ge2t$ the mass with $Q<2^t$ is $O_C((d+1)2^{-t})$,
and on the other cells even an optimal guess succeeds
conditionally with probability $O(2^{-t})$. The intervening
strip costs $O_C(t/\sqrt d)$ by the point mass bound from
the binomial ratio and the word law error. Both probabilities
in (3) therefore equal $\Pr(\Delta\le0)$ within the stated
error. The inequality is $l\ge(d-L)/\theta$, giving (3).

## 5. Replacement while retaining the exact suffix

First replace each weight by $2^{-D_l}z/U$ with the exponentially
small relative cost of section 2. At fixed $U,l,j$ and label
$R$ write $A_R$ for the number of compatible words with these
counts and initial binary label. Test their trits by (7).
Over labels with count $j$ the replacement array is constant,
$$
             A'_R=\frac{\sum_R A_R}{3^b\binom{a-1}{j-1}} .
$$
Multiply $\sum_R|A_R-A'_R|$ by $2^{-D_l}z/U$ and sum over
$U,l,j$. The absolute value has already been taken at the
exact observation. The remaining array depends on $U$ only
through its class modulo $q=3^{l+b}$. We can now apply (6).
For each $l$ the sum of the original multiplicities over
classes, labels and $j$ is $\binom{d-1}{l-1}3^b$ by (7).
The replacement has the same sum. Since $2^{-D_l}/q=2^{-d}3^{-b}$,
the error summed over all counts is $O(n^{-4})$ before
normalization, by bounding the absolute differences by the
two positive arrays added together.

The resulting comparison is exactly the corresponding one on
uniform odd inputs in $(0,2^d3^b]$ with observation
$(T^d x\bmod 3^{l+b},l,j)$ and weights multiplied by
$K_z(n-d,k-l)$. Indeed each word and trit label occurs once
there. This factor is $O(n^{-1/2})$ everywhere and has mean
$\asymp_C n^{-1/2}$ by (8). It depends only on a preserved
coordinate. Thus it suffices for the zero limit to prove
vanishing distance in this last experiment without the weights.

Condition there on the first $a$ bits and the trit label.
At time $a$ the states occupy one class modulo $q'=3^{j+b}$
in an interval of length $X=2^{d-a}q'$ shifted from $(0,X]$
by $F$ for that prefix. The affine formula gives $0\le F\le3^j$
by summing the contributions $2^i3^{j-1-J_i}/2^a$ at odd
positions $i<a$. Removing the shift costs $O(2^{-(d-a)})$.
In the low-width range of (4), $d-a\gg d$ and with probability
tending to one $j=a/2+o(d)$. Then
$$
 \gamma(d-a)-\log q'=\gamma d-L-\theta(j-a/2)
                         \ge\epsilon d/2 .
$$
Thus $q'\le\sqrt X$, $\log X\asymp d$, and $d-a$ exceeds
$(\log q')/\gamma$ by a fixed multiple of $\log X$. Apply
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794 (1)]]
with prime set $\{3\}$ and exponent $1/2$. The continuation
count and endpoint have the unrestricted law up to $o(1)$
in variation. Add $j$ to the count, then reduce the endpoint
as above. This common approximating law depends only on $j$.
The labels were uniform conditional on $j$ in the unweighted
experiment. The triangle inequality, comparing both laws to
this conditionally independent law, proves the zero limit.

Above the threshold, return to the original law. With probability
tending to one $|l-d/2|,|j-a/2|\le d^{2/3}$ and $F_w\le2^{d^{2/3}}$
by domination and the square-root moment. At fixed $U,l,j$ the
sources meeting these bounds lie in an interval of length at most
$2^{\gamma d+O(d^{2/3})}$. Their labels give a joint event of
probability tending to one. Replacement is uniform on
$3^b\binom{a-1}{j-1}=2^{L-o(d)}$ possibilities at such counts,
by Stirling when $a\ge d^{3/4}$ and the trivial bound otherwise.
Its probability of this event tends to zero, proving (4).

## 6. Simultaneous positive lifts

With probability tending to one $l=d/2+O(d^{2/3})$. Also
$3\nmid U$ since the first bit is one and further steps
preserve this property. Apply the construction of section 2
locally, with terminal $U$, duration $d$ and count $l$.
Take a prefix length $D=\lfloor\delta' d\rfloor$ for a small
absolute $0<\delta'<\delta$. Extend each requested binary
word to length $D$ with $l-\lfloor(d-D)/2\rfloor$ ones.
This number is $D/2+o(d)$, so every word of length
$a\le\eta d$ permits such an extension when $\eta<\delta'/4$.

The remaining row is central and both log sizes $d-\theta l$
and $d-D-\theta\lfloor(d-D)/2\rfloor$ exceed $\gamma d/2$.
Thus (8) at this shorter cut gives mass
$\gg 2^{-D}3^{-b}/\sqrt d$ for the extension and any requested
trits. Each source has local weight $U/x\ll2^{-d+\theta l}$.
Their number is therefore at least a constant times
$2^{d-\theta l-D}3^{-b}/\sqrt d$, exceeding $2^{\eta d}$
for sufficiently small $\delta'$ and then $\eta$. All local
strict inequalities concatenate with the given suffix since
$U>2^{\sigma(n-d)}z$. The construction works for every label
on the same event in $U,l$ and permits the label to set $j$.
