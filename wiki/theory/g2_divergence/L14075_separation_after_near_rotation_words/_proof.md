---
name: theory/g2_divergence/L14075_separation_after_near_rotation_words/_proof
desc: |
  Match two shifted pairs of words. Compare the corresponding
  scaled differences at three dates.
tags: []
sources: []
created: 2026-12-17T19:59:00Z
updated: 2026-12-17T19:59:00Z
---

# theory/g2_divergence/L14075_separation_after_near_rotation_words/_proof

***

We prove the [[theory/g2_divergence/L14075_separation_after_near_rotation_words/_index|separation and transition estimates]].

## An aligned comparison

Keep the notation of the statement. Consider two paths $X,Y$
through $n=m+q$ where
$$
        2K-b-2\le m\le2K,\qquad 0\le q\le b .
$$
Assume the range condition (1) separately through $m$.
Suppose $|X_n-Y_n|\le M$. We will prove $X_1=Y_1$.

Let $A_i,B_i$ count the remaining odd inputs through departure
$n-1$, respectively. Put
$$
 j_i=A_i-B_i,\qquad D_i=3^{-j_i}Y_i-X_i,\qquad
 \Delta_i=3^{(j_i)_+}D_i .
$$
These $\Delta_i$ are integers. For $i\le m$, $|j_i|\le q+2$
since the two counts from $i$ to $m$ differ by at most $2+2/K$.
Write
$$
     2^{n-i}X_n/3^{A_i}=X_i+C_X
$$
and similarly for $Y$. With $J_t$ counting odds locally from $i$,
$C_X$ is the sum of $2^t/3^{J_{t+1}}$ over local odd dates
$0\le t<n-i$. By (1), $J_{t+1}\ge a\min(t,m-i)-1-1/K$.
Thus every term and the multiplier $2^{n-i}/3^{A_i}$ are at
most $4\cdot2^q$. Consequently
$$
\begin{aligned}
 \Delta_i&=3^{(j_i)_+}\frac{2^{n-i}}{3^{A_i}}(Y_n-X_n)
        +3^{(j_i)_+}C_X-3^{(-j_i)_+}C_Y,\\
 |\Delta_i|&\le36(n+M)6^q<2^{L-1},
      \qquad L=\lfloor K/20\rfloor .
\end{aligned}
$$
Indeed $6^q\le M^3$, $2^{L-1}\ge M^5/4$ and
$M>576K$ by comparison at 4096 and monotonicity of $M/K$ thereafter.
We used nonnegativity of the corrections.

## Three dates

For $X$ write $J_t^X$ for the odd count from date zero, and put
$$
 u=\max_{0\le t\le m}(J_t^X-ta),\qquad
 r_t=u+ta-J_t^X\in[0,1+1/K].
$$
Use $v,s_t$ for $Y$. Then
$$
           j_t=H+r_t-s_t,\qquad H=j_0+v-u.
$$
Choose $1\le d_\pm<K$ with $p d_\pm\equiv\pm1\bmod K$.
The shifts by $d_\pm a$ on the circle have signed displacements
$\pm1/K+d_\pm(a-p/K)$ of the indicated signs and of magnitude
strictly less than $2/K$.

Choose $0\le i<K-L-b$ such that both $u+(i+t)a$ and $v+(i+t)a$
are farther than $3/K$ from integers for every $0\le t\le L$.
Indeed, replacing $ia$ by $ip/K$ costs less than $1/K$ and
the grid points are distinct. At most nine indices are excluded
per test, with $18(L+1)<K-L-b$.

At the dates $i,i+d_+,i+d_-$ and through the following $L$
steps both residuals must equal the respective fractional parts.
These lie strictly between $1/K$ and $1-1/K$ and the latest
date is at most $2K-b-2$. Both residuals move by the same
signed displacement at each offset, without wrapping.
Hence $j$ agrees at the three starts. Each path also repeats
its own length $L$ word there, by differencing the residuals.

Equal words force equal starting residues modulo $2^L$ by
subtraction of the affine formulas. Thus the three $\Delta$
values are congruent modulo $2^L$, so they are equal by size.
The three $D$ values agree as well.

## Monotonicity

If $|H|\le1/K$, then $j=0$ throughout the chosen unshifted
block including its end, by integrality and the residual bounds.
The two paths have equal words there by differencing $j$.
Thus $\Delta_i=Y_i-X_i$ is divisible by $2^L$, giving equality.

Otherwise $j$ has one weak sign throughout $[0,m]$ by integrality,
since $|r_t-s_t|\le1+1/K$. Use the identity from
[[theory/g2_divergence/L14069_two_paths_along_a_critical_rotation/_index|L14069]].
Put
$$
 h_t=3^{1-r_t},\qquad Z_t=(4D_t+3^{-j_t}-1)/h_t .
$$
For departure bits $e,f$ of $X,Y$ we have $h_{t+1}=3^e h_t/2$,
$j_{t+1}=j_t+f-e$ and $4X_{t+1}+1=3^e(4X_t+2)/2$.
Substitution gives
$$
                      Z_{t+1}-Z_t=(3^{-j_t}-1)/h_t .
$$
Thus $Z$ is monotone. At the three dates the numerator is the
same, while $h_{i+d_+}<h_i<h_{i+d_-}$. Both shifted dates are
later. Hence the numerator must vanish. Monotonicity now gives
$Z_{i+1}=Z_i=0$, so $j_i=D_i=0$.

In both cases the paths meet by $i$. Neither controlled prefix
has $00$, since $2a>6/5>1+1/K$. At a target $2\bmod3$, choosing
its even parent would require another even step immediately
before it since that parent is $1\bmod3$. Thus the odd parent
is forced when there is an earlier step. Other targets have
only an even parent. This recovers equality back to date one
if $i>1$. Equality propagates forward in all cases.

## Different lags and different classes

Take $q\ge q'$ by swapping the paths if necessary. Trim $q-q'$
initial steps of the longer path. Both remaining paths have
controlled prefixes of length $m=2K-q+q'$ since (1) passes to
subintervals. Apply the aligned comparison with $q$ unrestricted
steps at the end. Equal lags give injectivity on $E$.

For rotation histories of length $2K$ ending at $x$ and $T^q x$,
apply this result with lags $q$ and zero. For the ternary version
we have $2K-2<d\le2K$ since $1/a<2$. A defining word may have
more than $\ell$ ones, so use only its last $d-1$ steps. They contain at most $\ell$ ones
since $(d-1)a<\ell$. This suffix lifts to an actual history
at every positive representative. Its affine formula with $J$
ones determines the terminal class modulo $3^J$, which agrees
with that of the full word reduced to this modulus. In reverse,
an even bit doubles the current site. An odd bit at the current
target $y$ gives the positive odd integer $(2y-1)/3$, using
one available trit. Each step retains the congruence needed
for the remaining suffix. Use these $d-1$ steps at both sites.
After alignment the common controlled length $d-1-q$ is at
least $2K-b-2$ because $d>2K-2$.
The comparison therefore forces the actual intervening steps.

## Counting close sites

Omit the first $2K$ dates and every later date whose preceding
$2K$ steps cost more than $1/K$ in total absolute clipping.
At most $2K+2K^2 V$ dates are omitted by counting overlaps.
Every remaining window satisfies (1) since a buffer change is
at most one in absolute value and its error is at most $1/K$.
By separation at lag zero, any two remaining sites are more
than $M$ apart. Each omitted site can therefore be within $M$
of at most two remaining sites. This proves (2).

For the final assertion $V\le2P+O_{x_0}(1)$. Indeed the buffer
identity gives $V=2P+s_N-J_N+aN$ with final buffer $s_N$, and
$$
 J_N-aN=\log_3(x_N/x_0)-\sum_{i<N:x_i\ {\rm odd}}
                                 \log_3(1+1/(3x_i)).
$$
The sum is bounded absolutely for distinct sites. In $[2^t,2^{t+1})$
with $t\ge1$, set aside at most $t$ final dates. Starts with
more than $0.6t$ ones in the next $t$ bits number at most
$((5/2)/(3/2)^{0.6})^t$ by weighting each word by $(3/2)^J$
and using parity lifting. The other starts have distinct images
after $t$ steps, bounded by $3\cdot3^{0.6t}$ by the affine
formula (use $2^{-t}\sum_{i<t}2^i<1$ for the offset after
factoring out $3^J$). Both bases are below two, so weighting
these counts plus $t$ by $2^{-t}$ gives a convergent series.
