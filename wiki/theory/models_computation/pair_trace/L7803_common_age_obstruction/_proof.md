---
name: theory/models_computation/pair_trace/L7803_common_age_obstruction/_proof
desc: "Proof of L7803: No common nonincreasing age discount tending to zero supplies a global inverse-square first-hit Bellman potential."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7803_common_age_obstruction/_proof

***

## The only-even predecessor forces rapid age decay

Use the first-hit notation and source domination of
[[theory/models_computation/pair_trace/L7800_first_hit_potential/_index|L7800]].
Write \(f_q=x^{-2}\sum h_x(y)^2q(\tau_x(y))\).
For \(k\ge2\), the actual source \(y_k=2^k-1\) makes \(k\)
successive odd steps to \(x_k=3^k-1\), with clock \((3/2)^k\).
Its path is strictly increasing and so these hits are first hits.
The next endpoint \(z_k=x_k/2\) is \(1\pmod3\) and has only
the predecessor \(x_k\). Also \(y_k\ne z_k\).

Every source except \(z_k\) that hits either endpoint first hits
\(z_k\) exactly one step after its first hit of \(x_k\). Its
normalized squared clock is unchanged across this even step, and its
contribution to \(f_q(x_k)-f_q(z_k)\) is nonnegative. The source
\(z_k\) itself contributes at least \(-1/z_k^2\), whether or not
there is an unknown cycle containing these points. Thus even-edge Bellman,
which forces \(f_q(z_k)\ge f_q(x_k)\), would imply

\[
\Delta q(k):=q(k)-q(k+1)\le4(4/9)^k.                       \tag{1}
\]

Summing to infinity, and using \(q(t)\le1\) for \(t=0,1\), gives
\(q(t)\le(36/5)(4/9)^t\) for every \(t\ge0\).

## That decay makes the inverse kernel too small

The squared-clock inverse transfer discounted by \((4/9)^m\) is

\[
(Hv)(x)=\tfrac19v(2x)+\mathbf1_{x=2\ (3)}v((2x-1)/3).
\]

For \(w(x)=\sqrt{x}\),
\(Hw\le\kappa w\) with
\(\kappa=\sqrt2/9+\sqrt{2/3}<1\). Since \(1\le w\),
positivity yields \(\sum_{m\ge0}H^m1\le\sqrt{x}/(1-\kappa)\).
The first-hit sum is a sub-sum of this all-depth sum. Therefore

\[
F_q(x):=\sum h_x(y)^2q(\tau_x(y))\le A\sqrt{x},\qquad
A=\frac{36}{5(1-\kappa)}\le\frac{8100}{29}.                \tag{2}
\]

The rational upper bound follows from
\(\sqrt2<1415/1000\) and \(\sqrt{2/3}<817/1000\), checked by
squaring, which give \(\kappa<1096/1125\).
Thus \(\Phi(x)\ge A^{-\theta}x^{3\theta/2}\), while the
self-source gives \(\Phi(y)\le y^{2\theta}\).

Along the actual all-odd prefix,
\(L_k(y_k)=2^k(1-3^{-k})\) and \(L_k(y_k)/y_k\le2\).
Multiplying the assumed Bellman inequalities would give
\(\Phi(x_k)\le4\Phi(y_k)\), hence

\[
\frac{x_k^{3/2}}{y_k^2}\le A4^{1/\theta}.
\]

The left side grows as \((\sqrt{27}/4)^k\), which is unbounded
because \(27>16\). This contradiction proves the declared-class
theorem. The proof does not rely on hypothetical divergence.

## A single complete-kernel counterexample

For \(q(t)=1/(1+t)\), source 27 first hits 4616 at age 45 with
\(c=3^{33}/2^{45}\). Its next endpoint 2308 has only the even
predecessor 4616. The exact comparison \(c^2/(46\cdot47)>4\) gives

\[
f_q(4616)-f_q(2308)
 \ge\frac{c^2/(46\cdot47)-4}{4616^2}>0.
\]

All omitted source differences have the favorable sign for this lower
bound except the already paid new self-source. Source 82, with age 45
and clock \(c/3\), only strengthens the failure. This is not a
counterexample to a truncated approximation; it is a counterexample for
the infinite first-hit function.
