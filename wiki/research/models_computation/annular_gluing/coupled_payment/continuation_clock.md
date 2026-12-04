---
name: research/models_computation/annular_gluing/coupled_payment/continuation_clock
title: "Continuation payment and the binary clock obligation"
desc: "A mixed bank extends once through a falling tail and one rise; exact renewal failures and a binary expanding language identify the remaining integer clock."
tags: []
sources: []
created: 2026-10-28T14:00:00Z
updated: 2026-12-04T03:10:46Z
---

# Continuation payment and the binary clock obligation

***

The target is that every positive integer reaches 1. This argument keeps
one actual odd original m throughout every exchange. Its all-prefix bank
is still open and C-equivalent. A restricted continuation theorem moves
the boundary of the paid path; it does not supply a whole-orbit clock.
All new results on this page are author-recorded, without independent
review or Lean warrant.

## Complete conditional sketch

Write 2^A_t*n_t=3^t*m+C_t, x_t=2^A_t/3^t, E_t=C_t/3^t,
S_t=x_t*n_t=m+E_t, D_t=2^A_t-C_t-3^t and j(n)=floor(log2 n).
The paired actual and comparison forms are

\[
 2^{A_t}(c_t+1)=3^t(c_0+1)+D_t,\qquad
 2^{A_t}(n_t-1)=3^t(m-1)-D_t.
\]

1. **Proved conditional lift:**
   [[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283]]
   realizes any integer reserve H_t>=S_t+x_t with decrement at least
   1+8*Delta j by compatible positive odd centers and exactly matched
   liabilities. An exchange has equal gross-mass and liability increments;
   its resultant adds no income.
2. **[GAP 1]:** construct a finite original-dependent reserve satisfying
   that interface on every native prefix, including cycles, censored paths,
   unfinished climbs and terminal liabilities. This is the global open
   link, not a strictly weaker keystone.
3. **Proved conditional consumer:** V=8j+H decreases at least once per
   native step. On finite charts and climbs the L5000 cardinality escrow
   beta and signed debit telescope, with each endpoint liability included.
   The [[research/models_computation/annular_gluing/coupled_payment/mixed_motifs|complete clock consumer]]
   enlarges a finite actual clock into a mass-solvent bank. Conversely,
   all-prefix solvency bounds t and proves termination. Even originals
   first divide to an odd original.
4. **[GAP 2, MC2]:** every complete initial mixed word f=12, g=1122 of
   weight h=#f+2#g should satisfy m+5>=2^h. The
   [[theory/models_computation/annular_gluing/L9303_signed_source_reconstruction/_index|signed height-box supplier]]
   is equivalent to this bound. The
   [[theory/models_computation/annular_gluing/L9305_mixed_motif_finite_clock/_index|finite theorem]]
   covers weights through 84 and every original m+5<2^84, but no uniform
   exclusion follows from that computation.
5. **Proved conditional domain:** assuming MC2 on the actual initial
   prefixes, [[theory/models_computation/annular_gluing/L9304_mixed_motif_payment/_index|L9304]]
   prices the mixed path through its first incompatible edge.
   [[theory/models_computation/annular_gluing/L9306_mixed_falling_continuation/_index|L9306]]
   extends one bank, chosen at m, through the following falling tail and
   one rising edge, stopping earlier if 1 is reached.
6. **[GAP 3]:** continue beyond that last paid rise without replenishment.
   The automatic sufficient-certificate rule is refuted below. The cubic
   first-descent supplier and its censored extension remain open; they
   are not premises of L9306.
7. **[GAP 4, GE_bin]:** exclude one positive integer whose shortcut parity
   word is an infinite concatenation of 1101110 and 1110110. The binary
   block language below has bounded mass and bounded total positive reserve
   variation, yet an infinite such path would have an unbounded time bill.
   Every proposed supplier for GAP 1 must exclude this case.

The [[research/models_computation/annular_gluing/coupled_payment/real_windows|real-window route]]
is an additional attempted supplier for qualitative mixed termination.
Its positive-real exclusion is open and it does not cover arbitrary paths
after a mixed exit. The alternatives CP, censored CP/CCP, GSC3 and WC keep
the exact open scopes in the
[[research/models_computation/annular_gluing/coupled_payment/return_interactions|cubic interaction sketch]]
and [[research/models_computation/annular_gluing/coupled_payment/structured_payment|structured-payment sketch]].

## A carried falling reserve

The full proof is on
[[theory/models_computation/annular_gluing/L9306_mixed_falling_continuation/_proof|L9306]].
Its essential original-dependent quantity is

\[
 W_t=x_t(n_t-1)=m-1-D_t/3^t,\qquad
 W_{t+1}-W_t=x_t(4-2^a)/3.
\]

Thus W is nonincreasing on a falling interval a>=2. If its mixed-exit
endpoint is q>1, with original scale lambda, then W=lambda(q-1)<m+5.
Nonterminal tail mass is at most 2W, and a terminal falling edge has
mass at most (8/3)W. The optional valuation-1 edge preserves x(n+1).
Three falling edges decrease the integer height by at least one; any
falling prefix costs at most 2 extra units in t+8j, and the one rise
adds at most 9. Consequently

\[
 K=3(m+5)+12\operatorname{bitlength}(m+5)+36,
 \qquad H_t=K-t-8j(n_t)
\]

pays that entire stopped continuation. There is no division by n-1 at
the terminal state. A maximal climb extending past the paid rise is outside
the theorem.

The exact tests include the 30 fixed originals 27, 41,
(2^(6k+2)-13)/9 for 1<=k<=24, and the least residues -19/11 modulo
2^d for d=8,16,32,64. They also include all 4095 odd 3<=m<8192:
128 hit 1 inside the paid path, 3967 stop at the paid rise, and the
longest falling tail has nine edges. These are construction tests of the
parameterized proof, not a convergence theorem for that finite range.

## Failed renewal and its remaining repair

At a later state n reached at time s and actual scale lambda, a sufficient
reuse of the same local construction would require

\[
 K_{\rm original}\ge s+3\lambda(n+5)
             +12\operatorname{bitlength}(n+5)+36.
\]

The clock is not multiplied by lambda. Each actual step still costs one.
[[theory/models_computation/annular_gluing/L9311_mixed_bank_renewal/_index|L9311]]
refutes this rule at 9->7->11: K=126 but the right side is 422/3.
Keeping the old bitlength allowance still gives 386/3>126. The exact
scan finds 3918 sufficient-certificate failures among the 4095 sources.
These failures do not show insolvency of K on the subsequent actual orbit;
the certificate has not been shown necessary.

Moving renewal to an actual record low would instead need the still-open
finite cubic price and censored continuation input. An estimate for the
positive increments 2x/3, together with a clock estimate and replacement
mass, remains required. The binary language shows why the positive-increment
estimate alone does not carry this link.

## Binary expanding blocks and the unpaid clock

Let M0=1101110 and M1=1110110, with 1 meaning odd under the shortcut map.
Their exact native data are

| Block | Odd valuations | Affine map |
| --- | --- | --- |
| M0 | 1,2,1,1,2 | 128n'=243n+287 |
| M1 | 1,1,2,1,2 | 128n'=243n+251 |

Every odd state inside a block is above its block source. At block h,
x=alpha^h with alpha=128/243, and
[[theory/models_computation/annular_gluing/L9307_binary_macro_reserve_bounds/_index|L9307]]
proves

\[
 \frac{251}{115}(1-\alpha^h)\le E_{5h}
 \le\frac{287}{115}(1-\alpha^h),\qquad
 S_{5h}+x_{5h}<m+\frac{287}{115},
\]

\[
 \sum_{t<5h}\max(W_{t+1}-W_t,0)
 =E_{5h}+1-\alpha^h<\frac{402}{115}.
\]

These inequalities are favorable for mass and variation but leave at
least 5h elapsed units. Arbitrarily long finite words have positive
integral realizers. An infinite word from one positive integer would
diverge; whether such an integer exists is the open
[[theory/models_computation/L9568_binary_macro_exclusion/_index|GE_bin target]].

For at least two binary blocks, the initial f/g parser exits at odd time
6 if the first block is M0 and at time 4 if it is M1. The L9306 extension
stops by time 8. Its local clock therefore does not pay an arbitrary
binary continuation.

The exact tests replay all 256 length-eight binary words, repeated M0
and M1 at lengths 2,4,8,16,32,64, and the retained 18-block fixture from
14038596381612258492094717403681371. Each uses one unchanged original.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/_index|restricted rational-base dictionary]]
identifies the same arithmetic obligation:

~~~text
128y'=243y+115epsilon,
y>0, y=106 mod 115,
y'=ceil(243y/128), restricted to y mod 128 in {0,127}.
~~~

Its least positive surviving integer must tend to infinity with the
required duration. No real-only carry bound, separate CRT original or
eventually periodic rational example supplies that fixed-integer exclusion.

## A failed joint affine construction

Even an arbitrary original offset cannot repair fixed affine drift.
For R_t=a(m)+uS_t+vW_t+wx_t with fixed real u,v,w, the drop on block h
with intercept b is

\[
 R_{5h}-R_{5h+5}
 =\frac{\alpha^h}{243}\{-ub-v(b+115)+115w\}.
\]

This tends to zero along repeated M0 blocks, whereas each block costs
at least 5. The finite integral realizers give an unconditional
[[theory/models_computation/annular_gluing/L9312_fixed_affine_exchange_payment/_index|refutation of this coefficient class]].
For u=v=-1,w=24 and m=21083, the second block 40027->75991 drops only
265088/59049 while costing 13. The offset a(m) cancels.

Source-dependent coefficients, nonlinear terms and a clock term with a
proved solvency bound are outside this refutation. The missing repair is
a source-sensitive integer clock; the coupled frame has not been refuted.

The [[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/_index|binary integer-clock construction]]
retains this source dependence explicitly. Its quantitative supplier GH
(L9313) is open; exact minimization proves it only through 41 signed steps
(L9314). Three fixed digit-bank constructions fail by exact native duals
(L9315), including ordered windows of widths 4 and 8. Conditional on GH,
one explicit original bank pays the binary exit, its following falling
tail and one rise (L9316). Uniform separation of the native constant from
the correlated modular half sums remains the missing arithmetic input;
arbitrary continuation after that paid rise remains a separate gap.

## Controls and next mathematical input

The same numerical K cannot pay unbounded repetitions of native cycles:

| Map and original | One-lap D | K | Complete laps | Clock t+8j |
| --- | --- | --- | --- | --- |
| 3n-1, 5 | 4 | 114 | 50 | 116 |
| 3n-1, 17 | 2224 | 162 | 19 | 165 |
| 5n+1, 13 | -36 | 150 | 43 | 153 |
| 5n+1, 17 | -48 | 162 | 44 | 164 |

Their nonzero D values do not supply income. The signed ternary binary
block formulas have intercepts -287,-251; the quinary formulas instead
have multiplier 3125 and intercepts 1187,1087. The argument uses neither
a sign-independent termination inference nor skip-free quinary jumps.

The next substantive link is a uniform estimate tying native integer
compatibility to elapsed time, including GE_bin, while keeping the same
original across every return. Enlarging a finite table or paying another
stopped interval with a fresh bank would leave that distance unchanged.
