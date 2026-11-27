---
name: theory/g0_cycles/L12167_ordinary_sum_missing_difference_controls/_proof
desc: "Exact cycle, half-admission and least-period certificates, with the normalized sign identity."
tags: []
sources: []
created: 2026-10-29T11:35:00Z
updated: 2026-10-29T11:35:00Z
---

# theory/g0_cycles/L12167_ordinary_sum_missing_difference_controls/_proof

***

For a positive exponent word $e$ of length n define

$$
\rho(e)=\sum_{i=0}^{n-1}3^{n-1-i}2^{e_0+\cdots+e_{i-1}}.
$$

Its rational unit cycle starts at $x_0=\rho(e)/(2^{\sum e}-3^n)$.
The [twelve exact words](evidence/assets/words.json) are checked by this
formula, transport, positivity, distinctness of the phases, and exact
valuation of $3d x_i+d$. They give the following complete inventory.

| d | Cycle minima | Half totals (t,a) | Admitted unit half words |
| --- | --- | --- | --- |
| 59 | 181,185,217,149,221 | (3,5) | none |
| 151 | 113 | (5,9) | none |
| 181 | 23,55 | (5,10) | all-two only |
| 283 | 5 | (3,8) | none |
| 337 | 107,91,47 | (4,8) | all-two only |

The $d=283$ row is outside the strict band. The $d=181,337$ rows are
on its upper boundary and cannot be used as no-half-word controls.

For each word of length $2t$ and clock $2a$, form indices cyclically and set

$$
h_i=\sum_{j=0}^{t-1}e_{i+j}-a,\quad
\ell_i=\max(-h_i,0),\quad r_i=\max(h_i,0),\quad H_i=|h_i|,
$$

$$
P_i=2^{\ell_i}x_i,\quad Q_i=2^{r_i}x_{i+t},\quad
S_i=P_i+Q_i,\quad U_i=P_i-Q_i,\quad
\alpha_i=e_i+\ell_i-\ell_{i+1}.
$$

Direct exact arithmetic verifies that H is nonconstant, every S is an
integer, every U has reduced denominator d, and
$\gcd(d,D)=1$ while $d\mid M$, where $D=2^a-3^t$ and $M=2^a+3^t$.
The positive half words are all compositions of a into t positive parts.
Enumerating their cut positions checks every one, with no orbit or
coefficient cutoff. The divisibility test is $D\mid\rho(v)$.
The same admission test applies to forcing d because $\gcd(d,D)=1$.

To establish global least nonfixed period for the changed-forcing cycles,
suppose a positive cycle of shorter period k has minimum $m\ge35d$.
Its product identity gives

$$
2^s=\prod_{i=0}^{k-1}(3+d/x_i)\le(106/35)^k.
$$

Also $2^s>3^k$, so $s\ge s_{\min}=\operatorname{bitlength}(3^k)$.
For every $1\le k\le9$, the exact inequality
$106^k<2^{s_{\min}}35^k$ contradicts the product bound. Hence every
shorter cycle has an odd phase below $35d$. The driver iterates every
such starting value for all lengths below the displayed cycle period.
It finds no return of primitive period greater than one. A first return
of period one is a fixed cycle and is deliberately excluded from the
least-nonfixed comparison. This is a complete finite certificate, not
a bound on orbit growth or an arbitrary stopping-time sample.

Finally, at every strict sign crossing $U_iU_{i+1}<0$, the normalized
coordinates still satisfy

$$
2^{H_i}=1+3|U_i|+2^{\alpha_i}|U_{i+1}|.
$$

Multiplying by d gives the corresponding identity for $dU$ with
left side $d(2^{H_i}-1)$. Changing forcing does not break this rational
identity. It breaks the ordinary U hypothesis. Thus these examples
isolate the missing difference conductor without refuting its conjunction
with ordinary S.
