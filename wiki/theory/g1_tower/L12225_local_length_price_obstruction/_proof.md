---
name: theory/g1_tower/L12225_local_length_price_obstruction/_proof
desc: "An explicit family of positive integer exits leaves an exponential endpoint factor after the best adaptive local norm reduction."
created: 2026-10-29T09:29:01Z
updated: 2026-10-29T09:29:01Z
---

# theory/g1_tower/L12225_local_length_price_obstruction/_proof

For even $r\ge2$, set

\[
l=36\left\lfloor\frac{2^{r/2}}{36}\right\rfloor+13,
\qquad m=\frac{16l-1}{3},\qquad a=2^r.
\]

Then $l\equiv13\pmod{36}$, so $l,m$ are positive odd integers,
$m\equiv0\pmod3$, $3m+1=16l$, and $27l-1\equiv2\pmod4$.
The hypotheses of [[theory/g1_tower/L12224_coupled_reset_images/_index|L12224]]
hold with $p=3,h=1$. Moreover
$C=a(2m-1)+1\equiv0\pmod3$; the preceding positive integer
$2C/3-1$ is odd and maps to $x_0=C-1$. Thus this is an actual exit,
not merely a formal or rational source.

Here $L=r+6$, $W=r+6$, and the candidate norm is $64al=2^Wl$.
Conditions (B) of L12224 hold for all sufficiently large even $r$:
$l=\Theta(2^{r/2})$, $m=\Theta(l)$, $C=\Theta(al)$, so
$C^2/(64al)\to\infty$, while

\[
\frac{16a}{64l(3+5/(2m-1))}\longrightarrow\infty.
\]

Hence the exact minimum is $\mu_C=2^Wl$, and
$\log_2(\mu_C/2^W)=r/2+O(1)$. This exceeds
$K\log_2(r+7)$ for every fixed $K$ eventually. It disproves precisely
the asserted polynomial bound. Varying $r$ here varies the integer source;
the construction does not assert anything about a cofinal sequence on one
H1 orbit.
