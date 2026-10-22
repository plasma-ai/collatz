---
name: theory/g0_cycles/L865_exact_repeated_word_exits/_proof
desc: Affine-coordinate proof of maximal word repetitions and the exact binary depth at a run-type switch.
tags: []
sources: []
created: 2026-10-21T04:42:46Z
updated: 2026-10-21T04:42:46Z
---

# theory/g0_cycles/L865_exact_repeated_word_exits/_proof

## Endpoint integrality remembers every branch

Use the formal maps $f_0(t)=t/2$ and $f_1(t)=(3t+1)/2$ on rationals.
Starting from an integer, the first use of a branch inconsistent with its
parity produces a rational of valuation $-1$ at 2. Thereafter either branch
reduces that valuation by one: adding 1 to a rational of negative valuation
cannot cancel its odd numerator. Thus an integral formal endpoint forces
every preceding branch to have been the actual integer branch.

For a word $w$ of length $a$ with $k$ ones, composition gives

$$
F_w(t)=\frac{pt+c}{q},\qquad p=3^k,\quad q=2^a.
$$

Because the word begins with 1, $c$ is odd: the first step gives $c=1$,
and later odd steps replace it by $3c+2^j$ with $j\geq1$. Also $c>0$.
The number $d=p-q$ is odd and nonzero. The affine coordinate

$$
N_w(t)=dt+c
$$

satisfies $N_w(F_w(t))=(p/q)N_w(t)$, hence

$$
N_w(F_w^r(x))=\frac{p^r}{q^r}N_w(x).                 \tag{1}
$$

The formal iterate has a denominator dividing $q^r$. It is an odd integer
exactly when its coordinate in (1) has valuation at least 1. Indeed,
$d$ and $c$ are odd, so $(N-c)/d$ is odd in the 2-adic sense exactly when
$N$ is even; a rational with a power-of-two denominator that is 2-adically
integral is an ordinary integer. Consequently the exact condition is

$$
\nu_2(N_w(x))\geq ar+1.                            \tag{2}
$$

Endpoint integrality then forces the actual word $w^r$. Conversely, an
actual copy with odd endpoint satisfies (2). An odd initial $x$ has even
$N_w(x)$, so the maximal number of copies, possibly zero, is

$$
r_{\max}=\left\lfloor\frac{\nu_2(N_w(x))-1}{a}\right\rfloor.
$$

Subtracting $ar_{\max}$ leaves a valuation in $\{1,\ldots,a\}$.
The extra 1 in (2) is essential: an integral even endpoint need not mark
the end of an exact even run.

If $N_w(x)=0$, the formal endpoint is $x$ for every number of copies.
The integrality argument makes every copy actual. This proves the stated
zero exception. If $x>0$ and $p>q$, then $(p-q)x+c>0$, so that exception
cannot occur for an expanding word.

For positive $x$, there is also a useful size restriction on nonzero
coordinates. The constant $c$ is at most $3^a-2^a$, the constant of the
all-ones word of length $a$: starting from 0, replacing any formal even
branch by an odd branch increases the nonnegative formal endpoint. Also
$|p-q|<3^a$. Thus

$$
|N_w(x)|<3^a(x+1).
$$

If $r$ copies have an odd endpoint and $N_w(x)\ne0$, (2) gives
$|N_w(x)|\geq2^{ar+1}$, proving the stated strict inequality. In
particular, a double copy at length satisfying
$2^{2a+1}\geq3^a(x+1)$ forces the zero-coordinate case. The conclusion
is actual periodicity, not an exclusion of a positive period.

## Exact run types and their switch

For $\sigma=(k,e)$, the word is $1^k0^e$ and

$$
p_\sigma=3^k,\quad q_\sigma=2^{k+e},\quad
c_\sigma=3^k-2^k,\quad d_\sigma=p_\sigma-q_\sigma.
$$

An actual word with an odd endpoint has exact odd and even run lengths.
Thus the preceding formula is also the maximal number of consecutive
occurrences of this run type. Write

$$
N_\sigma(x)=2^{ar+s}u,\qquad u\text{ odd},\quad1\leq s\leq a,
\qquad a=k+e.
$$

At the maximal exit $y$,

$$
N_\sigma(y)=3^{kr}2^s u,\qquad
y=\frac{3^{kr}2^s u-c_\sigma}{d_\sigma}.             \tag{3}
$$

No reduction of $u$ to a fixed residue class is made in (3). For another
type $\tau=(l,f)$, direct elimination of $y$ gives

$$
d_\sigma N_\tau(y)=d_\tau N_\sigma(y)+D_{\sigma\tau},\qquad
D_{\sigma\tau}=d_\sigma c_\tau-d_\tau c_\sigma.       \tag{4}
$$

To evaluate its binary depth, consider the rational fixed points
$z_\sigma=-c_\sigma/d_\sigma$. Their denominators are odd and

$$
z_\sigma+1=\frac{2^k(1-2^e)}{d_\sigma},\qquad
\nu_2(z_\sigma+1)=k.
$$

If $k\ne l$, subtraction therefore has valuation $\min(k,l)$.
Multiplication by the odd denominators identifies this with
$\nu_2(D_{\sigma\tau})$. If $k=l$ and $e\ne f$, then

$$
D_{\sigma\tau}=(3^k-2^k)\,2^k(2^f-2^e),
$$

so its valuation is $k+\min(e,f)$. In particular $D$ never vanishes
for distinct raw types, and its valuation is at most both $k+e$ and $l+f$.

If the next coordinate $N_\tau(y)$ is zero, (4) gives
$d_\tau N_\sigma(y)=-D_{\sigma\tau}$ directly, and (5) below follows.
Otherwise, at an actual switch $y$ begins a complete $\tau$ run, so
$\nu_2(N_\tau(y))\geq l+f+1$. In (4) this exceeds
$\nu_2(D_{\sigma\tau})$, and both $d$ factors are odd. Therefore

$$
\nu_2(N_\sigma(y))=\nu_2(D_{\sigma\tau}).            \tag{5}
$$

Equation (5) is necessary, not sufficient, for a proposed switch. The
complete next-type guard is the valuation of the full sum in (4), including
$u$ from (3). Cancellation in that sum can create arbitrarily high new
precision.
