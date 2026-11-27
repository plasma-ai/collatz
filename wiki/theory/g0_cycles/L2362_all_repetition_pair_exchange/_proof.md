---
name: theory/g0_cycles/L2362_all_repetition_pair_exchange/_proof
desc: "Multiplication of the full cyclic pair relations proves exchange at actual group cuts."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# theory/g0_cycles/L2362_all_repetition_pair_exchange/_proof

***

**Verification record.** Author-recorded complete argument. No independent verification.

## 1. Full source and actual rows

Let a primitive positive ordinary source of constant height H have half-word
u=gamma^k, where gamma is the primitive normalized sum root, of length n
and total b. Here k>=2, t=kn, a=kb, B=2^H, c=B-1. The target has forcing
f=1; retain explicit positive odd f in the identities, writing C=fc.
The full ordinary sum is positive and has gain G=3^t/2^a<1.
Its unique gamma-periodic affine solution gives S_(i+n)=S_i.

For any two distinct rows r,s in {0,...,k-1}, compare

    X_i=W_(i+rn), Y_i=W_(i+sn), 0<=i<t,
    2^alpha_i X_(i+1)=epsilon_i(3X_i-C),
    2^alpha_i Y_(i+1)=epsilon'_i(3Y_i-C).

Each row is followed through the complete existing half-word. Its total
reversal parity is odd; both rows return to their starting values. These
are actual shifts of one source, not separately chosen rational loops.
Every inverse phase remains the original positive odd integer.

The common S and ordinary inverse grid give X_i=Y_i mod4B, with both odd.
Thus X_i+Y_i=2 mod4 and is nonzero. Equality X_i=Y_i would repeat an
oriented ordinary pair. In the original scalar source this repeats a phase
after (s-r)n or (s-r)n+t, strictly between zero and its primitive rank 2t.
Therefore X_i-Y_i is nonzero as well.

There is a nonzero even number m of differing-flag columns in a full turn.
Evenness follows because each row has odd reversal parity. If there were
none, the two full affine maps would coincide, each with linear coefficient
-G. Their unique fixed point would make X=Y, a contradiction.

Group cyclically from just after one differing column through the next.
For group j write N_j,A_j for its length and total, and
g_j=3^N_j/2^A_j. Its two actual affine maps are F_j and -F_j:

    X_out=eta_j g_j X_in+e_j,
    Y_out=-eta_j g_j Y_in-e_j.

Common interior reversals are retained in eta_j and e_j. In particular
eta_j is the product of the first physical row's flags in this group.
For Delta=X-Y and Sigma=X+Y this gives the exact identities

    Sigma_(j+1)=eta_j g_j Delta_j,
    Delta_(j+1)=eta_j g_j Sigma_j+2e_j.                 (1)

## 2. The product identity proves PE for every pair

Multiply the first identity (1) around the full cyclic sequence of cuts.
The groups partition the existing half-word; hence product eta_j=-1 and
product g_j=G. Therefore

    product Sigma_j = -G product Delta_j,             (2)
    product (Delta_j Sigma_j)
        = -G (product Delta_j)^2 < 0.                 (3)

An odd number of the cut signs sign(X_j^2-Y_j^2) are negative. There are
evenly many cuts and none has sign zero, so there is also a positive cut.
The cyclic list consequently has at least two sign changes. Each is a
complete differing-flag group exchanging the order of the absolute values.

This proves more than PE: **every distinct pair of actual rows has at
least two complete group exchanges over the full half-word.** It applies
to odd k as well as even k and uses no absence of common reversals. The
naive order-permutation argument's cut-alignment gap is bypassed by (2),
not assumed away. Since G<1, (2) also forces |Sigma_j|<|Delta_j| at some
cut, so the two physical W values have opposite signs there.

The product proof needs odd row monodromy and nonzero sums and differences.
An arbitrary collection of words or freely assigned pair comparisons does
not supply these hypotheses. A rational changed-forcing construction may
test the algebra, but does not supply a forcing-one ordinary source.

## 3. Clocks and peak inequalities are available for every k

Since every Sigma_(j+1) has valuation one, (1) gives

    nu2(Delta_j)=A_j+1,
    U_j=Delta_j/2^(A_j+1) odd,
    V_j=Sigma_j/2 odd,
    V_(j+1)=eta_j 3^N_j U_j.                          (4)

At a differing final letter alpha, compare its mean immediately before
the letter with Delta_out. Exact next-cut spacing yields

    nu2(3V-C)=alpha+A_next >=2H+2.                    (5)

Let rho_j be the positive-forcing numerator of the group, and put
kappa_j=C rho_j/2^A_j. The actual signed offset obeys |e_j|<=kappa_j.
At an exchange, (1) has opposite-sign main and offset terms and gives

    |Delta_(j+1)|<2|e_j|,
    g_j|Sigma_j|<2|e_j|,
    kappa_j>2^A_next,
    kappa_j>g_j*3^N_prev.                             (6)

For f=1, kappa_j<(3/2)^N_j, using alpha>=H+1 at the final letter.
Thus the L2350 peak inequalities apply to these full-word pair groups
for every k. This is a change of scope with an explicit proof, not a
transfer of the old primitive-block group counts without justification.

Write d=den(W/C) for the original actual denominator. Inside each group
the actual normalized mean has a constant reduced odd denominator d_j|d,
prime to three. On the forcing-one source d_j|d|c. The signed mean
recurrence preserves d_j through common reversals. On normal segments,
v=V*d_j/C is an ordinary odd integer and satisfies

    2^alpha v_next=3v-d_j.

For even k and actual d>3, regrouping gamma^(k/2) into two actual halves retains the
L2354 exact denominator d and Q(d), as derived in the accompanying even-regrouping argument. For a general
pair followed around a full turn, m is even and the skip-two graph has
two components. Equations (2)--(5) do not identify d_j with d and do not
give Q(d_j). In particular odd k still cannot consume only Q-conditioned
U2. No claim that all the required mean denominators are proper is made.


[[theory/g0_cycles/L2362_all_repetition_pair_exchange/even_regrouping|Even regrouping preserves the actual denominator and root identities without requiring a primitive grouped block]].

The shared evidence checks 802 complete primitive changed-forcing sources, 4821 pair product identities and 42022 group clocks. Finite tests support the algebra but do not prove a uniform exclusion.
