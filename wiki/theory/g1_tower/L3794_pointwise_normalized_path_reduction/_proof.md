---
name: theory/g1_tower/L3794_pointwise_normalized_path_reduction/_proof
desc: Every hypothetical H1 integer orbit yields a compatible separated infinite path with a strict pointwise floor.
tags: []
sources: []
created: 2026-10-27T21:19:21Z
updated: 2026-10-27T21:19:21Z
---

# theory/g1_tower/L3794_pointwise_normalized_path_reduction/_proof

***

This is an author-recorded conditional argument. The premise is one divergent H1 positive integer orbit.

All logs are base two. Write a=log2(3), eta=39/1000, and
rho=1/100+eta=49/1000. For a raw edge, K=G+d_next and
5G<=3K-1. The positive toll bound gives

    log A < aG-(a-1),
    .99K-log A > (.99-.6a)K + 6a/5-1.                 (F)

In particular,
3^306<2^485 proves exactly

    .99-.6a > 199/5100 = eta+1/51000.

The constant 6a/5-1 is positive. No numerical rounding is needed.

Fix h>=2 and start at an actual anchor after all depths are at least
s0=102000(h+1). This is one fixed, possibly very late, ordinary source M.
For a merged block of r raw edges, L3786 gives

    log C_block <= sum log A_i + a(h-1)(r-1)+log B_s0,
    B_s=(1-2(2/3)^s)^(-1).

Since B_s<=9 for s>=2, its overhead is at most a(h+1)r<2(h+1)r.
The block clock is at least s0*r. Thus (F)'s excess above eta*K
strictly exceeds the complete merge price. Every surviving block obeys

    .99 K_block-log C_block >= eta K_block.           (NF)

This includes a last block that ends at the chosen endpoint. No error
of the form eta-o(1) is silently replaced by eta.

Source absorption is still paid by L3786. Its total original clock q
and its source coefficient C0=out(m_J) are bounded independently of the
endpoint. Only finitely many original indices J can be absorbed. Every
finite normalized row is a generalized h-path by L3787. Its intermediate
banks are out(m_j) at its raw block boundaries: unique least ternary
phase gives the ternary part, and the exact prefix valuation gives the
dyadic division. They are positive integers prime to six.

The original real envelope applies at EVERY such boundary. With
q<=q_max and N the normalized clock to that boundary,

    log n <= (a-1)N+B,
    B=log M+a*d_start+(a-1)q_max.                    (H)

This is a uniform constant for the fixed original source, not a new
bank-dependent allowance each time a partition changes.

## Compatible infinite path

**Proved conditional compactness lemma.** The finite rows just constructed
have an infinite compatible normalized path, from one of their finitely
many source banks, with (NF), (H), and K_i tending to infinity.

Proof. Regard all prefixes of all those normalized rows as a rooted
forest, recording the absorbed index J and the raw block boundaries.
There are finitely many roots. For any fixed r, a prefix of at most r
edges has a positive sum identity with at most r+1 summands,

    X=2^N n=3^D C0+sum_i 2^beta_i 3^alpha_i C_i.

Evertse's Theorem 2 over Q, S={infinity,2,3}, T={2}, applies directly
to these positive summands. There is no zero subsum and the minimum
binary valuation is zero. Its constant c_(delta,r) depends on this
FIXED r, taking the maximum over the finitely many positive term counts
up to r+1; a zero-edge prefix has N=0. Since max summand<=X, it yields

    log C0+sum log C_i >= N-delta*log X-c_(delta,r).

Use sum log C_i<=(1-rho)N and log X<=aN+B. With
delta=rho/(2a),

    (rho/2)N <= log C0+delta B+c_(delta,r).           (C)

Thus for every fixed level r, the TOTAL clock is bounded. Its raw
boundary indices are bounded, since every raw K is positive. There are
therefore finitely many possible labeled prefixes at each level. This
is a finite-branching forest. The whole normalized clocks tend to
infinity because the absorbed clock stays bounded. By (C), their
lengths cannot stay bounded. Konig's infinity lemma supplies an infinite
branch.

That branch fixes ONE source bank C0 and an increasing sequence of
original block boundaries. Its r-th block begins after at least r-1
raw edges. The minimum depth beyond that original index tends to
infinity, so its clock K_r tends to infinity. Every finite prefix retains
(NF) and (H), hence the branch has the growth constant required by L3797,
c=B-log C0. This proves the lemma.

Only separate fixed-dimensional finiteness statements are used. There
is no bound on c_(delta,r) as r grows, no effectivity claim, and no
quantitative loss conclusion. In particular this compactness argument
does not prove the infinite path impossible.

Consequently L3797 implies L527. For the other sufficient implication,
assume L3789 at some h, increasing h to at least two if necessary, and
suppose a path of the type excluded in L3797 exists for this h. Let
N=sum K_i and t be a prefix length. Its full edge weight satisfies

    sum e_i >= [eta-.01(a-1)]N-O(1).

Here eta-.01(a-1)>0, and t=o(N). A fixed paid entry from one to its
source and the uniformly paid closing edge of L3787 give cycles of
unbounded mean. This contradicts L3789. Both entry and closing prices
are retained; neither auxiliary edge is substituted into the actual
orbit. We therefore have L3789 => L3797 => L527, at the stated author
standing. The reverse implications remain unknown.

**Source and dependency roles.** L577 and L1453 supply the late complete pd anchors and clearance; L3780 supplies the positive toll envelopes and original-source height; L3786 pays merging and absorption; L3787 identifies normalized rows with integer paths. The fixed-dimensional application uses [[../library/evertse_1984_sums_of_s_units/_index|Evertse Theorem 2]] on positive summands. The implications involving L3789 and L3797 are conditional and do not assume either open claim. No new source-proof audit is asserted. The coefficient .99-.6 log2(3) becomes negative for multiplier five, and negative tolls destroy the positive-sum argument. Seed seven remains admissible and is not an H1 instance.
