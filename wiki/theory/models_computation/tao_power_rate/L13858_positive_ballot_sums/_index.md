---
name: theory/models_computation/tao_power_rate/L13858_positive_ballot_sums
desc: |
  Sum the reciprocals of the least positive starts
  of all ballot words at one height. When the height
  grows as o(sqrt(word length)) the limit
  is twice ln(4/3) times the density visiting one.
  Reflecting the starts removes this term. The
  lower bound for full convergence remains open.
tags: []
sources: []
id: L13858
statement: |
  On positive integers use T(2x)=x, T(2x+1)=3x+2.
  Write J_t for the number of odd departures in
  the first t steps, D_t=2J_t-t and rho for the
  natural density reaching one. Put theta=log_2 3,
  gamma=1-theta/2. For integers m>=1, 0<=h<m,
  m=h mod 2, take all 1<=x<=2^m with D_i(x)<=0
  through m and D_m(x)=-h. Sum 1/x over them for
  B_(m,h), restricting to T^m x>2 for B^>2_(m,h).
  Sum 1/(2^m-x) over the full list for R_(m,h).
  Put j=(m-h)/2, K_m(h)=2^(-m)(binom(m,j)-binom(m,j-1))
  and u=h/sqrt(m). Let phi be the standard normal
  density. As m tends to infinity with u bounded,
  both B^>2_(m,h) and R_(m,h) equal
  (ln 2)(m-gamma m-theta h/2)K_m(h)+O(m^(-1/2))
  =2(ln 3)u phi(u)+O(m^(-1/2)). If also h tends
  to infinity then B_(m,h)=2(ln 3)u phi(u)
  +2 ln(4/3) rho erfc(u/sqrt(2))+o(1).
  Let P fix odd x and send even x to (3x+2^(v_2(x)))/4.
  Write H(x) for v_2 of the eventual fixed point,
  S_a=sum_(H(x)=a) 1/x for a>=1 and S_0=0.
  At fixed h the limit of B_(m,h) is S_h+S_(h+1).
  Along any sequence with m=h mod 2, h tending
  to infinity and h=o(sqrt(m)), including
  m=k^4, h=k, limsup B_(m,h)>=2 ln(4/3) iff every
  positive integer reaches one under T.
  [map: shortcut T and decreasing map P]
status: proved
tier: 0
depends_on: [L13856, L13857]
created: 2026-12-14T05:25:53Z
updated: 2026-12-14T05:25:53Z
---

# theory/models_computation/tao_power_rate/L13858_positive_ballot_sums

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_proof|_proof]]: Stop the comparison with a fair walk when the
input interval first becomes small. The final
height fixes the allowance at that time. Estimate
the two sites on the cycle separately by the
reciprocal masses at consecutive powers of two.

***

**The least positive starts of all ballot words at
one height give a test for full convergence.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Let $J_t(x)$ count odd departures in the first $t$
steps and put $D_t(x)=2J_t(x)-t$. Write $\rho$ for
the natural density reaching one. Set
$\theta=\log_2 3$ and $\gamma=1-\theta/2$.

For integers $m\ge1$, $0\le h<m$, $m\equiv h\bmod2$,
put
$$
 \begin{aligned}
 \mathcal B_{m,h}
   &=\{1\le x\le2^m:\max_{0\le i\le m}D_i(x)\le0,\quad
                                      D_m(x)=-h\},\\
 B_{m,h}&=\sum_{x\in\mathcal B_{m,h}}\frac1x,\qquad
 B_{m,h}^{>2}=\sum_{\substack{x\in\mathcal B_{m,h}\\T^m x>2}}\frac1x,\\
 R_{m,h}&=\sum_{x\in\mathcal B_{m,h}}\frac1{2^m-x}.
 \end{aligned}
$$
Write one for an odd departure and zero for an even
departure. Each word with $h$ more zeros than ones and
at least as many zeros as ones in every prefix occurs
once, at its least positive start. The all-zero word
is excluded by $h<m$.

Write $u=h/\sqrt m$, $j=(m-h)/2$ and
$$
 K_m(h)=2^{-m}\left(\binom mj-\binom m{j-1}\right).
$$
Let $\varphi$ be the standard normal density, so
$\operatorname{erfc}(u/\sqrt2)=2\int_u^\infty\varphi(v)\,dv$.
As $m\to\infty$ with $u$ bounded and $h\to\infty$,
$$
 \boxed{B_{m,h}=2\ln(3)\,u\varphi(u)
       +2\ln(4/3)\rho\,\operatorname{erfc}(u/\sqrt2)+o(1).}    \tag{1}
$$
For every fixed $C>0$, uniformly for $0\le h\le C\sqrt m$
with the stated parity and range, each of $B_{m,h}^{>2}$
and $R_{m,h}$ equals
$$
 \begin{aligned}
 &(\ln 2)(m-\gamma m-\theta h/2)K_m(h)+O_C(m^{-1/2})\\
 &\qquad=2\ln(3)\,u\varphi(u)+O_C(m^{-1/2}).
 \end{aligned}                                                \tag{2}
$$

For fixed $h$ use the map $P$ fixing odd $x$ and
sending even $x$ to $(3x+2^{v_2(x)})/4$. Write $H(x)$
for the exponent of two at its eventual fixed point.
Put $S_0=0$ and $S_a=\sum_{H(x)=a}1/x$ for $a\ge1$.
Then along $m\equiv h\bmod2$,
$$
                  \lim_{m\to\infty} B_{m,h}=S_h+S_{h+1}.       \tag{3}
$$

## What it says

Take any sequence as above with $h\to\infty$ and
$h=o(\sqrt m)$. The sum tends to $2\ln(4/3)\rho$.
The starts ending at one or two supply the whole limit.
Thus the lower bound
$$
                  \limsup B_{m,h}\ge2\ln(4/3)                 \tag{4}
$$
on one such sequence is equivalent to every positive
integer reaching one. For example take $m=k^4$, $h=k$
for integers $k\ge2$. This uses all ballot words of
length $k^4$ with $(k^4-k)/2$ ones.

## What it does not give

The lower bound (4) remains open. The reflected sum
tends to zero in this range for every value of $\rho$.
At $h=0$ the balanced row has a positive limit,
since $H(2)=1$ gives $S_1\ge1/2$.

## Comparison

[[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_index|L13857]]
restricts the terminal value under $P$ to one power
of two. The sum in (1) tests only the first $m$
parities under $T$. Two consecutive powers account
for the second term.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement
and argument come from a working text on ballot words.
A separate reader (Astra), distinct from the writer
and the author of this card, checked the crossing
estimate, both signs and the terminal contributions.
The proof here derives the argument, including the
bounded correction before the first visit to one.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
gives the class estimate (1) there for both signs,
the existence of $\rho$ and the criterion $\rho=1$.
[[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_index|L13857 (1) and (2)]]
give finiteness at each positive exponent and the
limit with a moving cutoff.

## How to verify

At a first crossing keep the exact final height.
Check the two possible ends of the trajectory on
the cycle, including a first visit to one at $m+1$.
Check the parity factor in the binomial estimate and
the change from binary to natural logarithms.

## Roadmap

- [x] Evaluate the positive and reflected sums at one height.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove (4) on one sequence.
