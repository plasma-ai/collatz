---
name: theory/g2_divergence/b2/L434_tao_consumption_map/_proof
desc: |
  Proof of L434 (Tao consumption map): anchored-cylinder
  stabilization, the counting dichotomy on R for the full stated
  range, Hoeffding coupling of the anchored gap law with the
  geometric law, and TV assembly for T1; mod-3 evaluation of the
  fold for T2; inclusion and diagonal arguments for T3; and the
  row-by-row walk of the T4 inventory.
tags: []
sources: []
created: 2026-07-23T22:45:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/b2/L434_tao_consumption_map/_proof

***

Throughout, S = (X, T, s, pi, theta) is a member of A+ with constants
(C0, C1, C2, C4) and unit offset beta, per
[[theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433]] (whose derived
lemmas L1, L1b, L1c, L2, L3, L5 are used by label). Words act on the
left: V_k(x) = (pi(x), ..., pi(T^{k-1} x)), 0-indexed positions.
G = (G_1, G_2, ...) is iid with P(G_j = t) = 2^(-t), t >= 1; note
E[2^(G_j)] diverges but every event below is computed exactly. Since
the G_j are iid, (G_m, ..., G_1) has the same law as (G_1, ..., G_m);
reversals below are free.

## T2: the class Syracuse variable is never TV-close to uniform

Fix m >= 1 and a unit beta. F_m^beta(g_1, ..., g_m) is theta_m after
the word 1 0^(g_1 - 1) 1 0^(g_2 - 1) ... 1 0^(g_m - 1) from
theta = 0 (L433 (L1b)). By the closed form (L433 (L1)) the value is
R_w(beta) 2^(-K) mod 3^m with K = g_1 + ... + g_m and R_w(beta) =
beta sum_{t=1..m} 3^(m-t) 2^(p_t), where p_t = g_1 + ... + g_(t-1)
is the position of the t-th one. Mod 3 only the t = m term survives:

    F_m^beta = beta 2^(p_m - K) = beta 2^(-g_m)  (mod 3).

Since beta and 2 are units mod 3, F_m^beta is a unit mod 3 for EVERY
gap tuple: the law has mass exactly 0 on 3 Z/3^m. At beta = 1, using
2^(-1) = 2 (mod 3): F_m^1 = 2^(g_m) (mod 3), which is 2 for g_m odd
and 1 for g_m even, so the mod-3 pushforward is

    P(F = 1 mod 3) = sum_{t even} 2^(-t) = 1/3,
    P(F = 2 mod 3) = sum_{t odd} 2^(-t) = 2/3,   P(F = 0 mod 3) = 0.

Total variation is monotone under pushforward (here: reduction
Z/3^m -> Z/3, under which Unif(Z/3^m) maps to Unif(Z/3)), so

    TV(Law(F_m^1), Unif(Z/3^m))
      >= (1/2) (|0 - 1/3| + |1/3 - 1/3| + |2/3 - 1/3|) = 1/3.

For general unit beta, multiplication by beta is a bijection of
Z/3^m fixing Unif, and Law(F_m^beta) = beta_* Law(F_m^1) by the
pointwise scaling F_m^beta = beta F_m^1 (L433 (L1b)); TV is
invariant under a common bijection, so the 1/3 floor holds for every
unit beta. QED T2.

The exact truncated tables (evidence, m = 1..4, truncation tail
accounted) give TV = 0.333..., 0.460..., 0.490..., 0.506...: the
distance grows. Nothing in this cluster ever imports TV-decay; what
the selected source states is
[[../library/tao_2019_almost_all_orbits/proposition_1_17|Proposition 1.17's characteristic-function bound]]
for its Syracuse random residue at frequencies not divisible by 3
(held arXiv:1909.03562v7, printed/file page 12). The proposition has
no digit-block hypothesis. Identifying that source law with the class
variable and adopting the resulting [IMPORT-CS] input remain with
the door; they are not established by the library statement check.

## T3: TaoCC is equivalent to its threshold form

Densities and ldbar per L433 (L3); recall a set A with
sum_{x in A} 1/s(x) < infinity has log density 0, and any set
{x : s(x) <= n_0} has partial log-mass bounded by
ln n_0 + 4 C0 + 1 = O(1), hence log density 0.

**Threshold form => f-form.** Let f -> infinity and eps > 0 be
given; set B := B(eps) from the threshold form and
n_0 := sup{n : f(n) <= B}, finite since f -> infinity. If
s(x) > n_0 and inf_t s(T^t x) >= f(s(x)) then
inf_t s(T^t x) >= f(s(x)) > B. Hence

    {x : inf_t s(T^t x) >= f(s(x))}
      is contained in {x : s(x) <= n_0} union {x : inf_t s(T^t x) > B},

whose upper log densities are 0 and <= eps. So the f-set has upper
log density <= eps; eps was arbitrary, so it has log density 0.

**f-form => threshold form.** Suppose the threshold form fails: some
eps > 0 defeats every B, i.e. for every integer j >= 1 the set
A_j := {x : inf_t s(T^t x) > j} has ldbar(A_j) > eps. Choose
recursively scales N_1 < N_2 < ... such that at scale N_j the
partial log-mass of A_j exceeds eps ln N_j (possible since
ldbar(A_j) > eps gives arbitrarily large such scales). Define
f(n) := j for n in (N_(j-1), N_j] (with N_0 := 0); f is
well-defined, takes each value on a finite range, and
f(n) -> infinity. At scale N_j: every x with s(x) <= N_j has
f(s(x)) <= j, so

    {x : s(x) <= N_j, inf_t s(T^t x) > j}
      is contained in {x : s(x) <= N_j, inf_t s(T^t x) >= f(s(x))},

and the left side carries partial log-mass > eps ln N_j. Hence the
f-set has upper log density >= eps > 0, contradicting the f-form.
QED T3.

Both directions are soft. One friction is documented rather than
hidden: a threshold DERIVED through Ax2's drift (as any class
derivation would be) controls nothing below size about 2 C1 + 1 --
the drift inequality is empty there -- so a derived B(eps) is
>= 2 C1 + 1. This is an interface artifact with no analog in Tao's
exact-arithmetic setting and no effect on the target, which
quantifies over eps at fixed S.

## T1: fixed-time law matching at odd anchors

Assume 1 <= m <= k/8 and k + 1 <= (1/2) log2 N. Write
R := 16 (C4 + 1) 2^k N^(-1/2) for the theorem's second term.

**Step 1 (anchored cylinders carry constant phase).** x in P(N, k)
iff its depth-(k+1) itinerary v := V_(k+1)(x) ends in a 1 (the
anchor, position k). Let a := a(v) >= 1 be the number of ones of v.
Suppose a >= m + 1 and let the last m + 1 ones sit at positions
i_(a-m) < ... < i_(a-1) < i_a = k; define the last m gaps
g_u := i_(a-u+1) - i_(a-u) for u = 1..m (g_1 is the gap ending at
the anchor). The word V_k(x) -- the first k letters of v -- contains
a - 1 >= m ones, at i_1 < ... < i_(a-1). By stabilization (L433
(L1)) applied to V_k(x):

    theta_m(T^k x) = beta sum_{u=0..m-1} 3^u 2^(i_(a-1-u) - k)  mod 3^m,

a function of the positions of the last m ones of V_k(x) relative to
k only -- independent of theta(x) and of everything before those
ones. Since k - i_(a-1-u) = g_1 + g_2 + ... + g_(u+1),

    theta_m(T^k x) = beta sum_{u=0..m-1} 3^u 2^(-(g_1 + ... + g_(u+1)))  mod 3^m.

The same evaluation applied to the definition of F gives
F_m^beta(h_1, ..., h_m) = beta sum_{u=0..m-1} 3^u
2^(-(h_(m-u) + ... + h_m)) mod 3^m; substituting h := (g_m, ..., g_1)
matches the two expressions term by term:

    theta_m(T^k x) = F_m^beta(g_m, ..., g_1).

So on each anchored cylinder with a >= m + 1 the phase is CONSTANT
and equals the universal functional of the gap tail, read inward.

**Step 2 (counts, and the dichotomy on R).** Ax5 at m' = 0 (i.e.
Ax3-grade word counts with constant C4) applies at depth k + 1 since
k + 1 <= (1/2) log2 N: each cylinder {V_(k+1) = v} has
count(v, N) = N 2^(-(k+1)) + delta_v with |delta_v| <= C4 N^(1/2).
Summing over the 2^k anchored words:
D := #P(N, k) = N/2 + Delta with |Delta| <= 2^k C4 N^(1/2). Split on
R:

- **R >= 1:** TV <= 1 <= R and the theorem holds trivially. This
  branch also confines the vacuous case: D = 0 needs
  Delta = -N/2, so N/2 <= C4 2^k N^(1/2), i.e.
  2^k N^(-1/2) >= 1/(2 C4), i.e. R >= 8 (C4 + 1)/C4 > 8 -- emptiness
  only occurs where the bound is trivial, as the statement notes.
- **R < 1:** then 2^k N^(1/2) = (R / (16 (C4 + 1))) N <
  N / (16 (C4 + 1)), hence |Delta| <= C4 2^k N^(1/2) <
  (C4 / (C4 + 1)) N/16 < N/16 and D >= N/2 - N/16 = 7N/16. No lower
  bound on N is used anywhere; the remainder of the proof runs in
  this branch.

**Step 3 (the anchored gap law is nearly geometric).** Let W be the
uniform law on anchored words {0,1}^k x {1}. Reading bits backward
from the anchor, the event {last m gaps = (t_1, ..., t_m)} pins
exactly t_1 + ... + t_m fair bits (each gap of length t consumes
t - 1 zeros and one 1), so it has W-probability 2^(-(t_1+...+t_m));
and whenever the word has at least m ones among its first k bits the
gap tuple exists and satisfies t_1 + ... + t_m <= k. The exceptional
event E_bad := {fewer than m ones among the first k bits} satisfies,
by Hoeffding and m <= k/8:

    P(E_bad) = P(Bin(k, 1/2) <= m - 1)
      <= exp(-2 (1/2 - 1/8)^2 k) = exp(-9k/32) <= exp(-k/4).

Under the geometric law, P(G_1 + ... + G_m > k) = P(Bin(k, 1/2) < m)
(duality: the partial sums of iid Geom(1/2) gaps exceed k iff k fair
bits contain fewer than m ones), the same bound. The two laws of the
gap tuple agree exactly on every tuple with sum <= k, so
TV(Law_W(gap tuple), Geom^m) <= 2 exp(-k/4); composing with the
deterministic functional of Step 1 (which cannot increase TV) and
assigning the a < m + 1 cylinders arbitrarily (cost <= P(E_bad)):

    TV(Law_W(phase value), Law(F_m^beta(G))) <= 3 exp(-k/4)

(using the reversal-invariance of the iid law: F of the reversed
tuple has the same law as F of G).

**Step 4 (assembly).** For c in Z/3^m,
mu_(N,k,m)(c) = (sum over anchored v with value c of count(v, N))/D.
Replacing each count by its main term N 2^(-(k+1)) turns the
numerator into (N/2) Law_W(value)(c); the total replacement error
across ALL anchored words is at most E := 2^k C4 N^(1/2). Hence

    sum_c |mu(c) - Law_W(value)(c)|
      = sum_c |(N/2 - D) Law_W(value)(c) + (error mass at c)| / D
      <= (|Delta| + E)/D <= 2E/D,

so TV(mu, Law_W(value)) <= E/D <= 2^k C4 N^(1/2) * 16/(7N) =
(16/7) C4 2^k N^(-1/2) (Step 2, branch R < 1). Triangle with Step 3:

    TV(mu, Law(F_m^beta(G)))
      <= 3 exp(-k/4) + (16/7) C4 2^k N^(-1/2)
      <= 6 exp(-k/4) + 16 (C4 + 1) 2^k N^(-1/2).

QED T1. (The stated constants are deliberately generous -- the
content is the SHAPE of the error, probabilistic exp(-ck) plus
counting C4 2^k N^(-1/2). For k <= (2/5) log2 N the second term is
<= 16 (C4 + 1) N^(-1/10): both terms vanish as k and N grow in
tandem, and the bound carries content exactly where its right side
is < 1.)

## T4: the consumption map, row by row

Survey-grade inventory of Tao's mechanism, with the class-level
object and what feeds it. The
[[../library/tao_2019_almost_all_orbits/character_sum_scope|source scope map]]
pins selected statements in the held arXiv:1909.03562v7, with proofs
unverified and no comparison to the publisher edition. Source-object
matching and class adoption remain explicit tasks of the
character_sum_import door. Mechanism details beyond that selected
packet remain unexamined by the library extraction.

| Tao object | class-level existence | fed by |
| --- | --- | --- |
| Syracuse map / exponents | gap decomposition; total where it matters (L433 (L2)) | Ax2 (+ pi-blocks) |
| geometric law of exponents | anchored-cylinder counting (T1 Step 3 + Ax5 m' = 0) | Ax3 = Ax5(m' = 0) |
| Syracuse random variables | universal functionals F_m^beta (L433 (L1b)) | Ax4 (exact equivariance) |
| stabilization | exact algebra (L433 (L1)) | Ax4 |
| 3-adic character sums, decay | [IMPORT-CS], abstract; beta-scaling proved below | none (system-independent) + citation |
| n-step residue equidistribution | T1 (proved above) | Ax3 + Ax4 (+ import downstream) |
| drift / one-epoch descent | class-A counting statistics | Ax1 + Ax2 + Ax3 (cited: L32) |
| first passage + restart | **[GAP-FP], the ONE open implication** | Ax5 (m' >= 1) + all of the above |
| log-density formulation | L433 (L3) + T3 | Ax1 |

The one PROVED piece of the character-sum row: for any unit beta and
any xi in Z/3^m, |E e_{3^m}(xi F_m^beta)| = |E e_{3^m}((beta xi)
F_m^1)| exactly, because F_m^beta = beta F_m^1 pointwise (L433
(L1b)) and xi <-> beta xi is a bijection of Z/3^m. What is NOT
proved -- and belongs to the door, not to this claim -- is the decay
statement for these class variables and its use across that
bijection. The selected source Proposition 1.17 imposes a primitive
frequency condition, with no digit-block hypothesis. The library
check preserves the scaling identity's existing warrant; it does
not audit that argument, establish source-to-class object matching,
or close the import for every beta. Inhomogeneous offset-word
functionals remain unsupported by this extracted import.

**Minimality (why exactly Ax4 + Ax5).** Drop Ax4: no residue objects
exist at all -- the class has no 3-adic structure, and the
mechanism's variables are undefinable. Drop Ax5 but keep Ax3: T1
still holds (it consumes only m' = 0), but the restart of [GAP-FP]
selects sub-populations BY RESIDUE, and nothing then constrains
itinerary statistics inside a residue class -- Ax5 is exactly that
constraint and nothing more. Both new axioms are theorems (with
tight constants) for the genuine arithmetic members: that is the
compliance claim
[[theory/g2_divergence/b2/L435_tao_axiom_compliance/_index|L435]], filed
beside this one.

## Remarks

- T1 consumes Ax4's algebra plus word counts (Ax5 at m' = 0) ONLY.
  Joint boxes (m' >= 1) are consumed by nothing proved on this page;
  they exist to feed [GAP-FP].
- Nothing here asserts anything about the genuine bad set B; class
  and model statements, and statements about proofs, only.
