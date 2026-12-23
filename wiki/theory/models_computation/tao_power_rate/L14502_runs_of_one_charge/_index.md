---
name: theory/models_computation/tao_power_rate/L14502_runs_of_one_charge
desc: |
  The number of runs of a given charge has a periodic leading
  factor. A uniform run has a limiting length law with infinite
  mean. Sampling runs changes the Gaussian law of charge.
tags: []
sources:
  - "K. Frinkle and B. Nikzad, On Dyadic Anchor Streaks, Lambda-Class Records, and Signature Breaks, Hexagon 2612.00891v1 (2026), Theorem 7.5 and section 9 (question)"
  - "J. C. Lagarias and A. Weiss, The 3x+1 problem: two stochastic models (1992), Conjecture 1 (comparison)"
id: L14502
statement: |
  Take T(2n)=n, T(2n+1)=3n+2 on positive integers and J_t the
  number of odd departures before t. For a first visit to y at
  time t put k=J_t(x). For y=1 define charge chi(x)=t-2k, absent
  on nonvisitors. Write theta=log_2 3, gamma=1-theta/2 and
  P=2 gamma. For positive integers N set B=N/gamma. Let A and R
  count starts and maximal runs of charge ell in [2^N,2^(N+1)),
  respectively, clipping runs at the ends. Write c=ell/sqrt(B),
  z=ell-N. For standard normal Z let phi be its density and put
  G(c)=E abs(Z+c). Let mu be the weak limit, over visitors to 1
  through X, of the point masses at x 3^k / 2^t divided by X,
  d its mass. Put C(z)=P ln(2) times the sum over a=z+P n, n integral
  of the integral of 2^a u over 1<=2^a u<2 against mu.
  Write L=lim_v E abs(J_v(U+1)-J_v(U)) for fair binary U.
  (1) C is continuous, positive and nonconstant of period P
  and mean d. As N tends to infinity, uniformly for integer ell
  with c in a compact interval, A~C(z) phi(c) 2^N/sqrt(B) and
  R~C(z) phi(c) G(c) L 2^N/B. The length law of a uniform
  such run is within o(1) in total variation of the law nu_c specified below.
  For H of law nu_c the ratio E min(H,h)/ln(1+h) is bounded above
  and below by absolute positive constants for h>=1 and all real c.
  (2) The total run count over all charges is asymptotic to
  2dL 2^N/sqrt(pi B). Sampling a visitor or a run uniformly
  gives limiting normalized charge densities phi and
  sqrt(pi) phi G / 2 respectively. Both joint limits have
  independent phase (chi-N) mod P with density C/(P d). In
  the run limit the conditional length law at c and phase z
  is nu_c. The marginal length law of a uniformly chosen run
  converges in total variation to nu_0.
  (3) Put m_y(j)=min(t-2k) over first visits to y with k<=j,
  including t=0. Let p_* solve H_2(p)=theta p in (1/2,1) with
  binary entropy H_2. Set delta=2-1/p_* and a=1/(1-p_*).
  For integers j tending to infinity, m_y(j)<=-delta j+o(j)
  uniformly over y prime to three. The upper relative density
  of these targets with m_y(j)<=-delta j+r is O(a^r/sqrt(j))
  for 0<=r<=delta j/2. At y=1 the limit m_1(j)/j -> -delta
  holds iff the limsup of t/ln x over visitors as x tends to
  infinity equals 1/(ln 2-p_* ln 3). For 0<e<delta and all
  large j, each integer ell>=-(delta-e)j occurs at least
  2^(b_e j) times with k=j, where b_e>0. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L14158, L14179, L14181, L14401]
created: 2026-12-23T16:49:46Z
updated: 2026-12-23T16:49:46Z
---

# theory/models_computation/tao_power_rate/L14502_runs_of_one_charge

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14502_runs_of_one_charge/_proof|_proof]]: Compare two surviving counts with coalescing Brownian motions,
use first visits on each path and count boundaries of a run.

***

## Statement

Use the shortcut map and write $J_t(x)$ for the number of odd
departures up to but excluding time $t$. A visitor to one has
charge $\chi=t-2J_t$ at any visit time $t$. A full circuit of
$1,2,1$ does not change the answer. We leave $\chi$ undefined on
nonvisitors. The runs in this result are consecutive integers of
one charge. Each maximal run within the shell receives one vote.

For the shell $[2^N,2^{N+1})$, set $\gamma=1-(\log_2 3)/2$,
$B=N/\gamma$, $P=2\gamma$, $c=\ell/\sqrt B$ and $z=\ell-N$.
Use the first-visit measure $\mu=\mu_1$ of mass $d=d(1)$,
and let $Z$ be standard normal with density $\varphi$. Define
$$
 C(z)=P\ln 2\sum_{a\in z+P\mathbb Z}
            \int_{1\le2^au<2} 2^a u\,d\mu(u),
 \qquad G(c)=\mathbb E|Z+c|.
$$
On independent fair low bits $U$, put $p_i(v)=J_v(U+i)$ and
partition any fixed finite set of offsets $i$ by equality of
both $p_i(v)$ and $T^v(U+i)$. Write $\mathcal P_v$ for the
partition. To evaluate it, take any common positive lift of
the first $v$ bits large enough for all translates. Put
$L=\lim_v\mathbb E|p_1(v)-p_0(v)|$.

Let $A_N(\ell)$ and $R_N(\ell)$ count starts and runs of charge
$\ell$ in the shell. Uniformly on compact sets of $c$,
$$
 A_N(\ell)\sim C(z)\varphi(c)\,\frac{2^N}{\sqrt B},
 \qquad
 R_N(\ell)\sim C(z)\varphi(c)G(c)L\,\frac{2^N}{B}.
$$
The mean length is asymptotic to $\sqrt B/(L G(c))$.
For fixed $\ell$ the phase factor in the run count oscillates
and the mean length is asymptotic to $\sqrt{\pi B/2}/L$.

For a split $S,R$ of the offsets into two nonempty sets, take
$i\in S$ and $j\in R$. Define
$$
 H^\pm(S\mid R)=\lim_v\mathbb E\big[(\pm(p_i(v)-p_j(v)))_+
             \mathbf1_{\{\mathcal P_v=\{S,R\}\}}\big],
$$
$$
 K_c(S\mid R)=(G(c)-c)H^+(S\mid R)+(G(c)+c)H^-(S\mid R).
$$
The length law approaches the following law on $h=1,2,\ldots$
in total variation, uniformly on compact sets of $c$.
$$
 \nu_c(h)=\frac{K_c(\{1,\ldots,h\}\mid\{0,h+1\})}{L G(c)}.
$$
For $H$ of law $\nu_c$, the estimate
$\mathbb E\min(H,h)\asymp\ln(1+h)$ holds with absolute constants
for all real $c$ and $h\ge1$. Exactly the positive moments of
orders below one are finite.

Sampling a visitor uniformly over all charges gives limiting
normalized charge density $\varphi$. Sampling a run gives
$\sqrt{\pi}\varphi G/2$. The total number of runs is asymptotic
to $2dL2^N/\sqrt{\pi B}$. In both joint limits the independent
phase $(\chi-N)\bmod P$ has density $C/(P d)$ on $[0,P)$.
In the run limit the length law conditional on normalized charge
$c$ and phase $z$ is $\nu_c$. The marginal length law converges
in total variation to $\nu_0$.

For a target $y$ prime to three let $m_y(j)$ be the minimum
of $t-2k$ over first visits to $y$ with $k\le j$ odd departures.
Include the empty visit. Let $p_*$ solve $H_2(p)=p\log_2 3$
in $(1/2,1)$ with binary entropy $H_2$, and put
$\delta=2-1/p_*$, $a=1/(1-p_*)$. Uniformly in $y$,
$$
 m_y(j)\le-\delta j+o(j).
$$
For $0\le r\le\delta j/2$, targets with $m_y(j)\le-\delta j+r$
have upper relative density $O(a^r/\sqrt j)$ among the integers
prime to three. At one the limit $m_1(j)/j\to-\delta$ is
equivalent to
$$
 \limsup_{\substack{x\to\infty\\t_1(x)<\infty}}
       \frac{t_1(x)}{\ln x}=\frac1{\ln2-p_*\ln3}.
$$
For $0<\epsilon<\delta$ and all sufficiently large $j$, each
integer $\ell\ge-(\delta-\epsilon)j$ occurs at least
$2^{b_\epsilon j}$ times with exactly $j$ odd departures, for some
$b_\epsilon>0$.

## Standing

**Proof scope.** The [proof](_proof.md) derives the charge counts,
the two sampling laws, the capped mean and the least charge
bounds. The question about negative charges and separate runs is
from [Frinkle and Nikzad, Sections 6 and 9](https://hexagonmath.org/pdf/2612.00891v1#page=40).
The time prediction is Conjecture 1 of Lagarias and Weiss
restricted to visitors. Neither comparison supplies a proof input.
An independent GPT mathematical reader checked the statement,
proof and finite examples. This reading does not assign a tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
gives pair survival and the cost of translating one site.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
supplies the first-visit measure and its null support.
[[theory/models_computation/tao_power_rate/L14179_many_slow_visits_at_one_date/_index|L14179]]
supplies visits of a given count and duration.
[[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_index|L14181]]
bounds the probability that three sites remain separate.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
supplies the absolute count gap and the total number of boundaries.
The proof identifies the additional row, restart, Brownian and
window estimates used from the paper. This uses the finite-place
rational Subspace Theorem through the label estimates.

## How to verify

Compare the pair with its restart before conditioning. Keep the
sign of each odd count difference when the charge varies. Sum
the capped lengths before taking the cap to infinity. Check the
total count independently before summing the local estimates.

## Roadmap

Neither the phase law nor the charge bound settles the time
prediction at one. The run estimates allow nonvisitors and give
no bound for the longest run.
