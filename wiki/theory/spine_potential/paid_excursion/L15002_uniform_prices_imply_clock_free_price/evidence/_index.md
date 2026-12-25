---
name: theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/evidence
desc: |
  Exact exponents, and the steps of the argument on orbits with
  constants measured on each orbit.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/evidence

[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_index|..]]

[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/evidence/main.py
nice -n 19 uv run --no-sync python wiki/theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/evidence/main.py --quick
~~~

The full run takes a few seconds. The option `--quick` uses smaller
ranges. All comparisons use integers and fractions. The program needs
the standard library and the repository checker.

## What is checked

* **Exponents.** The value $1-\eta<19/20$ from the rational lower
  value $306/485$ of $\log_3 2$, the exponents in the table of the
  card, the length exponent $1520/21$, the bounds $6.28$ and $6.29$
  for $\ln(3/2)/\ln(16/15)$ and the size $10^{1000}$.
* **Steps of (a).** For every start $m\le30000$ the program follows
  the live prefix. It checks the alignment factor $27/8$, which
  $m=7$ attains at $u=3$, and compares the carry with $Q$. For
  $m\le2000$ it checks the product formula.
* **Bounds of (a).** On each live prefix it measures the least
  constants for which the price, the carry bound and the occupation
  bound for its initial segments hold. It compares both conclusions
  of (a) with these constants at three choices of $(\theta,\beta)$
  for which the comparison is rational. It also confirms that three
  changed formulas fail in the range, one without the power of the
  source, one without the factor $27/8$ and one with $1/e$ replaced
  by one.
* **Laps.** For $T$ itself a live repeat needs a cycle other than
  $1,2$. The program therefore tests the removal of laps on twelve
  maps with $3x+d$, $d>1$, at starts through $2000$, where live
  repeats occur. The lap $5,7,10$ for $d=-1$ expands.
* **L8995.** The comparison of its right side with a power of $m+1$
  is checked as an inequality of fortieth powers for $m\le50000$.
* **Rank.** For $z\le30000$ the program computes $D(z)$ from every
  edge that ends at $z$, all of which start below $z$. It checks the
  coefficient bound of L9003 and the inequality before (6) in the
  proof, with measured constants.

## What is not checked

The hypotheses of (b) and (e) are open, and the constant in (d) is
ineffective. No check reaches those clauses as a whole. The occupation
bounds of L14150 and L14393 are used as stated and are not tested.
The measured constants are far smaller than $Q$ and ten, so the finite
checks test the algebra and not the size of the constants.
