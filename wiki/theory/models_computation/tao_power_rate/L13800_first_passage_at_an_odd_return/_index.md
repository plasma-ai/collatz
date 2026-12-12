---
name: theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return
desc: |
  At one prescribed odd step the reciprocal mass of
  first passages to a high excess measures the density
  missing one. The terminal size separates nontrivial
  cycles from escape.
tags: []
sources: []
id: L13800
statement: |
  On positive odd inputs put Sx=(3x+1)/2^g(x) with
  g(x)=v2(3x+1) and D_i(x)=2i-sum_(j<i) g(S^j x).
  For positive integers n,m with sqrt(n ln n)=o(m)
  and m=o(n), retain x<=(4/3)^n with D_n=m and D_i<m
  for 0<=i<n. Give S^n x mass 1/x for each such x.
  The total tends to c times the relative natural density
  missing one, where c=ln(4/3)/2. The masses at sites
  <=n^(11/20) and >n^(11/20) tend respectively to c
  times the densities entering a nontrivial cycle and
  escaping. A zero lower limit in any of these tests
  is equivalent to absence of the corresponding inputs.
  The endpoint measure differs by o(1) in l1 from the
  following sum over components E missing one. Start at
  any fixed odd point of E and assign its first site at
  each height h>=1 mass c times the density of E times
  Pr(2n-H_n=m-h), where H_n sums n independent gaps
  of masses 2^(-k) at k>=1.
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L13782, L13783, L13784, L13797, L13799]
created: 2026-12-12T15:01:44Z
updated: 2026-12-12T15:01:44Z
---

# theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return/_proof|_proof]]: Remove the barriers on the independent part of the
transport. Each actual continuation from a fixed site
can reach each level for the first time at most once.

***

**One finite sum of reciprocals has limiting value zero
exactly when every positive integer reaches one.** Splitting
at terminal size $n^{11/20}$ gives separate tests for
nontrivial cycles and for escape.

## Statement

Work on positive odd integers. Set
$$
 g(x)=v_2(3x+1),\qquad Sx=\frac{3x+1}{2^{g(x)}},\qquad
 D_i(x)=2i-\sum_{0\le j<i}g(S^j x).
$$
The height $D_i$ counts odd minus even departures on the
shortcut map up to the $i$th odd return. Test the barrier
only at these returns, including $D_0=0$.

Let $n$ tend to infinity. Take positive integers $m=m(n)$
with $\sqrt{n\ln n}=o(m)$ and $m=o(n)$, for instance
$m=\lceil n^{2/3}\rceil$. Retain the inputs
$$
    x\le (4/3)^n,\qquad D_i(x)<m\quad(0\le i<n),\qquad D_n(x)=m.
                                                               \tag{1}
$$
Give $y=S^n x$ mass $1/x$ for each retained input. Denote
this measure by $W_{n,m}$. Every retained path has exactly
$2n-m$ divisions by two.

Put $c=\frac12\ln(4/3)$. Write $\rho,\delta_c,\delta_e$
for the relative natural densities among odds of the
inputs reaching one, entering a nontrivial cycle and
escaping, respectively. An orbit escapes if it tends
to infinity. Then
$$
 \begin{aligned}
 \sum_y W_{n,m}(y)&\longrightarrow c(1-\rho),\\
 \sum_{y\le n^{11/20}} W_{n,m}(y)&\longrightarrow c\delta_c,\\
 \sum_{y>n^{11/20}} W_{n,m}(y)&\longrightarrow c\delta_e .
 \end{aligned}                                                  \tag{2}
$$
A zero lower limit is equivalent in the respective lines
to full convergence, absence of nontrivial cycles and
absence of escape. In the last two lines one may use any
fixed exponent $a$ with $0<a<1/(2\gamma)$, where $\gamma$
is the occupation exponent of
[[theory/g2_divergence/L13799_occupation_at_future_minima/_index|L13799]].

### Endpoint law

Two starts are in the same component if their paths meet,
possibly at different times. For each component $E$ missing
one choose any fixed $z_E\in E$. Write $\rho_E$ for the
component density and $R_E(h)$ for the first site on
the orbit from $z_E$ where $D_i(z_E)=h$. This exists
for every positive integer $h$. Let $H_n$ be a sum of $n$
independent gaps with masses $2^{-k}$ at $k=1,2,\ldots$.
Set $p_n(s)=\Pr(2n-H_n=s)$. With $\delta_y$ denoting
unit mass at $y$,
$$
 \left\|W_{n,m}
    -c\sum_E\rho_E\sum_{h\ge1}p_n(m-h)\delta_{R_E(h)}
 \right\|_1\longrightarrow0.                                   \tag{3}
$$
On a cycle of least period $l$ under $S$ with net gain
$d$ in height per lap, the inner measure tends to the
uniform probability on the $d$ sites where the high
records occur. On an escaping path the largest mass
of that inner measure is $O(n^{-1/2})$.
In particular
$$
       \max_y W_{n,m}(y)\longrightarrow
                 c\sup_{E\ {\rm cyclic}}\rho_E/d_E ,
$$
where the supremum is over nontrivial cyclic components
and is zero for the empty set. Here $d_E$ is the net gain
on the cycle in $E$.

Raising the input ceiling in (1) to $2^n$ or requiring
$D_i>-m$ for all $i<n$ changes the measure by
$O_A(n^{-A})$ in absolute sum for every fixed $A>0$.

## Comparison

[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_index|L13783]]
uses a signed sum at one further parity bit.
[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_index|L13784]]
counts balanced first arrivals at one.
[[theory/models_computation/tao_power_rate/L13791_critical_gap_intervals/_index|L13791]]
uses counts on translated intervals to test for cycles
and full convergence.
[[theory/models_computation/tao_power_rate/L13798_survival_of_the_odd_count_walk/_index|L13798]]
counts survival above a lower barrier with a late inequality.
Here all terms are positive and one first passage at one
prescribed time gives both exceptional densities. The
comparison covers first passages, records, barriers and
exceptional densities in the ledger, theory and research.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.** L13783 supplies the densities and
signed source masses. L13784 gives the source moments.
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797]]
supplies the periodic arrays and their gap totals.
L13799 bounds the number of low sites on a distinct
segment. [[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
makes a nonempty exceptional component have positive density.

**Scope.** These limits do not prove that any of the
three sums have zero lower limit.

## How to verify

Check the size cutoff when an independent path is removed
at a barrier. A source may enter at many times. Verify
that each value of the independent excess contributes
at most once and that the change of its probability
kernel is summable even with a varying time.

## Roadmap

- [x] Recover the two exceptional densities at one time.
- [x] Approximate the whole measure on endpoints.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove a vanishing subsequence in (2).
