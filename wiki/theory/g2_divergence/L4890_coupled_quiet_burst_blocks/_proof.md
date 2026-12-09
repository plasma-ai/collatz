---
name: theory/g2_divergence/L4890_coupled_quiet_burst_blocks/_proof
title: "Full-future block criterion and preparation count"
desc: "Elementary carry, envelope and counting proofs with finite ordinary scope kept explicit."
tags: []
sources: []
created: 2026-10-28T10:30:16Z
updated: 2026-12-09T08:21:53Z
---

# Full-future block criterion and preparation count

***

For T(x)=x/2 on even x and (3x+1)/2 on odd x, put
X_t=T^(t+1)n, Y_t=T^t h, h=(n-1)/2,
a=s_n(t+1)-s_h(t), p=3^max(a,0), q=3^max(-a,0),
c=q(X+1)-p(Y+1). Initially (a,c)=(1,0). For e=Y mod2,
f=e XOR(c mod2), a'=a+f-e and
k=f+min(a,0)-min(a',0) in {0,1}, direct substitution gives

    c'=(3^k c+q'(1-f)-p'(1-e))/2.                       (1)

For a formal word let d_Z(t) be its one-run length starting at t,
and D_Z(t)=sup_(u>=0)(3d_Z(t+u)-2u). H2 means finite liminf D;
H1 means D tends to infinity. Formal words are not ordinary orbits.

## Accepted blocks and their conditional infinite consequences

Here is a sufficient criterion. Take K=3, W=12, ell_j=j+5 and
blocks e_j=u_j 1^ell_j, with preparation length p_j=|u_j|. Require:

    (i)  p_j <= floor(5 ell_j/4), and a=K after u_j;
    (ii) |a|<=K throughout, and c<0 after the initial clock;
    (iii) the first forced X letter of every block is zero;
    (iv) for every X-one run starting at local position r in the block,
         3*(its length inside the block)-2r <= W;
    (v)  |c at block end| >= 2^floor(ell_j/10) * max(1, |c at block start|).

The retained finite construction also requires that the ending state admit an X-zero first step
in the next block. It rejects a=-K with odd c. It supplies no theorem that
another accepted block must exist.

### Conditional theorem: infinite accepted blocks give formal H2/H1

Let q_j be the start of block j. Every X-run is terminated by the zero at
the next block's start. Consequently its length in the infinite word is the
same as its length used in (iv). For a run beginning at q_k+r, k>=j,

    3d_X(q_k+r)-2(q_k+r-q_j)
       <= W-2(q_k-q_j) <= W.

Scores at interior points of a run are smaller. The first point q_j is a
zero. Therefore D_X(q_j)<=W for the ENTIRE infinite future. This proves
H2, conditional only on existence of the infinite block chain.

For Y, the scheduled burst supplies at every point of its preparation

    D_Y(t) >= 3 ell_j-2p_j >= ell_j/2.

Inside burst j, let z be the number of its scheduled ones remaining.
Its own contribution and the next scheduled burst give

    D_Y(t) >= max(3z, A_(j+1)-2z)
             >= 3 A_(j+1)/5,
    A_(j+1)=3 ell_(j+1)-2p_(j+1) >= ell_(j+1)/2.

Thus every point of block j has D_Y(t)>=3 ell_j/10, apart from harmless
integer rounding. This tends to infinity, proving H1. Unscheduled
additional Y ones can only improve these lower bounds.

### Conditional theorem: this particular repair has Delta<0

Let C_j be the magnitude of c at the start of block j, after the first
block. By (v), log2 C_j >= j^2/20-O(j). The recurrence (1) has multiplier
at least 1/2 and additive term of magnitude at most 3^K/2, so at offset r
within a block,

    |c| >= 2^(-r) C_j-3^K.

Block length is at most 9 ell_j/4. It follows that on an infinite accepted
chain |c_t|>=2^(j^2/20-O(j)) throughout all sufficiently late blocks, and
sum_(t>=1) 1/|c_t| converges. Define E=c/q and the X multiplier G. The exact
product has factors

    E_(t+1)/((3^f_t/2)E_t)=1+J_t/c_t,
    J_t=q_t(1-f_t)-p_t(1-e_t), |J_t|<=3^K.

The factors are positive because E stays negative. Their absolute
deviations from one are summable, so the product converges to a nonzero
positive limit. Hence E_t/G_t tends to a negative nonzero Delta. Bounded
q gives G comparable with |c| on the tail, and sum 1/G converges. Bounded
lag gives the same reciprocal summability for the Y multiplier.

Starting at any positive real h, x_0=3h+2, the prescribed affine branches
therefore have positive divergent real shadows and finite positive
completions. The parity labels of
those arbitrary real shadows are formal, not integer parities.

Every finite e-prefix has its unique 2-adic half-source residue. Nested
prefixes would define one 2-adic h, and (1) forces the X parities from
3h+2. The existence of the infinite accepted chain, and any positive
ordinary realization of it, remain OPEN. In particular this repair targets
the Delta!=0 formal control; it supplies no Delta=0 H1/H2 control.

## Uniform preparation counting


The following scopes the near-unit preparation proposal. It applies to
ALL integer starting carries in a band, not automatically to a restricted
reachable set from (1,0).

Fix K>=1 and a start lag a_0 in [-K,K]. For each preparation length p, let N_p
be the number of paired binary words (e,f) that stay in the band and end
at a=K. If M_K is the (2K+1)-square tridiagonal matrix with diagonal 2
and adjacent entries 1, then

    N_p=(M_K^p)_(a_0,K).

The diagonal represents 00 and 11; the off-diagonals represent the two
mismatches. Every prescribed pair of words of length N fixes exactly one
residue of the initial c modulo 2^N. This follows backwards from (1), whose
odd numerator multiplier is a unit, or forwards by lifting one parity bit
at a time. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) There is no independence assumption.

After preparation, an ell-letter Y-one burst staying in band can have at
most 2K X-zeros. Thus the number of its possible forced X words is

    G_ell=sum_(j=0)^(2K) binom(ell,j).

Average the number of successful preparations of lengths p<=P over all
initial carries modulo 2^(P+ell). Exact counting gives

    average = (G_ell/2^ell) * sum_(p=0)^P N_p/2^p.   (7)

This ignores the additional quiet, sign and growth restrictions, so it is
also an upper bound for the accepted-block construction. Covering all residues
requires this average to be at least one. The largest eigenvalue of M_K is

    rho_K=2+2 cos(pi/(2K+2)).

For fixed K, (7) is at most

    C_K ell^(2K) (rho_K/2)^P 2^(-ell).

Consequently a universal cover requires

    P >= ell/log2(1+cos(pi/(2K+2)))-O_K(log ell).     (8)

The leading constants are 1.1111498446 for K=2 and 1.0593013138 for K=3.
In particular P=(1+o(1))*ell is insufficient for uniform coverage of all
integer carries in either fixed band. The obstruction also has arbitrarily
large positive and negative integer representatives, since a missing
residue can be lifted by 2^(P+ell).

As an exact numerical check of (7), for a_0=K and P=ell the integer
incidence count is already less than the number of residues at (K,ell)
=(2,256) and (3,1024). Their log2 average values are approximately
-0.681539 and -10.542916. The comparison itself uses integers, not these
rounded logarithms.

Standing: PROVED for the stated all-carry cover. The reachable post-burst
set may be much smaller, so this does not refute a construction restricted
to reachable states. Nor does it block P=5ell/4, which lies above both necessary
leading constants. That is the tested repair in the accepted-block criterion.

## Fixed ordinary witness and remaining integrality

The base retained asset has 24 consecutive blocks, ell=6,...,29, totaling 878 letters.
Its final state is a=-3, c=-174948044272841630586558940542.
The [length-thirty extension](extension.md) proves existence of the next
accepted block and retains a separate963-bit ordinary realization of all25
blocks. The895-bit control below keeps its own guard-testing scope.

The finite 24-block object was made into ONE fixed ordinary original before
its two complete histories were followed. Prepend 14 common odd letters;
these leave (a,c)=(1,0). This is enough to make 3^s>=2^t for every input
prefix in the displayed word. Take the least half-source residue for the
whole word, then one of its first three lifts to ensure n=2h+1 is 1 mod3.
It is already 3 mod4. The resulting n has 895 bits and is explicitly saved
with h in evidence/assets/ordinary_control.json.

Direct replay checks:

- all 892 paired steps, with exact integer carries and both forced words;
- every displayed input iterate is at least its original n;
- 42 clocks have a=3, c odd, Y odd and X even, the upper-edge forced
  steering configuration;
- no L4858 guard J1^r00, where J=111110111000 and r>=1, occurs;
  no L4883 progression guard x=26379591+1377495072k, k>=0, occurs
  at any input clock in that entire displayed prefix;
- the fixed n reaches 1 after 5957 steps, and its h reaches 1 after
  5956 steps;
- full infinite D_X at every one of the 24 selected cuts is at most 12,
  computed from the COMPLETE actual history and the terminal 1,2 cycle.

These complete histories supply the intended correction to truncated-depth
numerics. They do not supply divergent ordinary H2/H1 behavior: both tracks
converge, and h eventually has bounded D. This is a finite control for a
local guard inference, not a counterexample to L528 or to a theorem that
explicitly assumes an actually least bad source.

The same point has a simple congruence explanation. A specified finite
steering configuration is a binary cylinder in the original. Varying its
unused binary lift ranges through every residue modulo any fixed power of
three. It therefore cannot, by itself, force L4883's necessary ternary
condition. L4858 has a different required original word, which is also
absent in this example. This argument does not classify all finite inverse
operations or an inverse tree selected using the actual bad orbit.

A new paid guard or a nonlocal covering theorem is still needed. No claim that every
paid operation fails is made.

### Where ordinary integrality remains missing in an infinite continuation

At each block endpoint, reconstruct the least nonnegative half-source h_j
for its cumulative word of length T_j. Nested cylinders give

    h_(j+1)=h_j+2^T_j k_j, k_j>=0.                  (9)

A single positive ordinary h for the infinite nested word exists exactly
when these least representatives eventually stabilize at a positive
integer. Equivalently they are bounded with positive limiting value. A
fixed finite ordinary-source bank also forces such stabilization by nested
finite extraction. The all-zero limiting source is excluded separately.

For the bare 878-letter control, all 23 displayed block-to-block lift
increments are positive. The length-thirty extension adds another positive
lift, computed exactly in [its original-source calculation](extension.md).
These finite increments do not prove an infinite
sequence of positive lifts, but they show that the finite construction supplies no
stabilization mechanism. The single 895-bit ordinary original realizes the
whole finite object; its actual deterministic continuation was checked and
converges. Continuing the freely steered construction is a different
obligation from continuing that fixed ordinary source.

Thus the actual-source gap cannot be removed by compactness of the 2-adic
cylinders, by the positive real shadows, by the displayed original floor,
or by the finite full-depth checks. Each of those properties was preserved
in the test; the required infinite ordinary realization was not supplied.

## Verification and controls

Author proof, with no independent review or imported theorem premise. The
infinite implication uses the proof; finite samples do not prove extension.
The signed inverse and quinary-coordinate controls are retained in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_coupled_blocks|research argument]] and checked by the evidence. Counting
binary cylinders for other odd multipliers proves no convergence theorem.
