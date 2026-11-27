---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/symbolic_residue_limits
title: "Real symbolic constraints and the fixed ordinary source"
desc: "Pair-balanced codes survive strict real windows and repetition bounds; exact finite minima and p-adic radii leave same-source integrality unresolved."
tags: []
sources: []
created: 2026-10-29T00:21:11Z
updated: 2026-10-29T00:21:11Z
---

# Real symbolic constraints and the fixed ordinary source

***

Use [[theory/g2_divergence/L10303_guarded_map_small_window_equivalence/_index|L10303]]
for the real residual formula and [the native dictionaries](small_windows.md)
for the exact domains. The arguments below are author-recorded. No ordinary
infinite orbit is constructed by the abstract symbolic families. Unless a
specific ratio is given, p,q are coprime, q>=2, q<p<2q and rho=q/p.

## Finite minimax is exactly degenerate

For every finite L, choose eta=q^L. Then

    eta(p/q)^j = p^j q^(L-j) is integral, 0<=j<=L.

Hence the minimum over unrestricted positive sources of the maximum
sampled distance is EXACTLY ZERO, for every L. The associated single finite
source h_0=q^(L+1) has e=0 through that finite window. Its later departure
is not covered by the test. This disproves any proposed positive finite
lower bound when the source is allowed to grow with L. It does not supply
an infinite source and cannot be used as a premise for L528.

Restricting eta or h_0 to one bounded range avoids this degeneracy, but
then a finite test proves only a source-height bound. The finite source-height calculation below carries
out that repair exactly rather than comparing an invalid finite minimum
with an asymptotic Diophantine constant.

## A positive-entropy real subshift inside the window

A stronger possible repair is to combine the real error bound with
[[theory/g2_divergence/L10302_fixed_source_code_height/_index|L10302's]] fixed-source repetition/complexity restrictions. Those restrictions
still do not provide the full integrality condition. The following explicit
family tests that attempted combination, rather than appealing vaguely to
"all codes."

Let arbitrary bits b_k determine

    e_(2k)=b_k, e_(2k+1)=1-b_k.

Thus e is a concatenation of 01 and 10. Put r_j=(-e_j+(1-rho)sum_(a>=1)e_(j+a)rho^(a-1))/p, the real series of L10303, without asserting that any ordinary source realizes e. At an odd
position the future consists of complete pairs. Its largest weighted sum
is 1/(1-rho^2), and its smallest is rho/(1-rho^2), giving
|r_j|<=1/(p+q). At an even position the first bit's mate is prescribed;
maximizing all later pairs gives

    |r_j| <= delta_pair
           = (1+rho-rho^2)/(p(1+rho))
           = (p^2+pq-q^2)/(p^2(p+q)) < 1/p.            (R1)

Both signs are obtained by complementing the code. The supremum is sharp
within this symbolic family. In particular:

| p/q | delta_pair | critical window |
|---|---:|---:|
| 9/8 | 89/1377 = 0.0646332607... | 1/9 |
| 243/128 | 73769/21907179 = 0.0033673436... | 1/243 |
| 3/2 control | 11/45 | 1/3 |

The family permits one free bit every two places. With independent fair
b_k it is almost surely nonperiodic and contains every finite sequence of
pairs; its factor complexity is at least 2^floor(k/2).

It also contains codes meeting ALL the simpler source-height repetition
inequalities from L10302, with a finite allowance. For positions i<j,
two length-k windows of this random code agree with probability at most
2^(-floor(k/2)). For an even displacement, select the distinct equations
b_a=b_(a+h), a forest of shift paths. For an odd displacement >=3, select
one parity of positions to obtain b_a=1-b_(a+h), again a forest. Displacement
1 has inconsistent equalities once an entire pair is included. These give
at least floor(k/2) independent constraints, or inconsistency.

Take k_j=2 ceil(j/256)+36. A union bound gives

    P(some i<j has a matching length-k_j window)
      <=sum_(j>=1) j 2^(-ceil(j/256)-18)
      =769/2048 < 1.

Therefore, on a set of probability at least 1279/2048, any repeat of
length k at i<j satisfies k<j/128+38. All three native block ratios have
p^128>q^129. With H=q^38 this implies

    q^k < H (p/q)^j

for every such repeat. Almost-sure exponential factor complexity also
holds on this positive-probability set. This is a rigorous counterexample
to deducing a universal contradiction from the real window plus these
SIMPLER repetition bounds, including after excluding the specified
Thue–Morse code. It is NOT a counterexample to the full displacement
divisibility or ordinary-source requirements. No integer h_0 is assigned
to these codes. In particular the formal residuals r_j are not asserted
to be eta(p/q)^j minus integers for one real eta; imposing that compatible
integer sequence is precisely the missing arithmetic condition.

**Finite checks.** The shared evidence module symbolic_limits.py checks the real endpoints of all
2^8 pair prefixes with both extremal infinite pair tails, 8192 cases at
each of the three ratios; the sharp rational bounds agree. It checks 1152
overlapping equality systems over F_2, the exact union bound and the three
integer rate comparisons. The general arguments above do not depend on
these finite checks.

**Failure point.** A symbolic refinement must use more than alternation,
real tail size, nonperiodicity, factor-complexity growth and the simpler
height inequality. The still-missing information is the compatible
2-adic value being the SAME positive ordinary integer. No universal no-go claim about Diophantine refinements is warranted.

## Exact finite source height and the remaining quantifier

For p/q=9/8 let mu_L be the least positive integer g_0 surviving L
steps of 8g'=9g+e with e in {0,1}. For each binary word length L,

    8^L g_L=9^L g_0+sum_(i<L)e_i 9^(L-1-i)8^i.

Coprimality gives exactly one g_0 residue modulo 8^L. Its intermediate
states are integral as well. Distinct words give distinct residues.
Starting with R_0={0}, the complete residue tree is generated by

    R_L={9^(-1)(8r-e) mod8^L : r in R_(L-1), e in {0,1}}.

The least positive representative of the zero residue is 8^L. This
computes mu_L exactly, not through a search cutoff. The test enumerated
all 2^L residues through L=20 and directly checked the minimizing native
guarded run at every L.

| L | mu_L |
|---:|---:|
| 1,2 | 7 |
| 3,4 | 56 |
| 5 | 1927 |
| 6 | 3640 |
| 7 | 9664 |
| 8 | 63608 |
| 9 | 198535 |
| 10 | 2295687 |
| 11,12,13,14 | 5545023 |
| 15,16,17,18 | 891711488 |
| 19 | 208527960696 |
| 20 | 620739783231 |

This supplies finite height exclusions only. For example, the L=18
minimum is much less than 4^18. Exact class count 2^L and average spacing
4^L do not bound the least positive representative by that average.
The plateaus are real same-source extensions, not rounding artifacts.
No all-L exponential lower bound follows from the table.

The Cantor-set formulation can be priced exactly too. Let

    C={sum_(j>=0)e_j(8/9)^j in Z_2 : e_j in {0,1}}.

A positive infinite guarded run gives -9g_0 in C. Conversely, if N<0
is an ordinary integer in C, then N=e_0 mod8 and

    g_1=(e_0-N)/8 >0,
    (9/8)(N-e_0)=-9g_1

has the remaining binary expansion. This realizes a single positive
infinite guarded source. Thus C intersect Z_(<0) empty is equivalent to
the three-step language exclusion, not a consequence of real convergence.

Let nu_L be the least magnitude of a negative ordinary integer whose first
L digits belong to this Cantor construction. The exact relation is

    nu_L=8 mu_(L-1)-1, with mu_0=1.

Indeed removing e_0 gives a positive source surviving L-1 steps, and the
smaller negative magnitude uses e_0=1. Direct Cantor-residue enumeration
through L=12 independently checks this formula. It gives, for example,
nu_15=44360183, nu_19=7133691903, nu_20=1668223685567 and
nu_21=4965918265847. The shared evidence regenerates the complete finite records.

Both mu_L and nu_L are nondecreasing. A bounded sequence of their integer
minima eventually stabilizes and yields one source surviving every finite
length. Therefore

    mu_L -> infinity <=> nu_L -> infinity
      <=> no positive infinite guarded 9/8 run.         (R2)

The requisite asymptotic escape is precisely the restricted exclusion.
Finite classes, a full binary tree and its average spacing are not an
escape proof. A finite-state description of the actual source's carry
positions, or an estimate forcing the MINIMUM to escape, would be new
input; neither has been constructed. The complete table is the first test
of that repair, not a reason to rebrand it as settled.

## The p-adic radius condition

For a putative infinite positive 9/8 guarded run, the digit e cannot be
eventually constant. Constant 0 gives pure multiplication by 9/8;
constant 1 gives pure multiplication of g+1 by 9/8. Integrality would
force unbounded powers of 8 to divide a fixed nonzero integer. In
particular e=1 occurs infinitely often. At those positions g=-1 mod8,
so g is odd infinitely often. The integer generating series
G(X)=sum g_j X^j has 2-adic radius EXACTLY 1, not merely at least 1.

For the nearest-integer coordinates m_j, a_j=e_(j+1)-e_j is nonzero
infinitely often. Since 8m_(j+1)=9m_j+a_j, m_j is odd at those positions.
Again its 2-adic radius is exactly 1. Writing A(X)=sum a_j X^j gives

    (8-9X)sum m_j X^j=8m_0+X A(X).

The right side, apart from its constant, has coefficients in {-1,0,1}
and infinitely many nonzero terms. Its real and 2-adic power-series radii
are both exactly 1. The m series has a real pole at 8/9 and a meromorphic
continuation to the ordinary complex unit disk through this formula; it is not
a power series of real radius 1. Keep those two notions distinct.

Thus the simple proposed improvement "integer coefficients plus bounded
digits give a 2-adic radius >1" is false. For the bounded digit series a
strictly larger radius would in fact force eventual zero coefficients.
Periodicity by itself is not sufficient for larger radius: sum X^j has
2-adic radius 1 despite being rational.

The same odd-coefficient obstruction applies to the eleven-step digit
recurrence: e=1 infinitely often implies g odd infinitely often. The GE
h-coordinates satisfy the analogous statement because p-q=115 is odd.

No Borel–Dwork–Pólya theorem is consumed or re-proved here. Equal radii
alone do NOT rule out a more delicate adelic capacity argument or an
appropriately constructed multiplier. The exact open input is an
additional capacity/Hardy estimate using fixed-source integrality. The
joint cover identities and their source-coordinate Schur factor do not
produce it. This is the failure point of the tested radius repair.
