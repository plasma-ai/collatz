---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/endpoint_selection
desc: "Exact endpoint cylinders and full-numerator middle extraction decide a supplied strip; source-conditioned acceptance remains open."
tags: []
sources: []
created: 2026-10-27T12:20:09Z
updated: 2026-10-27T12:20:09Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/endpoint_selection

***

The source-conditioned selection problem remains open. This construction
keeps actual integer endpoints, both prime cylinders and the entire required
numerator in one finite decision procedure. It imposes no bound on the
support of the signed carry. Its acceptance condition is equivalent to the
periodic target problem; completeness alone is not a weaker supplier.

Use a primitive positive ordinary forcing-f source, f positive and coprime
to six, with actual P,Q,S,U and the word data of the
[integer transport formulation](_index.md). Put D=2^a-3^t,
A_j=sum_(i<j)alpha_i and c_i=3^(t-1-i)*2^A_i. Fix q_0 and legal arcs
q_0,...,q_m and q_n,...,q_(t-1), with m<n and q_t=q_0. The missing heights
are to be chosen, not fixed to either source boundary.

## Endpoint extension and pruning

For a known prefix set

```text
B_j=sum_(i<j)3^(j-1-i)*2^(A_i+q_i),
R_j=(3^j*R_0+f*B_j)/2^A_j.
```

Exact valuation q_j is equivalent to

```text
R_0 == 3^(-j)*(2^(A_j+q_j)-f*B_j) (mod 2^(A_j+q_j+1)).
```

Legality makes A_j+q_j strictly increase, and these compatible dyadic
conditions nest. Every known phase also gives

```text
-f*B_j/3^j < R_0 < (2^A_j*S_j-f*B_j)/3^j.
```

For a suffix beginning at j put E_j=sum_(i=j)^(t-1)alpha_i and L_j=t-j.
Let C_j be its forcing numerator with the suffix's own cumulative exponents.
Inverse transport gives

```text
R_j=(2^E_j*R_0-f*C_j)/3^L_j,
R_0 == f*C_j*2^(-E_j) (mod 3^L_j),
f*C_j/2^E_j < R_0 < (3^L_j*S_j+f*C_j)/2^E_j.
```

The ternary congruences nest. Together with terminal valuation q_0 and
positive literal exponents, ordinary membership at the left endpoint gives
every inverse suffix phase and its prescribed valuation. Each displayed
interval is needed for its phase's positivity and upper strip bound.

Put g=gcd(f,D), delta=f/g. The full closing equation D*R_0=f*N(q)
requires delta|R_0. The three moduli delta, 2^(A_m+q_m+1) and 3^(t-n)
are pairwise coprime. Combine their conditions into one CRT class

```text
R_0 == r (mod T), T=delta*2^(A_m+q_m+1)*3^(t-n).
```

Intersect all phase intervals and 0<R_0<S_0 into I=(l,u). The least
permitted candidate at or above floor(l)+1 is

```text
r+T*ceil((floor(l)+1-r)/T).
```

If it exceeds ceil(u)-1 the two arcs have no ordinary extension. Appending
either arc refines the class and shrinks the interval, so rejection persists
under further extension. Delete P_0 and Q_0: the distinctness argument of
[[theory/g0_cycles/L2685_signed_integer_agreement_arcs/_index|L2685]]
shows neither can be a periodic target of a primitive source.

The [signed agreement bounds](agreement_pruning.md) may additionally reject
an arc that follows a source boundary too long. Their common integer sign
is kept through the whole arc; signs cannot be chosen at separate vertices.

## The missing numerator is discrete

For each endpoint R_0 the required full numerator is N_required=D*R_0/f.
Subtract the known arc contributions with their original c_i weights to
obtain T_middle. Dynamic programming over the missing finite heights and
both endpoint edges gives its exact minimum and maximum. Values outside
that interval cannot occur. Values inside it still need an exact test:
[[theory/g0_cycles/L2686_endpoint_interval_middle_completion/_index|L2686 refutes interval completion even with the full numerator and ordinary endpoints]].

There is a unique exact extraction. Suppose n>=m+2 and b=m+1. Every legal
middle numerator has the common factor

```text
G=3^(t-n)*2^A_b,
B=T_middle/G=sum_(i=b)^(n-1)3^(n-1-i)*2^(A_i-A_b+q_i).
```

Reject unless T_middle is positive and divisible by G. Positive literal
exponents make A_i+q_i strictly increase, so the first summand is the
unique term of lowest 2-adic valuation. It follows that q_b=v_2(B).
Check its height bound and incoming edge, subtract
3^(n-1-b)*2^q_b, divide by 2^alpha_b, and repeat. Every remaining value
must be positive and integral. The last value must be one power of two,
and the final edge to q_n must be legal. An empty middle instead requires
zero missing contribution and the single joining edge.

This proves both correctness and uniqueness: every legal middle is forced
at each stage, and a successfully recovered sequence has exactly the
required numerator and legal edges. No interval-filling or density premise
is used. Finally replay the full ordinary target to check all phases and
its seam. With k_i=P_i-R_i, the accepted result obeys

```text
2^alpha_i*k_(i+1)=3k_i+f*(2^ell_i-2^q_i),
k_t=k_0-U_0, D*R_0=f*N(q).
```

The source endpoint is P_t=Q_0. Replacing it by a periodic P would change
the problem. Every legal accepted target has its prefix, suffix, CRT seed
and unique middle in this enumeration, proving finite completeness.

## Exact controls and remaining input

The shared checker leaves one or two middle vertices unspecified. It compares
complete accepted sets with independent legal-height enumeration on twelve
strips, and checks the first accepted target on the large (23,37) strip.
All rows below use the actual ordinary forcing, never its unit normalization.

| Reference | Arc pairs | Empty CRT intervals | Candidate seeds | Range survivors | Exact targets |
|---|---:|---:|---:|---:|---:|
| denominator 11 | 2 | 1 | 1 | 0 | 0 |
| denominator 24917 | 32 | 32 | 0 | 0 | 0 |
| denominator 1753 | 35 | 27 | 8 | 0 | 0 |
| forcing 47 | 231 | 137 | 91 | 7 | 7 |
| forcing 103427 | 12 | 0 | 93 | 9 | 6 |
| forcing 2617 | 60 | 0 | 728 | 62 | 16 |
| forcing 5063 | 24 | 0 | 76 | 2 | 1 |
| forcing 59 | 6 | 0 | 11 | 0 | 0 |
| forcing 2741 | 540 | 538 | 2 | 0 | 0 |
| (10,16) | 389 | 0 | 40920 | 734 | 504 |
| (23,37), first target only | 1 | 0 | 166 | 1 | 1 |
| L1077 | 12390 | 0 | 398941 | 11084 | 5864 |
| forcing 62167915 | 108 | 0 | 967 | 51 | 27 |

Some arc pairs fail the finite middle language before CRT; the retained
inputs specify those counts too. In particular all 32 denominator-24917
pairs fail their integer endpoint intervals, and every surviving endpoint
of denominator 1753 fails the full middle range. These are exclusions of
specified targets at their actual forcings, not exclusions of source cycles.

The three cofactor near-sources fail ordinary U at unit normalization. The
U-ordinary rational examples fail ordinary S. Forcing 59 and 2741 remain
ordinary changed-forcing controls with no target. At actual forcing equal
to D, the (10,16) and (23,37) target divisibility is automatic; their many
outputs cannot certify a nontrivial unit conductor transfer. L1078 has only
local averaged endpoints and cannot enter this closed-source procedure.

**Open link.** One ordinary unit source must force an arc pair whose integer
interval contains a non-source endpoint and whose exact extraction accepts,
or the joint failure of every such pair must contradict that same source.
No such acceptance or separation theorem is proved. Keeping both original
height words and merely translating their common value cannot supply a new
bounded path, by
[[theory/g0_cycles/L2684_bounded_joint_path_rigidity/_index|L2684's rigidity theorem]].
The live construction therefore permits changes of target heights and
retains the full carry at every reset.
