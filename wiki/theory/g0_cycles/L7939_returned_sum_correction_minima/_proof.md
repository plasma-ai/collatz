---
name: theory/g0_cycles/L7939_returned_sum_correction_minima/_proof
desc: "Exact native and scheduled controls separate conservative splitting from unrestricted phase corrections."
tags: []
sources: []
created: 2026-10-28T16:58:29Z
updated: 2026-10-28T16:58:29Z
---

# theory/g0_cycles/L7939_returned_sum_correction_minima/_proof

***

For each word of length 2t and total 2a, define
h_i=sum_(j<t)e_(i+j)-a, ell_i=max(-h_i,0),
P_i=2^ell_i x_i, Q_i=2^max(h_i,0) x_(i+t), S=P+Q and
alpha_i=e_i+ell_i-ell_next. The source value is the unique rational
cyclic root of its word with the indicated forcing and multipliers.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/evidence/_index|exact executable evidence]] verifies that every displayed source is ordinary,
positive, primitive and avoids one, with both exact source returns.

For t-periodic odd multipliers m_i let c=product m_i, T=2^a,
D=T-c, M=T+c, and

    N(q)=sum_(j<t)(product_(j<k<t) m_k) 2^(A_j+q_j),
    A_j=sum_(i<j)alpha_i.

For any positive t-word v of total a, solve q_next-q_i=v_i-alpha_i
and subtract min q. This gives every canonical height vector once.
Its unique periodic root is R_0=dN(q)/D. Acceptance requires
positive integer values with exact heights q and all literal edges.
Every arbitrary periodic row is 2^j times a canonical accepted row,
j>=0. This follows by subtracting the minimum of its actual valuations.

If a canonical target exists, choosing R=C supplies a finite bound B0.
Every pair with norm at most B0 has

    1<=R_i,C_i<=S_i+B0-1.

Thus each canonical row permits only finitely many dyadic scales.
Enumerate all positive compositions v, retain the ordinary canonical
roots, list exactly these scales, and compare every unordered pair.
This covers all pairs, not a declared search cutoff. The complete
counts and achieved minima are

| forcing or schedule | canonical rows | B0 | rows within bound | minimum |
|---|---:|---:|---:|---:|
| 2617 | 504 | 2579 | 415 | 787 |
| 5063 | 14 | 8357 | 8 | 8357 |
| 4371895 | 9 | 41457625 | 5 | 41457625 |
| unit scheduled | 3 | 43 | 5 | 13 |

The evidence reconstructs these finite domains and their unique unordered
minimizers; the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/sum_repairs|returned-sum account]] displays
the actual witnesses and their reduced unit denominators. It checks
every cyclic equation, full native D-integrality, positivity, actual
valuations, canonical envelope, upper binary carries and original ranks
for the constant-3 targets. The schedule retains its actual coefficients.

For a constant correction d*k the necessary phase forcing is

    F_i(k)=1+2^H_i+(2^alpha_i-m_i)k=2^q_i+2^r_i.

Its positivity gives an exact finite range: for positive coefficient
c_i use k>-(1+2^H_i)/c_i; for negative coefficient use
k<(1+2^H_i)/(-c_i). Both coefficient signs occur in each fixture.
Every surviving positive two-power forcing is split in both orders;
the two physical words must be positive, and both full cyclic roots
must be ordinary. The ranges and surviving scalar candidates are

| forcing or schedule | complete k range | candidates before adjacency |
|---|---|---|
| 2617 | 0..1 | 0 |
| 5063 | 0..2 | 0,1 |
| 4371895 | 0..1 | 0 |
| unit scheduled | 0 | 0 |

No candidate is accepted. At 5063,k=1 the required last height
drop gives a physical exponent zero; k=0 candidates fail cyclic
ordinarity. This is a complete finite exclusion of constant shifts.

For an arbitrary integer vector b, the exact correction equation is

    d(2^q_i+2^r_i)=d(1+2^H_i)+2^alpha_i b_next-m_i b_i.

The witnesses attain the displayed minima. At constant multiplier 3
their unit denominators remain 2617,83,29. They therefore give no unit
targets. The scheduled unit witness refutes a coefficient-independent
bound by one, not the constant-3 conditional. Unrestricted feasibility
at a genuinely ordinary unit source is equivalent to target existence:
a target gives R=C and b=2R-S, and either branch of a feasible split
is itself a target. No stronger supplier theorem is inferred.
