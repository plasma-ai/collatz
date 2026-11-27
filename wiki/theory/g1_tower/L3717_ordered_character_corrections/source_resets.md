---
name: theory/g1_tower/L3717_ordered_character_corrections/source_resets
desc: Exact ordinary-source reset polynomials, signed correlations, and a logarithmic limit on the saving of zero-time corrections alone.
tags: []
sources: []
created: 2026-10-27T13:06:00Z
updated: 2026-10-27T13:25:50Z
---

# theory/g1_tower/L3717_ordered_character_corrections/source_resets

These are author-recorded deductions. Let \(a\geq3\) be odd,
\(c\in\{-1,1\}\), and \(x_t\) the orbit of one positive ordinary
integer under \(T(x)=x/2\) for even \(x\) and \((ax+c)/2\) for odd
\(x\). Put \(y_t=(a-2)x_t+c\), and assume all marked states are
positive. The signed fixed state with \(y=0\) is bounded and can be
handled directly instead of marked by a multiplicative character.

Write \(B_N=\sum_{t<N}s^t\chi(y_t)\),
\(\rho=\chi(a/2)\), \(q=1-s\rho\). Odd steps give
\(y_{t+1}=ay_t/2\); even steps give \(y_{t+1}=(y_t+c)/2\). Hence

$$
qB_N=\chi(y_0)
+\sum_{\substack{1\leq t<N\\x_{t-1}\ {
m even}}}
s^t\bigl(\chi(y_t)-\rho\chi(y_{t-1})\bigr)
-s^N\rho\chi(y_{N-1}).                             \tag{1}
$$

Every terminal row is present. In particular

$$
\|q\|_2^2+\|qB_N\|_2^2=4+2m,\qquad
m=\#\{0\leq t<N-1:x_t\ {
m even}\}.             \tag{2}
$$

One must not count the last source step in (2) while retaining the terminal
convention (1). Let \(C_B(p,r)\) be the coefficient of
\(s^p\chi(r)\) in \(|B_N|^2\), with all signed lags included. Then

$$
C_{qB}(p,r)=2C_B(p,r)-C_B(p-1,r/(a/2))-C_B(p+1,r(a/2)). \tag{3}
$$

Thus a count at one lag is not a signed reset correlation. For example
the source \(97\), cut \(12\), has counts \(3,1,5\) at the three
terms in (3) for \((p,r)=(3,8/21)\); its signed coefficient is zero.
The source contains two equal mixed-block ratios, from
\(146\to73\to110\to55\) and \(125\to188\to94\to47\).
Their equality is not the translation of one all-odd chain and gives no
net gain at this coefficient.

## The complete zero-time weight

Suppose the prefix states are distinct and every even row used in (1)
has \(y,y+c>0\). Its two character labels have ratio
\(r_x=ay/(y+c)>1\). These ratios are distinct, since \(c\ne0\)
and \(y\) determines \(x\). Therefore the time average of the full
weight is exactly

$$
\lambda=e-\sum_{x\ {
m even}}
\bigl(\chi(r_x)+\chi(r_x^{-1})\bigr),\qquad
e=4+2m,\quad \lambda\geq4,\quad
\int(\lambda-e)^2=2m.                              \tag{4}
$$

The four constant units include the seed, initial and terminal rows.
No resetting row has been removed to obtain this positive lower bound.

For a parameter-only correction \(h=r(U)q\) satisfying
\(\int\log|r|^2\geq0\), Jensen gives
\(E(h)=\int\lambda|r|^2\geq\exp\int\log\lambda\).
For \(m>0\), define

$$
\alpha=4/e,\qquad
\kappa=\frac{\alpha-1-\log\alpha}{(1-\alpha)^2}.
$$

The identity

$$
\frac{z-1-\log z}{(z-1)^2}
=\int_0^1\frac{t}{1+t(z-1)}\,dt
$$

shows that the left side decreases in \(z>0\), with its continuous
value at \(z=1\). Apply it to \(z=\lambda/e\geq\alpha\), then
integrate using (4). The result is

$$
E(h)\geq e\exp(-2m\kappa/e^2)
\geq e-(2m/e)\kappa=e-O(\log(m+2)).                 \tag{5}
$$

For \(m=0\), the bound is simply \(E(h)\geq e=4\).
This obstructs a large saving by parameter-only corrections in this
declared class. Coupled time and parameter corrections are outside it.
It also does not refute a source-dependent constant bound on the future
cuts of one eventually periodic source.

## Controls and remaining source input

The signed cycle \(5,7,10\) admits \(q=1-s^3\) with complete
energy at most \(8\) at every cut; the quinary cycle starting at \(13\)
has period seven and bound \(16\) from \(1-s^7\). These statements
include cuts shorter than the period. For a periodic graph of period
\(p\), the product consists of at most two copies of a period, so its
squared norm is at most \(2p\), and the seed contributes two.

The reset identities retain \(a\) and the toll sign. Neither (1)--(5)
nor the general ordered-cone construction extracts a gain specific to
positive ternary H1 sources. Such a source would have to force a cofinal
bound on the complete signed deficit in the [construction](_proof.md).
The ordinary integer source is essential to that open statement; changing
finite realizers, rational cycles or two-adic words does not supply it.
