---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/modular_matching
title: "Modular matchings of complete P5 histories"
desc: |
  Exact binary and ternary refinement of six-history matchings yields a
  conditional P5 count; the uniform carry estimate and H2 bridge remain open.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-10-27T12:10:00Z
updated: 2026-10-27T15:02:25Z
---

# Modular matchings of complete P5 histories

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/modular_matching/evidence/_index|evidence/]]: Complete cylinder counts, signed phase counterexamples and a literal
triple certificate check the finite scope of the modular matching argument.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/modular_matching/history_guards|history_guards]]: A three-adic predecessor condition, increasing deletion seeds, and exact
terminal-window witnesses delimit shortcuts without exhausting signed counts.

***

**Result.** Removing both repeated-coordinate diagonals before modular
refinement gives an exact instrument for the selected translation zero.
Its binary and ternary coefficients, including the subtraction borrow and
the cubic ternary term, are retained. An elementary word bound makes a
uniform quadratic refinement toll sufficient for P5 exclusion. The required
estimate for the actual complete histories remains open, as does the
connection from P5 exclusion to unrestricted H2.

The identities and conditional consumer are author-recorded, tier 0,
in [[theory/g2_divergence/L4957_p5_modular_matching_identities/_index|L4957]]
and [[theory/g2_divergence/L4958_p5_matching_path_consumer/_index|L4958]].
The uniform supplier is the open claim
[[theory/g2_divergence/L4959_p5_uniform_matching_path_bound/_index|L4959]].
No independent review, strict-weakening classification, or solution of P5
or L528 is claimed.

The [selected-zero alternative](../selected_zero/_index.md) retains only
the designated translation residue before refinement. Its exact weighted
polynomial and coarse-cut consumer avoid recovering the entire terminal
C3_B count. Its uniform signed-block supplier is also open; it does not
refute or replace the all-residue identities below. The
[scope analysis](../selected_zero/scope_limits.md) records why the
telescoping identity alone supplies no route-exhaustion conclusion.

## Complete sets and selected-count consumer

Use z=x+1 and the P5 anchor set D={z>=4:v2(z) in {2,3}}. On an anchor
of depth d the forward map is (3^d z+2^d)/2^(d+1), and the depth-d
predecessor is 2^d(2z-1)/3^d. For band I_b=[2^b,2^(b+1)), let F_b
have complete future shortcut window L_b=b+1, including its terminal
depth, and P_b have the positive complete past through odd-count window
K_b=min{k:3^k>2^(b+1)}. The current depth, every affine deposit and
all literal endpoint guards are included. Each integer occurs once.

An edge is (b,a,p) with a in F_b and p in P_b. Normalize alpha=a/4,
pi=p/4 and tau=alpha-pi. Let mu_B(m) count ordered triples of edges
whose three future coordinates are distinct, whose three past coordinates
are distinct, and whose translations are congruent modulo m. A future
coordinate may equal a past coordinate: those are different roles.

Writing R_B(t) for the total number of original edges with a-p=t,
S_B=R_B(0), and C3_B=sum_t (R_B(t))_3 gives

```text
(S_B)_3 <= mu_B(m),
mu_B(pm) <= mu_B(m),
mu_B(m)=C3_B when m>=2^(B-1).
```

The terminal identity uses the literal real translation range; it is not
a statement about unrestricted residue classes. The original four-history
equation and its two-equation six-history extension remain in the
[full-carry account](../windows_counts.md).

## Refinement with the actual carry phases

In a residue fibre r, rectangles are indexed by (b,u,v) with u-v=r mod m.
Let f and p be their marginal sizes. The three component cumulants are

```text
n=fp,
kappa2=-fp(f+p-1),
kappa3=2fp(f^2+p^2+3fp-3f-3p+2).
```

If N,K2,K3 are their sums in the fibre, its ordered matching count is
N^3+3NK2+K3. This removes the two coordinate diagonals exactly.
For a matching write q_i=floor(tau_i/m). The digit is computed with
the borrow: if alpha=u+mA and pi=v+mP, then q=A-P-[u<v].
Summing over the parent matchings gives

```text
W2_B(m) = sum (-1)^(q_1-q_2),
P3_B(m) = sum (3[q_1=q_2 mod 3]-1),
Q3_B(m) = sum (3[q_1+q_2+q_3=0 mod 3]-1),
4 mu_B(2m) = mu_B(m)+3W2_B(m),
9 mu_B(3m) = mu_B(m)+3P3_B(m)+Q3_B(m).
```

The last term in the ternary identity is necessary. Selected zero triples
contribute 2 each to both P3 and Q3. A correction retaining only the pair
coefficient would lose their exact contribution.

There is also an exact quadratic form for W2. Group past vertices by
g=(b,v), with size p_g and actual next-bit imbalance y_g. In a fixed
fibre, component i has future size f_i, future imbalance Delta_i,
d_i=(-1)^[u_i<v_i] Delta_i, and h_i=f_i+p_i-1. Initialize a symmetric
matrix H to zero and, in each fibre with N=sum_i f_i p_i, add

```text
H_(g_i,g_i) += (d_i^2-f_i)[N-2(f_i+p_i-2)],
H_(g_i,g_j) += d_i d_j[N-h_i-h_j]  (i!=j).
W2_B(m) = y^T H y - sum_g H_(g,g) p_g.
```

For off-diagonal entries use each ordered pair once, equivalently add the
same value to the two symmetric entries for an unordered pair. The
[identity proof](../../../../../../theory/g2_divergence/L4957_p5_modular_matching_identities/_proof.md)
derives this by choosing the first two signed edges and counting legal
third edges. The form exposes the actual phase obligation; taking a
supremum over arbitrary past signs is too expensive.

## Conditional path and its exact remaining input

Put rho_2=19/64 and rho_3=1/7. For each B, choose a path m_0=4,
m_(j+1)=p_j m_j, p_j in {2,3}, ending at m_T>=2^(B-1). Define

```text
e_j=max(0, mu_B(m_(j+1))-rho_(p_j) mu_B(m_j)),
E_B=sum_(j<T) e_j product_(j<ell<T) rho_(p_ell).
```

Complete word bounds give M_B=sum_b |F_b||P_b|=O(2^(alpha B)),
with alpha=log_2(theta)+log_3(phi)<17/30, where theta^4=theta+1
and phi^3=phi+1. Since rho_p<=p^(-7/4), L4958 gives

```text
C3_B <= C_0 2^(-B/20)+E_B.
```

Thus **[GAP 1]** E_B=o(B^3) along some path for every sufficiently
large B would exclude infinite P5 by L1016. The explicit stronger
supplier L4959, called RP here, asks for a constant A independent of B
and a path with every e_j<=A B^2. It gives
E_B<=(64/45)A B^2 and S_B=O(B^(2/3)).

Two sufficient variants help isolate what a proof must control:

- **Binary D:** W2_B(2^k)<=mu_B(2^k)/16+A_binary B^2 for every
  2<=k<=B-2. This gives RP along the all-binary path with A=3A_binary/4.
- **Local RL:** at every m=2^k 3^ell with k>=2 and m<2^(B-1), at
  least one of the two children satisfies its toll bound A B^2. This
  gives RP by choosing that child. Binary D alone does not establish RL.

One may instead start at 2^max(2,floor(B/40)); the initial damped term
is then O(2^(-B/160)). This removes the need to control the first B/40
normalized binary digits, but supplies no estimate at the later levels.

**[GAP 2]** P5 exclusion alone does not imply unrestricted H2 by any held
argument. The [rooted replacement](../rooted_h2.md) retains one fixed finite
set of positive sources and asks for a uniform bound in both band and
time horizons. None of the P5 word estimates proves that bound.

## What the exact finite tests decide

The [entry point](evidence/_index.md) reconstructs every marginal by exact
CRT cylinders, not by an orbit census or an independent-residue model.
Its finite results are as follows.

| Test | Exact outcome | Consequence |
| --- | --- | --- |
| Binary D, 3<=B<=46 | All 946 inequalities pass with A_binary=2 | Finite evidence only |
| Binary D, B=50 and B=54 | Complete binary profiles pass with A_binary=2 | The first zero levels are k=28 and k=29 |
| Binary D with A_binary=1 | B=26,k=4 needs A_binary>=5311/2704 | This proposed constant is false |
| Local RL, 3<=B<=46 | All 2229 nonempty mixed cells pass with A=1/4 | Maximum required local toll is 132/625 at B=25,m=16 |
| Zero-toll RP | Fails at B=25 and B=31 | Two-prime adaptivity alone does not remove every toll |
| Optimal B=25 path | Minimum possible A is 906/4375 | A literal triple enumeration certifies the obstruction |

The B=50 and B=54 total edge masses are 1,228,301 and 5,993,441.
All moment calculations use unbounded Python integers; fixed-width
arithmetic would overflow some of these profiles.

For B=25 there are 89 edges and 84,532 unordered coordinate-disjoint
triples. A separate enumeration records the gcd of the two differences
of their translations, allowing every modular count to be checked without
the rectangle formula. Below A=906/4375, the only reachable moduli are
4,8,16. Their outgoing boundary is

| Edge | Parent mu | Child mu | Toll divided by B^2 |
| --- | ---: | ---: | ---: |
| 4 to 12 | 59544 | 8910 | 2826/4375 |
| 8 to 24 | 10224 | 1590 | 906/4375 |
| 16 to 32 | 3108 | 1536 | 9813/10000 |
| 16 to 48 | 3108 | 576 | 132/625 |

At the threshold the path 4,8,24,72,144,432,1296 has counts
59544,10224,1590,138,30,6,0; zero can be continued to the required
terminal modulus. The minimum path toll at B=31 is 261/30752.
The literal B=25 ternary triples (mu,P3,Q3) are respectively
(59544,6366,1548), (10224,1686,-972), and (3108,714,-66) at
m=4,8,16, independently checking the cubic term and its sign.

## Failed strengthenings and the next estimate

| Attempt | Exact failure | What remains live |
| --- | --- | --- |
| Raw third factorial without both coordinate exclusions | At B=46,k=9, T=142753842504 and binary phase 9647301984, so 16 phase-T=11602989240>32B^2 | The matching subtraction is essential to the proposed finite D bound |
| A separate bound in each residue fibre | At B=46,k=8,r=49, mu=1403432964, next=624307062, W2=364598428; 391 failures occur across the six tested levels | Aggregate fibres before bounding their phases |
| Arbitrary past signs, even at the actual magnitudes | At B=32,k=4, the same marginals allow W2=4341280 versus actual 239232; at B=40,k=8 they allow 320277740 versus actual -12927164 | A joint estimate must use the actual ternary past phases |

The phase counterexamples preserve all future data, past lower residue
counts, bands, depths and absolute imbalances. A realized altered past
value 8612 in band 13 fails the actual odd-count-nine past guard. These
are counterexamples to a relaxation, not to D for the full P5 sets. No
optimality claim is made for the exhibited sign choices.

The next estimate is a joint bound on the actual two- and three-adic
phases in these formulas, after both coordinate diagonals are removed
and all residue fibres are aggregated. Its first test is the retained
quadratic form and the complete mixed-modulus grid: a proposed carry
classification must reproduce the actual coefficients and reject the
altered past value. Alternatively, a weighted exceptional-level bound
may control E_B without giving a uniform local toll. That is a weaker
sufficient formulation, not a proved estimate. The finite checks leave
both approaches open and supply no reason to declare signed instruments
exhausted.

## Controls and integrality

For N selected zero edges, mu=(N)_3 at every modulus, W2=mu, and
P3=Q3=2mu. Along any path their weighted defect budget is exactly
(1-product_j rho_(p_j))(N)_3. Adaptive refinement cannot make this
cubic contribution disappear. A separate six-edge control with
translations 0,0,0,4,4,4 has mu(4)=120, mu(8)=12, W2=-24 and six
selected ordered triples; negative total phase is compatible with exact
zero preservation.

Even without zero translations, generic local toll bounds are false.
For j=1,...,N choose b_j=b_0+j, with 2^(b_0+1)>96N, and set
p_j=2^b_j+4, a_j=p_j+96j. These are distinct depth-two integers in
their literal bands with translations tau_j=24j. Consequently
mu(4)=mu(8)=mu(12)=(N)_3 while the terminal count is zero, and
B=N+O(log N). These sets omit the complete P5 histories. The missing
arithmetic hypothesis is precisely what a uniform supplier must use.

The positive 3x-1 fixed anchor z=4 remains a single ordinary vertex,
regardless of repeated visits. For 5x+1 the shifted lattice is
z=3x+1 congruent to 1 modulo 3. The literal pair (32380,32188) maps
to (101188,100588), transporting translation 192 to 600; the past
value 32188 has depth-three predecessor 4120. These controls survive
the generic identities. The ternary full-history phase estimate is not
proved for the quinary system, and its block multipliers also permit
skipping dyadic bands, so L1016's occupancy premise does not transfer.

The original band-46 double collision and the nonzero band-40 pair are
retained and checked. The [history-guard account](history_guards.md)
records further exact failures of proposed repetition and deletion
shortcuts. Neither formal adic seeds, words counted with multiplicity,
nor unrelated finite completions can replace an ordinary integer or the
one fixed source required by the P5 and H2 consumers.
