---
name: theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/evidence
desc: |
  Exact checks of the steps in the proof that the clock-free price
  L9002 holds at every time and is the floor at c_0 and an excursion
  bound: the cycle reduction, the split at the last minimum, the bound
  of L3924 at the split, the shifted inequality, the constants, and the
  constant transfers on every start up to 20000. The four statements
  are open, so no instance of them is tested.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/evidence

[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|..]]

[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/evidence/main.py
uv run --no-sync python wiki/theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/evidence/main.py --quick
~~~

The full run takes a few seconds and the quick run about one. Both
use the standard library and the repository checker, with exact
arithmetic: Python integers and `fractions.Fraction`. The full run
takes every start $n\le20000$, the quick run every start $n\le1000$,
and each takes every time up to the first repeat of the orbit plus two
laps of the cycle reached.

**What is checked.** Step and display numbers refer to the
[proof](../_proof.md).

- $465<K<466$ and $10^{67}<C_1<10^{68}$ of Section 5, by exact powers
  of rationals and by rational bounds for $\ln10$.
- The cycle reduction of Step 1: the lap factor $3^h/2^p$ is below 1,
  with the product identity of (F3), and $x_t=x_{t'}$,
  $\lambda_t\le\lambda_{t'}$. The two laps past the first repeat are
  computed by applying $T$ at each step, not copied from the first
  lap, so the equality $x_t=x_{t'}$ is a test of the periodicity.
- The split of Step 2: $\lambda_s\le1$ at the last minimum; $t'-s$ is
  a live time of $x_s$, with the first dip computed from $x_s$'s own
  orbit; and $O_{t'}(n)=O_s(n)+O_{t'-s}(x_s)$.
- The bound of L3924 at every time before the first repeat, in the
  sharper form $n\lambda_t\le x_t\le\tfrac43n\lambda_t$ that holds on
  these starts, and the shifted inequality (2) at every time.
- The bit-length facts (6) for $n\le2^{20}$.
- The constant transfers of (b) on the data, at $A=1$ and $A=2$, with
  $\tfrac43$ in place of $C_1$: the largest live-time ratio over every
  orbit term bounds the all-time ratio; the floor holds with
  $B=\max(\log_2C',A)/\alpha$; the orbit bound holds at exponent
  $A+1$; and the all-time ratio at exponent $\gamma-1$ is at most the
  orbit ratio at exponent $\gamma$ for $\gamma=2,3$. A control checks
  that the orbit bound with that constant fails at exponent $A$, so
  with this constant the exponent $A$ does not suffice on the data.
- The transfer from (iii) to (ii) at $\alpha B=1$ and $\alpha B=2$,
  where the constant $9^B$ is $4$ and $16$: the bound
  $2^{\alpha B(1+b(n))}\le9^B(n+1)^{\alpha B}$ at every start. At
  $\alpha B=2$ the floor itself holds on the data, and so does the
  price $\lambda_t(n)\le16(n+1)^2$ that it gives. A control checks that
  the first bound fails with $2^{\alpha B}$ in place of $9^B$.
- Witness pins: the largest $\lambda_t(n)/(n+1)$ is
  $3^{33}/(2^{45}\cdot28)$, at $n=27$, $t=45$; the largest
  $\lambda_u(m)/(m+1)$ over the live times of every orbit term is the
  same number, reached only at $m=27$, $u=45$; and the ratio
  $x_t/(n\lambda_t)$ reaches $\tfrac43$ at $n=1$, $t=1$.

**What is not checked.** Statements (i) to (iv) are open and
universal, so no instance of the claim is tested; the checks test
steps of the proof. The step from (ii) to (i) restricts the times and
has nothing to test. L3924 itself is not checked: its constant $C_1$ is
too large for a finite check to test, and the sharper ratio $\tfrac43$
holds on these starts only. The initial sample stops at 20000.
For the live-time tests every site reached from that sample
also serves as a start, including sites above 20000. All these
orbits enter the cycle $\{1,2\}$. The proof treats general cycles.
