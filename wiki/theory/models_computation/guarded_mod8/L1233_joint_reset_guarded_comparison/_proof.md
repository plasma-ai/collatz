---
name: theory/models_computation/guarded_mod8/L1233_joint_reset_guarded_comparison/_proof
desc: "Joint phase law, reduced mixed kernels, positive K8 brackets and the guarded comparison."
tags: []
sources: []
created: 2026-10-25T02:32:00Z
updated: 2026-10-25T02:32:00Z
---

# theory/models_computation/guarded_mod8/L1233_joint_reset_guarded_comparison/_proof

Write an internal state as (q,l) in C3 x {0,1,2}. For both lifts,
letter 0 increments 3q+l modulo 9. In type 1, letter 1 sends (q,l)
to (q,0); in type 2 it sends (q,l) to (q,(0,1,0)_l).
The ordinary marked S3 letters are 0=(01), 1=(012).
The wall K8 is (110)^8 10: k=17 and m=26.

This proof consumes the exact endpoint and polynomial-comparison interfaces
listed on the claim card, at author standing. The lower value's relevance
means that a positive free-degree coefficient survives the SAME fixed
common boundaries on at least one actual compatible endpoint.

## Abelian reset criterion and the joint law

For base letter maps f_b, let sigma_w(l) be the phase increment of a
word read from base l, with sigma_(uv)(l)=sigma_u(l)sigma_v(f_u(l)).
A character chi is a one-dimensional unitary representation of the
finite abelian phase group. The notation applies to either lift and
to their joint C3 x C3 lift on its recurrent base.

On the recurrent synchronizing class R, choose a reset word w0. The reset
profile phi_w(l)=chi(sigma_w(l)) has unit pi norm. If every pair of reset
profiles is parallel, then phi_(b w0)=C_b phi_w0, and hence

    chi(sigma_b(l))=C_b psi(l)/psi(f_b(l)), psi=phi_w0.

Conversely, this equation makes every reset profile a constant multiple of
psi. The scalar twist conjugate(C_b) fixes psi. If two reset profiles are
not parallel, right-padding preserves their directions and L1231's exact
variance identity gives the stated uniform block contraction. This proves
the abelian dichotomy; it does not rely on a spectral-radius computation for fixed twists.

Two identical lifts give a useful adversarial test. Their product base has
the diagonal recurrent class, and the relative character is identically one.
Thus separate mixing does not imply joint mixing. The theorem detects this
case rather than incorrectly assigning an independent product law.

For a general family, compute the JOINT recurrent class before taking
characters. Its quotient law is the letter reader plus boundary gauges.
The remaining coordinate is uniform on its compatible coset. There need
not be a canonical splitting H=H0 x Q. Transient base states are handled
by the prescribed leading reset (or, for a general random-word statement,
the exponentially unlikely absence of a reset); they are not silently
given the recurrent pi norm.

The exact joint check uses R in the order

    (0,0), (0,1), (1,1), (1,2), (2,0), (2,2),
    pi=(12,8,6,4,2,3)/35.

The two words 01001 and 10010 reset both bases. Their squared overlaps are

    (1,0),(2,0): 31/49;
    (0,1),(0,2): 7/25;
    (1,1),(2,2): 313/1225;
    (1,2),(2,1): 103/1225.

All are below 16/25. Consequently every nontrivial joint character has
five-step squared norm at most 160/161, uniformly in ancillary dimension,
position, and unitary letter twists. The exact positional chain on
S3 x C3 x C3 x R has 324 states, is strongly connected in both directions,
and has period one. Its stationary law is uniform on the 54 group/phase
states times pi. L1221/L1222's arithmetic argument, with a sufficiently
large top-length constant and the 3^M conditioning cost, gives the actual
54 endpoint atoms with mass 1/54+o(1). The fixed suffix determines the
terminal base, but does not select a phase.

## 3. Proposition J: the transfer written out

The class consists of any fixed finite number of upper triangular blocks
whose diagonals are marked S3 permutation actions P_b or P_b tensor D^i_b,
i=1,2, with D^1 from L1230 and D^2 from L1232. Crossings and markers are
arbitrary natural matrices/vectors. The lower value must have positive
actual free-degree relevance on the selected common boundary/support data.

### J(b): synchronization inside finite boundaries

The word Q=10010 sends either three-state base to 1. Let B bound the number
of diagonal blocks. Choose a common canonical leading word containing B
disjoint copies of Q, using L1222's mantissa interval. Choose a fixed low
suffix of the actual K8 wall containing B disjoint copies of Q. Such a
suffix exists because Q occurs in its periodic binary part. Nothing asks
to prescribe arbitrary low digits contrary to the wall.

A block path has at most B-1 strict crossings. Therefore at least one Q
copy in each boundary is read wholly diagonally. At that copy its internal
base agrees with the actual base of its current component. That agreement
persists while it remains in the block. Before the first such copy, the
initial path occupies a fixed finite word. After the last such copy in the
suffix, the terminal path does also. Sum these finite paths as nonnegative
boundary factors.

For the terminal factor, use the known reset inside the suffix: its base
and all later bases are known, and its phase is recovered from the terminal
phase by subtracting the known remaining suffix increment. One must not
try to invert a reset on an unknown pre-reset base. The leading factor is
recovered from the prescribed leading word. Thus boundary coefficients
are the same finite functions of the 54 allowed terminal configurations
at every actual wall endpoint.

An arbitrary marker may make all these coefficients zero. That is exactly
why actual relevance remains a hypothesis; no nonzero-entry shortcut is used.

### J(c): mixed macros, exact kernels, and truncation

After a crossing into type 1, wait for the next diagonal 1; after a crossing
into type 2, wait until its diagonal product has rank three. A further
crossing restarts that test in its new target. A plain permutation target
needs no reset. This packs the interior into macros with finitely many
crossings, with the synchronized coordinates of each current block in force
between macros.

For a one-crossing macro from i to j, write the target wait product as

    D^j_w=C_c J^t E_a,

where E_a injects q into (q,a). If its actual target pre-crossing data are
(q_j,l_j), put delta_b(l)=1_[b=0,l=2] and let f^j_b be its base map. Then

    q_end=q_j+delta_b(l_j)+s_c(f^j_b(l_j))+t,

and the target reduced factor is exactly

    D^j_w E_a^T J^(-q_end)
      =C_c J^(-q_j-delta_b(l_j)-s_c(f^j_b(l_j))).        (J-RED)

The source reduced row is J^(q_i) E_(l_i). The S3 factors are
P_i(g) on the left and P_j(g b)^(-1) on the right; the ordinary wait
product cancels. Arbitrary nonnegative crossings between these factors
preserve nonnegativity.

For type 1, the wait is 0^r 1 and s_c(l)=floor((l+c)/3), c=r mod 3;
the common floor(r/3) cancels from (J-RED). For type 2 its three columns
have profiles (0,1,0),(0,2,0),(0,1,2), as L1232 states. The script checks
(J-RED) for all 27 rank-three type-2 products and for type-1 waits through
r=11, all q,l,b: 702 exact identities. The formula proves the unbounded
type-1 periodicity; the finite checks are a counterexample search on the
actual matrices, not its proof.

For 2->1 and b=1, f^1_1(l1)=0 and delta_1(l1)=0. The target factor no
longer depends on l1; the source factor depends only on (q2,l2). Therefore
the two joint base states (0,0) and (2,0), or (0,1) and (1,1), with the
same l2 yield IDENTICAL linear maps on every crossing matrix X. The
checker compares the Kronecker matrix of that linear map for 162 cases.
Pooling these cells is exact, and leaves 1458 cells. It is not an average
of unequal kernels chosen just to hide a negative bracket.

The independent-future top rates are

    a_1to2=pi(l1,l2) pi_col(c)/108,
    a_2to1=pi(l1,l2) rho_c/54,

with pi_col=(2,2,1)/5 and rho=(2/7,1/7,1/14). Pool rates and frequencies
under exactly the same map. Same-type crossings use the retained 324-cell
tests. Crossings to a plain block are their one-bit marginals, and crossings
from a plain block omit the unused source data. Their brackets are sums of
positive brackets, so no new unsupported crossing type remains.

Truncation is uniform over the two types. A long unfinished diagonal
stretch avoids Q. A macro has at most B-1 crossings, so disjoint five-bit
reset trials and the polynomial number of crossing positions bound its iid
weighted mass at length ell by C ell^h rho^ell, rho<1. Diagonal products
are 0/1 and there are only finitely many crossing matrices. Along K8's
periodic tail, Q occurs in every bounded number of periods, so a fixed
number of crossings gives a fixed maximum tail macro length.

Apply L1226 in its stated order: bound total weighted mass, choose a fixed
cutoff making discarded mass less than epsilon*N/L outside an event smaller
than the endpoint atom, and only then let R grow. At that cutoff the
Poisson-equation estimates on the finite joint chain apply. Overlapping
windows and junction windows lose one free position. There is no unjustified
interchange of an infinite waiting sum with a leading-degree limit.

### J(d): a common loop for both reset types

For l in {0,1,2}, define

    V_l=(10010 0^r)^6, r=(l-1) modulo 3, 0<=r<=2.

The word inside the power resets both bases to l. From any (q,l) it changes
q by a fixed element of C3; its sixth power fixes every (q,l) in BOTH
nine-state lifts. The sixth power also reads identity in S3, whose elements
have orders dividing six. The exact checker verifies both nine-state actions
and the S3 word product. Every V_l contains a reset. A plain block may use
(10010)^6.

Take a positive intermediate-state contribution between two crossings of
one macro. Insert the relevant diagonal V_l there. It returns that actual
internal state, keeps the positive path contribution, and supplies a reset
between the crossings. The global S3 reading is unchanged. The two actual
phases may move, and the fixed low suffix restores the terminal joint base.
All nine phase pairs above each S3 endpoint are in the actual support, so
the altered endpoint remains allowed.

Let d be the greatest positive free-macro degree over the full 54-element
support. A positive degree-d coefficient has an all-top realization:
its finite patterns have positive positional rates, and its endpoint atom
has positive probability on the high-probability discrepancy event. If
one of its macros contained multiple crossings, the insertions above would
make more than d isolated macros at an allowed endpoint. The retained
positive path would give a higher positive free-degree coefficient. This
contradicts maximality. Thus only single-crossing macros occur at the
highest degree. The insertions establish coefficient positivity; they
are not alleged to produce another Collatz trajectory.

### J(e): regenerated complete-period evidence

The joint tables are computed on the actual K6/K8 rational tails.
All 324 type-2 marginals match L1232's retained table, and all 324 type-1
marginals match L1230's retained macro table, with the required factor
three on K6 because the joint period is three times longer. These are
assertions over every count, not a match of only the reported maxima.

| Wall and crossing | Cells | Nonpositive lower brackets | Least lower margin |
|---|---:|---:|---:|
| K8, 1->2 | 1944 | 0 | 2222062/113779771875 |
| K8, 2->1, exactly pooled | 1458 | 0 | 3874687/159291680625 |
| K6, 1->2 | 1944 | 282 | -20711434/53721871875 |
| K6, 2->1, exactly pooled | 1458 | 222 | -7520809/21488748750 |

The K8 period is 40455030 in the joint reader. Its 1->2 worst cell has
count 4406 and rate 1/9450. The raw reverse table has three failing cells,
all with b=1, base (2,0), t=1; each pools with the identical-kernel cell at
(0,0). The S3 labels of those three cells are different, as retained in the
full table. The lower bound is log2(3^17)>26944/1000, checked by integer
powers. K6's negative examples remain negative even at the certified upper
logarithm bound, so these are failures of the sufficient bracket itself.

The ratios at the smallest additive margin need not be the maximum
ratios over all cells. The retained table compares exact bracket signs.

### J(f): degree zero and the lexicographic conclusion

At positive free degree, differentiate the nonnegative leading count
polynomial along top growth log2(a) and tail loss m. Each derivative term
contains one positive bracket. Maximize over all 54 compatible endpoint
configurations and use the later maximizer's probability 1/54+o(1), exactly
as in L1222, to obtain arbitrarily many lower increases on finite positive
guarded walls against a bounded upper value.

At degree zero there is no hidden unbounded remainder: a positive interior
macro would give a positive free coefficient at an allowed endpoint, because
its finite word has positive top probability and the full support is used.
Every such contribution is therefore zero exactly. Only the fixed finite
boundary sum remains. For a natural upper in this class, positive degree
would contradict its own guarded weakness, so it is bounded exactly on these
endpoints. Apply the bounded-upper argument to the relevant lower value.

This completes Proposition J at author standing and its stated relevance
scope. It does not establish a general no-natural-certificate theorem.
