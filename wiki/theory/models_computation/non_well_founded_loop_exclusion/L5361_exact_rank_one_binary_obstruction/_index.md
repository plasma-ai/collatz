---
name: theory/models_computation/non_well_founded_loop_exclusion/L5361_exact_rank_one_binary_obstruction
desc: "Exact nonnegative carries with two rank-one binary matrices cannot give a positive-state loop certificate in any finite dimension."
tags: []
sources: []
id: L5361
statement: |
  Let F,T,A,B,C be nonnegative real d by d matrices for a positive finite
  integer d, with rank F=rank T=1 and positive binary row sums. There
  are no positive column a and nonnegative nonzero row r for which
  AF=FA, BF=TA, CF=FB, AT=TB, BT=FC, CT=TC,
  Aa>=Ta, Ba>=F^2a, Ca>=TFa, e=rF-r>=0, o=rT-rC>=0, and e+o is nonzero.
  All comparisons are entrywise. Either one-strict-dynamic-rule variant
  is covered; no coefficient bound or lower bound on strict margins is assumed.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-27T01:12:24Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5361_exact_rank_one_binary_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5361_exact_rank_one_binary_obstruction/evidence/_index|evidence/]]: Exact four-coordinate carry examples, the first/last-bit state formula, and odd-segment identities.

***

This excludes the exact-carry rank-one binary case of the
[[research/models_computation/non_well_founded_loop_exclusion/_index|positive-state matrix construction]]
in every finite dimension. The scalar binary values reduce to a common
length factor times one of four positive constants. Finite integer
segments then contradict the required Collatz comparisons.

## Rank-one normal form

The boundary comparisons and positive binary row sums imply positive
row sums for A,B,C. Write F=u p and T=v q, where u,v are positive
columns and p,q are nonzero nonnegative rows. Every product below is
nonzero where a scalar is cancelled.

From AF=FA and CT=TC there are positive scalars alpha,gamma with

    Au=alpha u, pA=alpha p, Cv=gamma v, qC=gamma q.

The other four carries give positive scalars b,d and the identities

    Bu=bv, qA=bp, Av=alpha v, qB=alpha q,
    Cu=gamma u, pB=gamma p, Bv=du, pC=dq.

For Av and Cu, the scalars equal those already displayed because two
positive eigenvectors of a nonnegative matrix have the same eigenvalue:
compare their coordinate ratios at a minimum and maximum.

The positive vector z=sqrt(d)u+sqrt(b)v satisfies Bz=sqrt(bd)z.
Since pB=gamma p and qB=alpha q, evaluating on z gives
alpha=gamma=sqrt(bd)=mu. In particular, pz and qz are positive.
Now pBu=bpv=mu*pu and qAv=bpv=mu*qv, so

    pu=qv=lambda>0, pv=mu*lambda/b, qu=b*lambda/mu.

Set v'=(b/mu)v. The binary maps act on these positive vectors by

    Fu=lambda u, Fv'=lambda u,
    Tu=lambda v', Tv'=lambda v'.

Put a0=pa>0 and a1=(mu/b)qa>0. For a nonempty binary word of length k
below the leading unit, its state is lambda^(k-1) times a0 or a1,
according to its first bit, times u or v', according to its last bit.
Thus for k=floor(log_2 n)>=1 there are fixed constants 0<c_-<=c_+
with

    c_-*lambda^(k-1) <= h(n) <= c_+*lambda^(k-1),
    h(n)=rY_n.

The four possible constants are a0*ru, a0*rv', a1*ru and a1*rv'.
They are positive even when r has zero coordinates.

## Integer comparisons and the length factor

The carry and boundary comparisons normalize a mixed numeral to its
canonical binary numeral without increasing its state. Nonnegativity
preserves each comparison under a suffix. Hence h(2n)>=h(n) and
h(n)>=h((3n+1)/2) for odd n>=3. The first comparison is strict when
e is nonzero; the second is strict when o is nonzero, because every
prefix state is positive.

Evaluating e on u gives (lambda-1)ru>=0, so lambda>=1. If lambda>1,
use the exact integer segment

    Phi^j(2^k-1)=3^j*2^(k-j)-1, 0<=j<=k, k>=2,

where Phi denotes the shortcut Collatz map. Every input before the
last is odd and at least 3. Therefore h(2^k-1)>=h(3^k-1). The source
has below-leading binary length k-1, while the target has length
m_k=floor(log_2(3^k-1)). The bounds above give

    c_+*lambda^(k-2) >= c_-*lambda^(m_k-1).

But m_k-k tends to infinity, a contradiction.

If lambda=1, all canonical states belong to the finite positive set
{a,a0*u,a0*v',a1*u,a1*v'}. A nonzero nonnegative dynamic row has a
positive minimum on this finite set. If e is nonzero, the k-step even
segment 2^k -> ... -> 1 contradicts boundedness of the finitely many
h values. If o is nonzero, the k-step odd segment displayed above
contradicts the same boundedness. At least one is nonzero, completing
the proof.

## Scope and verification

Author-recorded, tier 0. This is not a solution of integer cycle exclusion.
Exact carries and rank one for both binary matrices are essential to
the reduction. Higher binary ranks and genuine weak-carry slack remain
outside it. The unbounded odd segments use finite positive integers;
the identity is specific to the 3x+1 comparison. No rational fixed word,
2-adic orbit, or density assertion supplies the contradiction.

The local evidence checks a four-coordinate exact-carry example with
rank-two outer ternary matrices and distinct binary row factors, the
first/last-bit formula, and the odd-segment identity. It also checks
that a small ternary scale fails a boundary comparison while a larger
one fails the odd comparison. These examples are not certificates.

Run `uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5361_exact_rank_one_binary_obstruction/evidence/main.py`.
No independent verification or Lean proof is claimed.

## Roadmap

No gap remains in this stated obstruction.
[[theory/models_computation/non_well_founded_loop_exclusion/L5364_one_rank_one_binary_obstruction/_index|L5364 excludes either rank-one binary matrix independently of the other rank]],
so an exact-carry supplier must have both binary ranks at least two.
