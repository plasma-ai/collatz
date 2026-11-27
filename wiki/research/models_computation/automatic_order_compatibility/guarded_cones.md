---
name: research/models_computation/automatic_order_compatibility/guarded_cones
title: "A guarded rewrite and its finite suffix cones"
desc: "Exact carry reachability yields six suffix labels and finite matrix-row conditions sufficient for a global natural rank; existence remains open."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T08:54:53Z
---

# A guarded rewrite and its finite suffix cones

***

Start at value one at the left marker. Binary symbols \(f,t\) act by
\(2x,2x+1\); symbols \(0,1,2\) act by \(3x,3x+1,3x+2\).
The right marker ends the word. The empty interior represents one and is
halted. Use the carry rules

\[
 f0\to0f,\ f1\to0t,\ f2\to1f,\quad
 t0\to1t,\ t1\to2f,\ t2\to2t,
\]

the left-boundary rules \(<0\to<t\), \(<1\to<ff\), \(<2\to<ft\),
and right-boundary dynamic rules \(f>\to>\), \(t>\to2>\).
This alphabet and rule system occur in section 3.2 of
[[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu, Aaronson and Heule]].
The canonical-domain argument here is re-derived. No theorem about
termination on arbitrary untyped words is imported.

Every auxiliary rule preserves the represented ordinary integer. If
\(t(w)\) counts ternary symbols and \(I(w)\) counts pairs with a binary
symbol before a ternary symbol, then \((t,I)\) decreases lexicographically on auxiliary
rules. Every auxiliary normal form is pure binary, hence uniquely
determined by the represented value. Completely normalizing between
dynamic steps therefore simulates exactly the halted shortcut map.
The strategy terminates on every binary input if and only if the target
does. This equivalence supplies no termination theorem by itself.

On the strategy, the intermediate states contain one ternary symbol and
represent two modulo three, exactly by
[[theory/models_computation/L7702_exact_carry_phase_language/_index|L7702]].
Thus the entire permitted language is pure binary words plus this exact
one-ternary carry language. A value-preserving auxiliary move is justified
on the very same integer, not on a different witness with the same residue.

## A finite sufficient certificate

Choose a finite dimension \(d\), a nonnegative integral seed
\(a=(a_1,\ldots,a_d,1)^T\), and nonnegative integral homogeneous affine
matrices \(M_s\) of size \(d+1\) for the five symbols. Their last row
is \((0,\ldots,0,1)\). For a word \(w=s_1\cdots s_l\), define
\(M_w=M_{s_l}\cdots M_{s_1}\).

A binary suffix \(V\) of length \(j\) and value \(v\) has label

\[
 g_V(x)=\alpha x+\beta\pmod3,\qquad
 (\alpha,\beta)=(2^j\bmod3,v\bmod3).
\]

There are six labels. The digit \(d_0\) immediately preceding this
suffix is permitted precisely when \(g_V(d_0)=2\). At each label choose
finitely many nonnegative rows \(r_{g,h}\), generating a cone \(C_g\).
Choose the terminal row \(r_0\) among the generators for the identity
label; requiring membership instead would also suffice. Impose:

1. **Suffix closure.** For each binary bit \(e\) and each generator,
   \(r_{g,h}M_e=\sum_k c_{g,h,e,k}r_{g\circ(2x+e),k}\), with
   nonnegative coefficients. Exact rational coefficients suffice here;
   the implemented finite search uses integers.
2. **Guarded carry.** For \(ed_0\to d'e'\), require
   \(r_{g,h}(M_{d_0}M_e-M_{e'}M_{d'})\ge0\) coordinatewise only
   when \(g(d_0)=2\).
3. **Boundary.** For \(<d_0\to<B(d_0)\), where \(B(d_0)\) is
   the binary representation of \(3+d_0\) after its leading one,
   require \(r_{g,h}(M_{d_0}-M_{B(d_0)})a\ge0\) when \(g(d_0)=2\).
4. **Dynamic payment.** Require \(r_0(M_f-I)\ge0\) and
   \(r_0(M_t-M_2)\ge0\) coordinatewise, with the last coordinate
   strictly positive in at least one of these differences.

These finite conditions give the natural-valued measure
\(\Phi(w)=r_0M_wa\). By induction on prepending suffix bits,
\(r_0M_V\in C_{g_V}\). On an auxiliary rewrite, its actual suffix
therefore lies in the correct cone; the guarded inequalities apply to
its actual prefix, a nonnegative vector. Boundary inequalities use the
same seed. Every dynamic step is weak and every step of the chosen kind
strictly lowers \(\Phi\), since the last affine coordinate is one.

An infinite positive shortcut trajectory cannot have an all-even tail.
Nor can it have an all-odd tail: \(O^j(n)+1=3^j(n+1)/2^j\) would
require the fixed positive integer \(n+1\) to be divisible by
arbitrarily high powers of two. Hence an infinite trajectory uses each
dynamic kind infinitely often, contradicting the natural rank. A solution
of these finite conditions would prove the target. **Open link:** no
full-system solution is known here, and no theorem proves that one must
exist if the target holds. This is not a claimed weaker keystone.

## Two explicit subsystem certificates

For the odd-only subsystem take dimension one, seed one, terminal value
\(x\), and

\[
 M_f(x)=0,\quad M_t(x)=x+1,\quad M_0(x)=M_1(x)=0,\quad M_2(x)=x.
\]

Each cone has row \((0,1)\) and row \((1,0)\) if \(g(2)=2\),
otherwise the zero row. Closure under \(f\) sends the latter row to
zero, while closure under \(t\) adds the constant row; the label change
for \(t\) preserves \(g(2)=2\). Carry and boundary inequalities hold,
and the odd dynamic step lowers \(x+1\) to \(x\). On binary words
this is precisely \(v_2(n+1)\). The missing even rule fails at
\(2\to1\), so this is not a full-system certificate.

For the even-only subsystem use seed zero, terminal value \(x\),

\[
 M_f(x)=2x+1,\quad M_t(x)=2x+2,\quad M_d(x)=3x+d+2,
\]

and both coordinate rays at every label. The represented rank is
\(n-1\); all auxiliary rules are equalities and the even rule strictly
decreases. The missing odd rule fails at \(3\to5\). The natural
arithmetic checker verifies all closures and 37 rule inequalities for
each subsystem, and rejects each as a certificate of the full system.
These positive controls also satisfy the pinned finite solver encoding.

## Tested restrictions and the surviving input

Simple auxiliary ranks do not combine. The rank reading every binary
symbol as one and every ternary symbol as zero strictly decreases without
left-boundary conversion; that conversion can replenish it. Even an
arbitrary function of this rank and \((t,I)\) cannot pay all odd steps
weakly with strict odd payment: normalized \(9\to14\) has the same
three values. Normalized \(5\to8\to4\) similarly blocks strict even
payment. The failure is in this common rank, not in the representation.

The exact window exclusions are in
[[theory/models_computation/L7703_guarded_window_rank_obstruction/_index|L7703]].
The broader [[research/models_computation/automatic_order_compatibility/finite_tests|finite tests]]
also record bounded matrix and max-plus failures, with timeouts left
unknown. They do not exclude the present cone representation.

In the cone search, one-ray cases \((d,b)=(1,2),(2,1),(2,2),(3,1)\)
are unsatisfiable under the stated coefficient bounds and positive closure
scalars at most two. Two rays with \(d=2,b=1\) are also unsatisfiable.
Here all matrix, seed and row coefficients are bounded by \(b\), and
closure coefficients by two. One ray forces suffix rows to stay
proportional and is particularly restrictive.

A necessary semantic condition is available for every number of rays:
on canonical binary words the certificate's value is a nonnegative
matrix rank satisfying all halted edge inequalities. Exact finite
enumeration of all 4782969 affine two-value-coordinate matrix/seed
choices with coefficients at most two leaves no nonnegative real
terminal row satisfying the inequalities through 4096, for either
strict kind. Thus this particular \(d=2,b=2\) instance is excluded
regardless of ray count. The
[[research/models_computation/automatic_order_compatibility/ternary_evidence/_index|enumerator and exact scope]]
are retained. No unrestricted matrix exclusion follows.

The surviving construction uses
[[research/models_computation/automatic_order_compatibility/ternary_comparison|canonical ternary states and correlated prefix-pair cones]].
Its copy/reset directions can retain amplitudes outside finite-colour
local polynomial ranks. The all-input certificate remains open.
More general row invariants are also permitted if they supply their
own finite certificate and preserve the actual integer guards.

For \(3x-1\), the native digit is one and the guard is one modulo three;
for \(5x+1\), the digit is three and the guard is three modulo five.
Rebuilding the auxiliary identities natively reproduces their positive
cycles. The corresponding full ranking conditions therefore cannot hold.
The ternary positive-offset distinction is explicit in the target system,
but no surviving full certificate exploits it yet.
