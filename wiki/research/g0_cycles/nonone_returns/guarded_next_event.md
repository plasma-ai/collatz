---
name: research/g0_cycles/nonone_returns/guarded_next_event
desc: "The next literal non-one event after the guarded unbounded-carry family, including two symbolic residue classes, internal source cuts and finite positive completions."
tags: []
sources: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:00:00Z
---

# research/g0_cycles/nonone_returns/guarded_next_event

***

The [[theory/g0_cycles/L2935_unbounded_ordinary_carry/_index|ordinary carry family]]
has label prefix $P=022102$ followed by $0^{2r}2^r$, guarded by
$2^{6r+10}0$. After the next source label two and its literal target
word `1113`, the actual boundary state is

$$Y=pw+b,\quad h=3+6r,\quad p=14\,2^h,\quad
b=-\frac{1+7D_{r+1}}4,\quad D_n=5(81^n-64^n)/17.$$

All residues below come from that one ordinary source cylinder. By the
[[research/g0_cycles/nonone_returns/return_calculus|exact induced event formula]],

$$\ell=v_2(Y+1),\quad
e=1+v_2\left(\frac{3^\ell(Y+1)}{2^\ell}-1\right),\quad
a_t=\ell-1+e.$$

The next complete event is $1^{\ell-1},e$, with domain

$$Y+1\equiv2^\ell3^{-\ell}(1+2^{e-1})\pmod {2^{\ell+e}}.$$

Follow the actual next $\ell$ source odd steps, including an internal
cut, and write $2^{A_s}w'=3^\ell w+D_s$. The updated chart is

$$h'=h+A_s-a_t,\quad p'=p2^{A_s-a_t},\quad
b'=\frac{3^\ell(b+1)-2^\ell-pD_s}{2^{a_t}}.$$

The odd counts are aligned, so this chart's ternary debt is zero;
this is different from a synchronous T-time discrepancy. The intercept
must be retained.

For $r\equiv1\pmod4$, $D_{r+1}\equiv21\pmod{64}$ and
$Y+1\equiv12\pmod{16}$, giving $(\ell,e)=(2,2)$, event `12`.
For $r\equiv3\pmod8$, $D_{r+1}\equiv117\pmod{128}$ and
$Y+1\equiv20\pmod{32}$, giving $(\ell,e)=(2,3)$, event `13`.
These congruences follow by powering $81$ modulo the stated moduli;
$64^{r+1}$ vanishes there and $v_2(p)\ge10$ makes the integral source
term irrelevant to those residues.

| Next source label | Actual cut | $A_s$ | $D_s$ | $h'$ for `12` | $h'$ for `13` |
|---|---|---:|---:|---:|---:|
| $0$ | `22`, full block | $4$ | $0$ | $h+1$ | $h$ |
| $1$ | `12`, inside the block | $3$ | $1/3$ | $h$ | $h-1$ |
| $2$ | `11`, inside the block | $2$ | $5/9$ | $h-1$ | $h-2$ |

Some branches repay dyadic phase locally, but none of these formulas
closes the complete return. At $r=2$ the event is `1114`. The apparent
valuation rule $\ell=2+v_2(r+2)$ fails at $r=254$, where $\ell=11$
instead of ten. The evidence replays all $27$ three-label continuations
for $1\le r\le16$: $432$ complete ordinary-cylinder checks, including
actual exponents, residue domain, internal cut and full intercept.

## Closed rational tests and their scope

The guarded prefix including the further two block has counts
$(32r+65,50r+101)$ and $3^K>2^A$, so it is not a positive closed
rational source. The bare label word $P0^{2r}2^{r+1}$ has counts
$(8r+23,14r+37)$ and is positive, but outside the seven residual.
The literal $14w+1$ entry gives these complete rational returns:

| $r$ | Transient T-steps | Primitive target counts | Source / target rank |
|---:|---:|---|---|
| $1$ | $2313$ | $(31,51)$ | $(20,20)/(20,12)$ |
| $2$ | $674$ | $(39,65)$ | $(26,26)/(26,12)$ |
| $3$ | $5565$ | $(47,79)$ | $(32,32)/(32,20)$ |

Their clocks are bounded after their exact returns. Sub-unit values
have only the nonintegrality meaning stated in the
[[research/g0_cycles/nonone_returns/clock_consumers|clock-consumer analysis]].

For $r=1,2,3$, append respectively $5,3,1$ one labels to the guarded
prefix, followed by the least zero tail making the conductor positive:
$2,4,5$ zero labels. These positive residual completions have counts
$(116,184),(146,232),(174,276)$. The entries $14w+1$, $34w+3$ and
$(17w+13556)/2187$ each have no repeated value in their first $20000$
T-steps. This is explicitly a finite nonreturn test. It proves neither
drift nor an all-length obstruction. The retained checker reconstructs
the words and exact orbits, without a cached success record.
