---
name: theory/models_computation/L9544_local_record_potential_obstruction/_proof
desc: "Binary valuation resets and long down-then-up excursions refute local logarithmic payment for either valuation sign."
tags: []
sources: []
created: 2026-10-28T05:32:03Z
updated: 2026-10-28T05:32:03Z
---

# theory/models_computation/L9544_local_record_potential_obstruction/_proof

Author-recorded proof. Let $|H(n)|\le M$.

If $a>0$, take any odd positive exponent $e$ and put
$y=2^e$, $r=(2^{e+1}-1)/3$. These are integers, $r$ is odd,
$T(r)=y>r$, and this is a one-step first record. Moreover

$$\frac{y+1}{r+1}=\frac32,\quad v_2(r)=0,\quad v_2(y)=e.$$

Thus $F(y)-F(r)\le C\log_2(3/2)-ae+2M\to-\infty$.

Suppose instead $a\le0$. Take odd integers $h\to\infty$, set
$m=\lfloor h\log_2(3)\rfloor$, $e=m-h$ and
$r=2^e(2^h-1)$. The orbit first makes $e$ even steps to $2^h-1$,
then $h$ odd steps to $3^h-1$. The last value exceeds $r$, since
$2^m<3^h$ and
$r=2^m-2^e<3^h-1$. Let $y$ be the first value above $r$ along this
path. Its time $\ell$ satisfies $e<\ell\le e+h$, so $\ell\to\infty$.
Every odd-run value before the last is odd; the last has binary valuation
one because $h$ is odd and $3^h-1\equiv2\pmod4$.
Therefore $v_2(y)\le1$ while $v_2(r)=e$.

The predecessor of $y$ is at most $r$, so
$(y+1)/(r+1)\le3/2$. For all sufficiently large $h$, $e\ge1$, and

$$F(y)-F(r)
\le C\log_2(3/2)-a\bigl(v_2(y)-e\bigr)+2M
\le C\log_2(3/2)+2M.$$

This bounded quantity cannot pay $\ell\to\infty$.

## What the obstruction leaves open

A long excursion need not destroy a proposed global depth bound if its
source had sufficient unused depth allowance. The failed local-potential
family supplies no bound on that
inherited slack and does not refute $D(y)=O(\log y)$ or the stipulated
charge only at divergent endpoints.

All counterexamples are literal first-record excursions of positive
integers. They require neither arbitrary parity words nor a varying CRT
lift. Known cycles in the control maps are retained; no cycle is invoked
as a strict-record counterexample.
