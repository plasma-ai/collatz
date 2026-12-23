---
name: theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_proof
desc: |
  Control the expected absolute Vandermonde product on
  successive time intervals. At the first count tie compare
  the sites. Before a tie use independent Brownian motions
  stopped on contact for the final interval.
tags: []
sources:
  - "u/lean_assurance_lab, The first counted merger in a family of Collatz trajectories, rStation 372, version 1, C1410"
created: 2026-12-22T21:32:47Z
updated: 2026-12-22T21:32:47Z
---

# theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_proof

***

For [[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_index|L14181]]
the full argument is in `tracks_first_pair` in
`paper/parts/p02_two_starts/several_tracks.tex`.
Here is how the estimates there fit together.

## The product at successive dates

Subtract the least exponent from all exponents and absorb the
common power of three in the Haar variable. The gaps and the
meeting condition do not change. For fixed positive integer $h$
write
$$
 A_t=\mathbb E|\Delta(Y(t))|,\quad R_t=\max_i|Y_i(t)|,\quad
 B_t=\mathbb E[1_{\{\sigma>t\}}(t^{p/2}+t^{-h/2}R_t^{p+h})].
$$
For any $D>0$ and $2^{-h/2}<q<1$, `tracks_product_stability` gives
$$
 \sup_{t\le u\le2t}|A_u-A_t|
      \ll t^{-1/20}B_t+t^{-D},\qquad
 B_{2t}\le q B_t+O(A_t+t^{-D}).
$$
The estimates hold from any sufficiently large scale $t_0$
with $0\le a_i\le C\sqrt{t_0}$ and $|b_i|\le2^{C\sqrt{t_0}}$.
Until a count tie the ordered product is harmonic for independent
Brownian motion. In the discrete drift the mixed derivatives
are paired with parity agreements minus disagreements. At large
gaps these signs cancel on short blocks. At small gaps the
expected number of visits follows by summing absolute distance
increments of a stopped martingale. A late tie makes one final
difference small in second moment. At an earlier tie the pair
estimate makes continued survival unlikely. These facts give the
first inequality. The second uses dilution of the large radii
by $2^{-h/2}$, the small survival probability near a tie and
a lower bound on the product away from all ties.

Iteration gives bounded $B_t$ and
$$
 |L-A_t|\ll t^{-1/20}(A_t+B_t)+t^{-D}.
$$
If $L=0$, absorb the $A_t$ term on the right and substitute in
the second inequality. Given $a>0$, choose $D>a$, $h>2a$ and
$q<2^{-a}$. The new coefficient is below $2^{-a}$ for large
$t$. This gives $B_t\ll t^{-a}$ first by doubling and then by
the intermediate moment bound of the lemma.

## The last interval

Put $t=\lfloor\alpha n\rfloor$, $m=n-t$ for fixed
$0<\alpha<1/2$. Use $h=1$. In `tracks_last_interval` the
normalized terminal expectation equals
$$
 n^{p/2}\mathbb E[1_{\{\sigma>t\}} K_{m/n}(Y(t)^\uparrow/\sqrt m)]+o(1),
$$
where $K_\rho(z)$ integrates $F(\sqrt\rho\,w)$ against the
killed Gaussian determinant on $W$. The martingale comparison
in the paper stops at a tie and the pair bound justifies
discarding paths with a tie but no coalescence. The determinant
follows by exchanging continuations at the first tie.

In its Taylor expansion in $z$, repeated exponents give zero.
The first nonzero term of the determinant is
$\Delta(z)\Delta(w)\prod_i\varphi(w_i)/\prod_{j=0}^{k-1}j!$,
where $\varphi$ is the standard normal density. The integrated
remainder is $O(\|z\|^{p+1})$ since the derivatives of translated
Gaussian densities have bounded first norms. The normalized
error is thus $O((n/m)^{p/2}\sqrt{t/m}\,B_t)$. The surviving
product has expectation $A_t$, because coalescence makes the
product zero. Send $n$ to infinity, then $\alpha$ to zero.

## Positive mass

At scale $t_0=r^2$ it suffices to start with count gaps at
least $r/(\ln r)^3$ under the initial bounds above. Stopping
the product at its first tie gives $A_{t_0}\ge A_0-O(r^{p-1/10})$
by the calculation of the lemma, while $B_{t_0}=O(r^p)$.
The error is smaller than the initial product. A finite prefix
giving this separation has positive probability, which suffices
by nonnegativity. Any list of counts between zero and the length
of the prefix can be realized at that date by choosing suitable
translates and a common zero prefix.

For three given translates make the middle one zero modulo
$2^r$. The outside counts then exceed the middle one by at
least $r/2-O(1)$, since the two nonzero integer intercepts keep
their signs and a step with odd input at most doubles absolute
value. Run $\lfloor r^2/(\ln r)^2\rfloor$ more steps. As shown
in the final part of `tracks_first_pair`, the outer pair has
survival probability at least a constant times $\ln(r)/r$.
Failure of the middle separation or of the intercept bound in
the second half costs $o(\ln(r)/r)$. If the outer gap stays
below $r/(\ln r)^3$ at the starts of successive blocks of a
large constant times $r^2/(\ln r)^6$ steps with the intercept
bound, each block costs at least half the survival probability.
There are order $(\ln r)^4$ blocks. Thus a prefix satisfying
the separation and intercept conditions exists after taking
the least-count site as the new Haar input.

For $k=3$ the two-dimensional integral perpendicular to the
common direction has polar factor $r^3\sin(3\theta)/\sqrt2$
on $0<\theta<\pi/3$. Its Gaussian integral is $1/(2\sqrt\pi)$.
Divide by $0!1!2!$ and sum the resulting tail to get the
moment threshold.
