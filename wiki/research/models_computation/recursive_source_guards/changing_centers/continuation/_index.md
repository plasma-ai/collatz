---
name: research/models_computation/recursive_source_guards/changing_centers/continuation
desc: "Conditional relative-bank payment, failed absolute charges, exact native guards, and the open binary-block exclusion obligation."
tags: []
sources: []
created: "2026-10-28T15:30:00Z"
updated: 2026-10-28T20:22:49Z
---

# research/models_computation/recursive_source_guards/changing_centers/continuation

[[research/models_computation/recursive_source_guards/changing_centers/_index|..]]

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/_index|coupling/]]: Haar absorption and density-one affordable payment, native reverse certificates, and the remaining prescribed-integer gap.

[[research/models_computation/recursive_source_guards/changing_centers/continuation/evidence/_index|evidence/]]: Exact finite witnesses for L10008-L10011 and the continuation repairs; no universal bank-height or integer-exclusion claim is tested.

[[research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits/_index|payment_limits/]]: Formal-cover and formal-capture limits, actual positive-carry donor exits, and the precise open cumulative-charge and joint-bank bounds.

[[research/models_computation/recursive_source_guards/changing_centers/continuation/repairs|repairs]]: Exact scope of the trap, rational-height, finite-length, and positive-carry repairs, including an actual return and exit with unchanged original price.

***

## Conditional C argument

The target is eventual arrival at 1 for every positive integer, by strong
induction on its canonical rank. No whole-conjecture proof or refutation
is claimed. All closed claims here are author-recorded tier 0.

Write O(x)=(3x+1)/2 on odd x and E(x)=x/2 on even x. The supplied
positive-original chart is

    A=121033243190+125524238436*j,
    N=181549864782+188286357654*j=3A/2-3,  j>=0,
    x_0=3^A-10, reached at original clock N+36,
    2^(N-1)<R<2^N.

[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies this chart and original rank]].
The stronger lower estimate follows directly from its original
K=(2^(N+6)+17)/3^23, n=2^30 K-5 and R=n+1:
the leading coefficient is 2^36/3^23>2/3 and N is large.
Neither R nor A is reset at an exit or chart change.

| Link | Standing and exact input |
| --- | --- |
| Canonical induction | Conditional consumer: a native merger with an originally cheaper positive head, or a source rank descent, pays under H(R). |
| General entry | Open. L5511 supplies only the displayed family. Direct arbitrary entry at x=27,z=37,A=0 would require rank 74>28. |
| First shadow | [[theory/models_computation/source_elimination/L10000_center_family_shadow_bound/_index|L10000]] bounds the first resonant shadow and retains the excluded A=2 negative source. |
| Finitely many changing centers | [[theory/models_computation/source_elimination/L10004_changing_center_transport/_index|L10004]] gives original-preserving bounds; their universal cumulative payment is open. |
| Pointwise finite floor crossing | Open for every prescribed j. The candidate 2^b<=A^32 is neither proved nor refuted. |
| Finite crossing to positive carry | L10004 gives a conditional quantitative bound; positive carry does not imply capture. |
| Absolute height cap | [[theory/models_computation/source_elimination/L10009_positive_height_cap/_index|L10009 refutes H_t<=A^32 before formal capture]]. |
| Relative-bank consumer | [[theory/models_computation/source_elimination/L10010_relative_bank_coverage/_index|L10010 proves a replacement sufficient implication]], without assuming floor crossing or carry positivity. |
| Relative-bank upper bound | Open: prove recurrent min F<R-1 or an upper rate min H<=K*3^(gamma*t), gamma<1/8, for each prescribed original. |
| Haar absorption | [[theory/models_computation/source_elimination/L10016_haar_affine_absorption/_index|L10016 proves qualitative affine absorption and density-one originally affordable merger]] in the parameter j. A prescribed integer may still be exceptional. |
| Actual reverse payment | Forty-seven retained native ancestors pay at the original clock-34 meeting; an unbounded-excursion supplier remains open. [[theory/models_computation/source_elimination/L10017_mixed_finite_guard_obstruction/_index|L10017 obstructs finite mixed local catalogues]], not parameter-dependent payment. |
| Block exclusions | [[theory/models_computation/source_elimination/L10012_binary_block_exclusion/_index|GE_bin]], [[theory/models_computation/source_elimination/L10019_nine_eighths_block_exclusion/_index|GE_9/8]] and [[theory/models_computation/source_elimination/L10020_long_block_exclusion/_index|GE_2187/2048]] are additional open obligations, not free premises. |
| Universal coverage | Open. Guarded payments do not exhaust this family or provide general entry. The complete original-priced supplier remains C-equivalent; no strictly weaker keystone is confirmed. |

## The relative-bank replacement

Freeze the finite affordable bank z_B=3^B-1, 1<=B<N-1; the heads
2^B-1 have ranks 2^B<R. At equal terminal clocks keep

    e_B=B-A+o_(B,t)-o_t,
    u_B=3^max(-e_B,0), v_B=3^max(e_B,0),
    u_B*z_(B,t)=v_B*x_t+c_B,
    F_B=(2u_B-c_B)/v_B, H_B=max(u_B,v_B,|c_B|,1).

The relation uses actual native carries for one positive original.
L10010 allows switches within this already priced finite bank and needs
no estimate on the last donor's settling time. Its upper-bound premise
remains substantial: the local recurrence only gives H'_B<=3H_B and
therefore min H<=7*3^t from d=-1. That rate is much too large.

A concrete sufficient next target is min H<=A^32*3^(t/9) at arbitrarily
late unpaid times. Its stronger bounded version passed the full finite
windows of twelve fixed originals with sub-bank -128<=d<=128. Those
sub-bank minima are upper bounds on the full-bank minima, not equalities
asserted for the full bank.

| Fixed input | Recorded payment (t,d) | Maximum sub-bank minimum H | Changes of minimizing d |
| --- | --- | --- | --- |
| j=0 | (226,-3) | 622 | 31 |
| j=68 | (2536,-59) | 252073 | 71 |
| h=64 hole lift | (87,-35) | 81 | 17 |
| long guarded original | (3489,15) | 5277389126631445 | 189 |

The other eight inputs, all words, and exact peak states are in the
[evidence](evidence/_index.md). The full sub-bank is affordable for
every j in this progression. Also 3A^32+1<2^(N-1): for A>=512,
A^32<2^A, since 512^32=2^288<2^512 and
(1+1/A)^32<sum_(k>=0)(32/A)^k<=16/15<2; here N-1>A+2.
None of these finite tests supplies a uniform upper bound.

These finite windows precede settlement of the entire donor bank. The
[[research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits/_index|payment-scope analysis]]
shows exactly where the settled value estimate applies, retains three
actual cheap-donor departures, and derives the two-center signed charge.
It does not refute the joint-bank upper-bound candidate.

## Failed premises and viable next input

[[theory/models_computation/source_elimination/L10008_one_child_capture/_index|The one-child steering premise is false]],
but backward all-branch closure gives a valid finite trap. A new
post-exit grammar hole excludes an exponent-independent uniform trap
depth; [the repair analysis](repairs.md) explains why an A-dependent
charge is still open. [[theory/models_computation/source_elimination/L10007_rational_separation_blockers/_index|The rational-separation barrier]]
is explicitly 2-adic, even when localized through an actual first exit.
It does not erase the required identity Y=3^A.

For one relative pair put r=u/v and F=(2u-c)/v. Its native updates are

    (p,q)=(0,0): F'=F/2+r;       (0,1): F'=F/2-r/2;
          (1,0): F'=3F/2+3r+1/2; (1,1): F'=3F/2-3r/2+1/2.

Thus F alone is insufficient. For the actual positive pair
x=2*3^m+1, z=4, u=3^m, v=1, c=2*3^m-1, initially F=1, whereas
the native O/E step gives F'=3^(m+1)+2. This refutes a scalar invariant,
not the full originally affordable bank. Its initial minimum 7 also
becomes 10 after the first O, so monotone decrease of the minimum is false.

Joint interpolation by ordered slopes fails too. At j=0, clock 6,
the source word is OOOOEE; donors d=-8 and -7 have words EEEOOO
and EOEEEE, respectively, and states (-9,38455) and (-10,-911).
Increasing d decreases e. Their exponents are 14 and 15 modulo 16,
with powers of 3 equal to 57 and 43 modulo 64. For odd B the two
terminals with exponents B and B+1 do merge at clock two (EO and EE),
but folding those adjacent pairs does not restore monotone slope order.

The next input is a joint recurrence or return inequality that exploits
the common integer 3^A and actual carries, with growth below the proved
1/8 threshold. The scalar, monotone-minimum, and slope-order shortcuts
above cannot supply it. The first finite test survives; the route is open.

The purely formal supplier has two further limits.
[[theory/models_computation/source_elimination/L10014_finite_formal_guard_obstruction/_index|No finite clopen formal guard cover exhausts all original parameters]].
[[theory/models_computation/source_elimination/L10013_positive_bank_formal_nonmerger/_index|The terminating source 71 never formally merges with any positive power donor]],
despite eventual positive carry. That example is outside L5511 and pays
earlier by rank. These results preserve literal merger and rank descent
as alternatives; the unpaid original-priced supplier remains open.

The [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/_index|affine coupling analysis]]
proves the qualitative Haar recurrence input and specializes it to a
natural-density-one set of parameters using just d=1. It retains the
priced exceptional set N_(D_j), D_j={d:1<=A+d<N-1}; replacing it by the
unrestricted offset set loses affordability. Its Lyapunov drift is an
expectation, and actual j=0 gives a nonmonotone step. The live deterministic
rate candidate above is neither supplied nor refuted by that argument.

The same analysis supplies actual smaller positive ancestors at an early
original meeting. A finite inverse catalogue, even combined with finitely
many binary formal guards, cannot cover all parameters. The exact inverse
cut proving this obstruction does not prohibit unbounded, parameter-dependent
words or a later native meeting. Original price remains frozen throughout.

## GE_bin and the scope of the C route

[[theory/models_computation/source_elimination/L10011_binary_block_reduction/_index|The exact integer reduction]]
turns a hypothetical positive path in {1101110,1110110} infinitely into
the two-residue map on h=106 modulo 115. A candidate least-lift bound
m_n>=2^n passes depths 4, 8 and 12; an all-depth lower bound tending
to infinity remains missing. Every finite block word has a positive
lift, while eventually periodic infinite words cannot be positive.

If such a source entered an affordable chart and H(R) held, then after
all bank donors settled, each 14 source steps would have ten O while
each donor had seven. Thus at block boundaries

    e_B(t_0+14n)=e_B(t_0)-3n,
    min H_B(t_0+14n)>=3^(3n-max_B e_B(t_0))

for all large n. Also F_B=x+(u_B/v_B)*(2-z_B)>=x tends to infinity.
Hence the proposed cover would exclude the path if proved in scope;
the consumer does not prove that cover, and general entry is separate.
The missing aperiodic positive-integer exclusion remains explicitly open.

[[theory/models_computation/source_elimination/L10015_binary_block_repetition/_index|The repeated-factor bound]]
forces conditional factor complexity at least
log(128)/log(243/128) times the word length asymptotically. The
[[research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits/binary_avoidance|binary-avoidance analysis]]
records the strict-window converse, the published width threshold and
all-depth gap after finite enumeration through depth 16.

Two further necessary block exclusions are retained in
[[theory/models_computation/source_elimination/L10019_nine_eighths_block_exclusion/_index|L10019]]
and [[theory/models_computation/source_elimination/L10020_long_block_exclusion/_index|L10020]].
[[theory/models_computation/source_elimination/L10018_additional_block_reductions/_index|L10018 proves their exact positive-integer conjugacies]],
finite lifts, periodic exclusion and the elementary one-way generalized
Z-number bridge. Their positive aperiodic cases remain open; neither is
embedded into the L5511 family. Thus the full C supplier must account for
all three obligations in addition to its special-family payment argument.

## Controls and integrality

The proofs use one fixed positive source and a fixed finite collection
of positive integer donors. All donors retain ranks below the same R.
No future bit is chosen, and no independent finite lifts are joined into
an infinite survivor. The 3x-1 and 5x+1 cycles in L10010 defeat generic
global conclusions from the shared affine identities. The
[additional repairs](repairs.md) record the sign and shifted-coordinate
differences in the older E-sum route.
