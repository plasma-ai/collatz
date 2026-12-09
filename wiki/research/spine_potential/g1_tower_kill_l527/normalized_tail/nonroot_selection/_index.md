---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection
desc: "Complete odd cancellation and actual-bank nonroot selection leave a cofinal arithmetic estimate across normal-cut episodes of one H1 source."
tags: []
sources: []
created: 2026-10-28T01:20:00Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/evidence/_index|evidence/]]: Exact finite source-packet, signed-transfer, nonroot-selection and certificate-scope checks, including both controls and full-prefix modifications.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/_index|full_prefix/]]: Complete contact content and filtered full-tail recovery retain the exact bank and prefix, with the cofinal H1 size estimate open.

***

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527]],
exclusion of a positive integer orbit whose depths tend to infinity
along recurrent present-dominated times. The arithmetic mechanism is
the complete full-source contact lattice. Its cofinal size bound is
open. The finite identities and calibrations below are author-recorded;
none constitutes a whole-target proof or an independent review.

## Full argument and exact missing input

1. Fix one hypothetical actual positive-three H1 orbit and its original
   bank \(Y=x_0+1\). Keep every even gap, including an initial gap:
   \(f_m=2^{J_{m-1}}(2^{e_m}-1)\),
   \(J_m=\sum_{i\le m}e_i\), \(J_{-1}=0\).
   The full dyadic source has \(\beta=-f(2/3)=Y\).
   [[theory/g1_tower/L3349_weighted_pade_h1_reduction/_index|L3349 supplies cofinal normal orders and the actual-integer source estimate]]
   \(S_n=\sum_{m\le n}f_m(2/3)^m=O_Y(n+1)\).
   Its use of distinct positive integer states is essential.
2. At a normal order \(n\), keep every \(P\) of degree at most
   \(n\) with \(C=[Pf]_{\le n}\) and
   \([Pf]_k=0\) for \(n<k<2n\). Take the full integer image
   \(3^n(P(2/3),C(2/3))\), saturate by all odd integers, and
   charge its unique lift in weights \(2^j3^{n-j}\). Denote this
   rank-two metric lattice by \((\Lambda_n,Q_n)\).
3. [[theory/g1_tower/L3379_positive_bank_guard_gap/_index|L3379 computes the exact minimum]]
   \(\nu_n(Y)=\min\{\|w\|_{Q_n}:w\in\Lambda_n,
   Yw_1+w_2\ne0\}\). This keeps the actual-bank root test. It
   allows other integer roots and imposes no prescribed unit value.
4. Every residual term of degree \(k\ge2n\) uses a source index
   at least \(n\), and hence has the common factor
   \(2^{J_{n-1}}\). Odd denominators preserve the congruence, so
   \(Yw_1+w_2\equiv0\pmod{2^{E_n}}\),
   \(E_n=2n+J_{n-1}\), as in
   [[theory/g1_tower/L3350_root_pinned_quotient/_index|L3350]].
   For the weighted lift coordinates \(z_j\), its value is
   \(\sum_j z_j(Y+S_{n-j})\). Positivity and Cauchy--Schwarz give

   \[
   \nu_n(Y)\ge
   \frac{2^{2n+J_{n-1}}}{(Y+S_n)\sqrt{n+1}}.        \tag{N-LB}
   \]

5. **[GAP]** Prove for that same source, at cofinally many normal orders,

   \[
   \log_2\frac{\nu_n(Y)}{3^n2^{J_{n-1}}}
      \le\frac25n+o(n).                            \tag{N-U}
   \]

   The lower rate in (N-LB) is \(2-\log_2 3>2/5\), with only
   \(O_Y(\log n)\) loss, so (N-U) would contradict it. The estimate
   is weaker than imposing the same bound on the prime-guard minimum.
   No proof of (N-U) is claimed. As a universal conditional assertion
   on actual H1 orbits, it is target-equivalent by vacuity, not an
   independently confirmed strictly weaker keystone.

Even common image content lowers both cost and precision; it gives
no free gain. A minimizer has no odd common divisor, but the complete
odd content of its lift is still part of the construction. Image index,
the displayed uniform precision, and exact valuation of a selected
value are distinct quantities.

## Why the two calibrations matter

The empty-prefix family of
[[theory/g1_tower/L3352_bounded_source_area_family/_index|L3352]]
has \(f=q^n+bq^{n+1}\), \(b=2(2^g-1)\), modulo \(q^{2n}\).
Its basis is
\((\sum_{j<n}(-bq)^j,q^n)\), \((q^n,0)\), with determinant
\(-4^n\). These coefficient lifts are orthogonal. The first image
has slope divisible by the odd prime \(a\) and intercept \(2^n\);
the second is \((2^n,0)\). Thus the exact prime-guard minimum is

\[
 \mu_n^2=a^{2n}\sum_{j<n}(2b/a)^{2j}.                \tag{3}
\]

Indeed the first basis coefficient must be a nonzero integer modulo
\(a\), and the second a multiple of \(a\), so the minimum uses
coefficients \(\pm1,0\). At
\(g=\lfloor n\log_2(3/2)\rfloor-2\), the normalized logarithm
is \(\log_2(3/2)n^2+O(n)\). This is a finite prefix for each
\(n\); all its positive integer realizers have \(Y\ge2^n\).
It does not refute a cofinal estimate at one bank.

An earlier nonzero source coefficient changes the complete odd divisor.
[[theory/g1_tower/L3378_prefix_contact_cancellation/_index|L3378 determines it exactly]]:
for \(A=2^e-1,B=2^e,z=-2(2^g-1)\),
\(f=\eta(Aq+Bq^n-Bzq^{n+1})\), the entire odd index is
\(|1+(A/B)z^{n-1}|\). Division by it yields the explicit image
\(2^nB(a,2\eta A)\), with weighted one-norm at most
\(51B2^n\) when \(a=3\). Hence the large empty-prefix cost
cannot be extrapolated without recomputing the complete odd divisor.
The primitive result is an old prefix form, so this repairs an
obstruction without proving a fresh cofinal supplier.

The prime guard introduces a second avoidable cost. At
\(e=2,g=1,a=3,\eta=1\), L3379 proves for every \(n\ge6\)
and every \(Y\ge2\) that

\[
 \nu_n(Y)\le68\,2^n,\qquad
 \mu_n\ge(3/\sqrt{50})3^n.
\]

The short direction has root \(-2\). Excluding this negative root
is unnecessary for the specified positive bank. This proves an
exponential gap between the two finite optimizations.

## Signed transport and complete normal-cut episodes

The signed root transport of
[[theory/g1_tower/L3351_source_root_cofactors/_index|L3351]]
retains the full correction and its cross term. The
[exact checks](evidence/_index.md) apply it at cuts \(1,n-1,n\)
of the early-deposit family. For \(e=1,n=24,g=12,Y=8\),
the logarithms of unit-root norms are approximately
\(4.145,277.363,4.224\). The first cross term is positive and
the second negative; the final complete odd factor has about
\(297.992\) bits.

There is also a verified positive finite realizer,
\(Y=42275737051972938410\). Its three root-norm logarithms are
approximately \(66.281,339.444,66.301\), and all root multipliers
are one. The checker reconstructs the bank from the complete prefix
residue and reruns every prescribed step of the integer map.
These numbers are diagnostics for exact rational identities, not
asymptotic evidence about that orbit's future.

Thus bounding each jump after discarding its sign, or multiplying
worst jump costs, loses the cancellation carried by the complete odd
divisor. The live idea is to estimate the minimum over an entire
normal-cut episode **after** saturation. For a reduced basis with
first vector a bank root, the exact remaining expression is

\[
 \nu_n(Y)^2=
 \frac{d_n^2+\langle b_1,b_2\rangle^2}{\lambda_1^2},
 \qquad |\langle b_1,b_2\rangle|\le\lambda_1^2/2.
\]

Here \(d_n\) is the unrestricted lattice area. When the first
vector is nonroot, \(\nu_n(Y)=\lambda_1\). Both cases must be
controlled jointly with the odd divisor; area alone is insufficient.

## First tests with a retained irregular prefix

At the actual seed \(27\), the first unrestricted vectors at
orders \(8,16,24,32\) have direction \((-1,28)\), the bank
root. Selecting a nonroot still needs the second minimum; the
normalized logarithms at \(16,24,32\) are approximately
\(7.274,12.370,23.557\). No actual bank is excluded. Signed
periodic examples lose normal rank and are not treated as normal.

A separate test retains every coefficient through odd ordinal
\(r\) of actual seeds \(9\) and \(27\), then inserts the late
packet at \(n,n+1\). It tests \(r=8\) and \(r=n/2\), at
\(n=16,24,32,48\). At \(n=48\), the normalized nonroot
logarithms for seed \(27\) are about \(-15.510\) for \(r=8\)
and \(-16.131\) for \(r=24\); seed \(9,r=24\) gives
\(-28.008\). These are formal modified continuations, not the
actual orbits. Each positive certificate is checked with exact
rational inequalities and a full-residue mismatch at the proposed bank.

The additional source coefficients change the complete geometric
recurrence. [[theory/g1_tower/L3891_full_prefix_packets/_index|L3891 gives its all-overlap signed expansion]],
including a legal zero-derivative branch with no odd dividend and a
sparse contact repair. These packets are still calibrations:
[[theory/g1_tower/L3892_full_tail_schur/_index|an actual H1 window must eventually contain a later deposit beyond \(n+1\)]].

The full-source replacement is a Schur system retaining every later
coefficient, followed by
[[theory/g1_tower/L3894_filtered_tail_boundary/_index|a paid inverse filter with its boundary and complete inverse recovery]].
[[theory/g1_tower/L3893_formal_inverse_growth/_index|Formal H1 words refute an inverse-only bound and its fixed-factor repair]].
The missing estimate must jointly control the full odd divisor,
signed recovery and actual-bank nonroot direction over cofinal
episodes, including possible zero pivots.
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/sketch|The full-prefix sketch states this attempt, its exact gaps and its tested repairs]].

## Scope and controls

The prescribed unit-value family \(Yu+v=2^E\) always has paid
ratio \(\Pi D/2^E\ge1\); a strict-margin member cannot be
exhibited there. This algebraic ceiling does not prohibit an
independently proved actual-H1 estimate contradicting the ceiling,
and it does not cover every word-first nonunit image. Finite-valued
polynomial margins are also stronger than bank-specific exclusion:
a certificate may vanish at \(\beta\) while remaining nonzero at
the proposed bank. The present nonroot selection retains that option.

Changing to \(3x-1\) changes the packet's short direction to
\((1,-2)\), whose root \(Y=2\) is positive. The positive-bank
argument then fails at exactly that root. For \(5x+1\), chart
banks satisfy \(Y=3x+1\equiv1\pmod3\), and
\(2-\log_2 5<0\), so the positive-three rate contradiction
does not transport. The signed map uses absolute source prices;
its cycles do not inherit the positive-three H1 price premise.

The original nonlinear moment family, normalized affine tails,
mixed current windows and this full contact kernel are separate.
The root-specific \(p=29,m=7\) defect, reduced-neighbor example
\(C_7=2059\), all-order specialized gcd gaps and admissible-root
test remain in force. In the original calibration keep
\(\Delta(s)=9(s-7)/4096\), reset \(M=1,Y=8,s=7\).
Negative finite margins do not refute L1467 or the cofinal input above.
