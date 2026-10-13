---
name: research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_information_ledger
desc: |
  Tier-0 candidate correction of the keyhole ledger.  A positioned label
  determines only the numerator modulo D, so the all-threshold state
  stream can miss the tape window; the faithful hierarchy runs label,
  positioned residue, residue plus lift index, canonical numerator,
  coherent tape.  The twin criterion is stratum-dependent.  The
  finite-reading no-go holds at every rung: a diagonal construction puts
  a verified TIF*-class word in EVERY cylinder.  Tables executable beside.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T02:58:33Z
updated: 2026-10-07T22:38:22Z
---

# research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_information_ledger

[[research/spine_potential/reaching_one_iff_kills_l315/leads/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_information_ledger/evidence/_index|evidence/]]: Exact stdlib evidence for the corrected keyhole information hierarchy:
exhaustive first-two-rung fiber tables, sampled deep coherence and sheet
checks, the preperiod and lift counterexamples, the anchor-membership
certificate through (149,94), and the cylinder-inhabitation witness
driver (diagonal TIF*-class words in every cylinder, exhaustive at
(8,5)), with two scratch-copy mutation audits.

***

**Status: open; tier 0.** This entry is a candidate correction. Its
candidate-theorem sections, as they stood on 2026-07-31, survived the
independent verification of the L690 derivation (C1 and C8
refutation-failed; see "What would upgrade it"); the card pairing and the
rest of the entry await adversarial audit. It refutes the posed
faithful-granularity and universal twin clauses, retains the exact counting
and coherence laws in their warranted forms, and closes the finite-reading
no-go at every rung and against TIF\*'s own hypothesis class (the
cylinder-inhabitation witness of section 4). It is a coordinate ledger, not
a kill.

## Setting and sign-site

Fix a rung \((A,K)\) with

\[
 D=\lvert 2^A-3^K\rvert,\qquad 1<D<2^A,
\]

so \(D\) is odd. For a length-\(A\) parity prefix
\(w=(\omega_0,\ldots,\omega_{A-1})\), put

\[
 O_N=\sum_{i<N}\omega_i,\qquad
 C_0=0,\qquad
 C_{N+1}=3^{\omega_N}C_N+\omega_N2^N.
\]

The additive term \(\omega_N2^N\) is exactly where the \(+1\) enters.
Define the cylinder residue and canonical bridge numerator

\[
 R_A(w)\equiv-C_A3^{-O_A}\pmod{2^A},\qquad
 \widehat X_A(w)=[D R_A(w)]_{2^A}\in[0,2^A).
\]

For \(x\in\mathbb Z/D\), its **bare label** is its orbit
\(\mathcal L_D(x)=\{2^t x:t\in\mathbb Z\}\). A **positioned label** is
the bare label together with the exponent from its least representative.

The sign-site is recorded rather than spent: changing \(3n+1\) to \(3n-1\)
changes the sign of every deposited \(\omega_N2^N\), hence sends
\(R_A\mapsto-R_A\), \(\widehat X_A\mapsto-\widehat X_A\), and
\(x\bmod D\mapsto-x\bmod D\). No sign-difference observable or kill force
is claimed.

## Candidate theorem: the corrected information hierarchy

### 1. Prefix and bare-label counting

The map

\[
 \{0,1\}^A\longrightarrow\mathbb Z/2^A,\qquad w\longmapsto R_A(w)
\]

is bijective. Thus \(w\mapsto\widehat X_A(w)\) is also bijective, because
multiplication by the odd number \(D\) is invertible modulo \(2^A\).

Here is a self-contained proof. For \(m\ge1\), the one-step map
\[
 r\bmod2^m\longmapsto
 \bigl(r\bmod2,\ T(r)\bmod2^{m-1}\bigr)
\]
is bijective. Given \(y\bmod2^{m-1}\), its even preimage is uniquely
\(r=2y\bmod2^m\); its odd preimage is uniquely
\(r=3^{-1}(2y-1)\bmod2^m\), which is automatically odd. Induction on
\(m\) gives the word/residue bijection. Iterating the cylinder identity
\(2^Nx_N=3^{O_N}r+C_N\) shows that the residue realizing \(w\) is exactly
\(-C_N3^{-O_N}=R_N\bmod2^N\).

Write

\[
 2^A=QD+S,\qquad 0\le S<D.
\]

For every \(r\in\{0,\ldots,D-1\}\), the exact prefix count is

\[
 \#\{w:\widehat X_A(w)\equiv r\pmod D\}
 =
 \begin{cases}
 Q+1,&0\le r<S,\\
 Q,&S\le r<D.
 \end{cases} \tag{1}
\]

For \(r\) of gcd stratum \(g=\gcd(r,D)\), put \(q=D/g\), with \(q=1\)
for \(r=0\). The orbit has length \(\operatorname{ord}_q(2)\), and the
number of bare labels in that stratum is

\[
 \frac{\varphi(q)}{\operatorname{ord}_q(2)}.
\]

Consequently the exact total number of labels is

\[
 L(D)=\sum_{q\mid D}\frac{\varphi(q)}{\operatorname{ord}_q(2)}, \tag{2}
\]

where the \(q=1\) term is \(1\). A label's prefix count is the sum of
(1) over its residues. In particular, the slogan “unit-group index times
the number of gcd strata” is not exact: the order and index must be
recomputed at every quotient \(q=D/g\).

Indeed, bijectivity makes \(\widehat X\) range once through
\([0,2^A)\), whose representatives modulo \(D\) have the quotient-remainder
counts (1). In a fixed gcd stratum, division by \(g\) identifies the
doubling orbits with cosets of \(\langle2\rangle\) in
\((\mathbb Z/q)^\times\); every orbit has
\(\operatorname{ord}_q(2)\) elements. This proves (2) and the weighted
label formula.

The exact first two rung tables are:

| rung | \(D\) | gcd \(g\) | least orbit key | orbit size | prefix count |
|---|---:|---:|---:|---:|---:|
| \((8,5)\) | 13 | 1 | 1 | 12 | 236 |
|  |  | 13 | 0 | 1 | 20 |
| \((19,12)\) | 7153 | 1 | 1 | 1705 | 124982 |
|  |  | 1 | 5 | 1705 | 124979 |
|  |  | 1 | 11 | 1705 | 124962 |
|  |  | 1 | 29 | 1705 | 124957 |
|  |  | 23 | 23 | 155 | 11372 |
|  |  | 23 | 253 | 155 | 11350 |
|  |  | 311 | 311 | 11 | 808 |
|  |  | 311 | 1555 | 11 | 804 |
|  |  | 7153 | 0 | 1 | 74 |

Formula (2), with exact conductor factorizations and order-minimality
certificates, gives

\[
 (L_3,L_4,L_5,L_6)=(2,9,240,126)
\]

at \((8,5),(19,12),(65,41),(84,53)\). Hence the sequence-label map through
\((84,53)\) has at most

\[
 2\cdot9\cdot240\cdot126=544320
\]

values on \(2^{84}\) prefixes, so **some** fiber has size at least

\[
 \left\lceil\frac{2^{84}}{544320}\right\rceil
 =35535738377855060985. \tag{3}
\]

The qualifier “some” is load-bearing. Pigeonhole gives a lower bound on
the maximum fiber, not every fiber. Exhaustively at the first two rungs,
all \(2\cdot9=18\) label sequences occur; their exact counts are:

| label at \(D=13\) | label at \(D=7153\) | count |
|---|---|---:|
| \(g1:k1\) | \(g1:k1\) | 114977 |
| \(g1:k1\) | \(g1:k5\) | 115337 |
| \(g1:k1\) | \(g1:k11\) | 115040 |
| \(g1:k1\) | \(g1:k29\) | 115461 |
| \(g1:k1\) | \(g23:k23\) | 10369 |
| \(g1:k1\) | \(g23:k253\) | 10591 |
| \(g1:k1\) | \(g311:k311\) | 721 |
| \(g1:k1\) | \(g311:k1555\) | 778 |
| \(g1:k1\) | \(g7153:k0\) | 54 |
| \(g13:k0\) | \(g1:k1\) | 10005 |
| \(g13:k0\) | \(g1:k5\) | 9642 |
| \(g13:k0\) | \(g1:k11\) | 9922 |
| \(g13:k0\) | \(g1:k29\) | 9496 |
| \(g13:k0\) | \(g23:k23\) | 1003 |
| \(g13:k0\) | \(g23:k253\) | 759 |
| \(g13:k0\) | \(g311:k311\) | 87 |
| \(g13:k0\) | \(g311:k1555\) | 26 |
| \(g13:k0\) | \(g7153:k0\) | 20 |

The minimum \(20\) is below
\(\lceil2^{19}/18\rceil=29128\), directly refuting the universal-fiber
reading of the posed inequality. The maximum is \(115461\).

### 2. Positioned labels do not recover the canonical numerator

A positioned label recovers \(r=\widehat X\bmod D\), and no more. The
canonical lifts of \(r\) are

\[
 r,\ r+D,\ \ldots,\ r+(\ell_r-1)D<2^A,
\]

where \(\ell_r\) is exactly the count in (1). Thus the missing datum is a
**lift index**. Positioned label + lift index recovers \(\widehat X\);
positioned label alone does not.

Two unit-stratum counterexamples are exact:

- at \((A,K,D)=(8,5,13)\), \(\widehat X=1\) and \(14\) have the same
  label and position, but give \(R_A=197\) and \(198\bmod256\);
- at \((19,12,7153)\), \(\widehat X=1\) and \(7154\) give
  \(R_A=95505\) and \(95506\bmod2^{19}\).

By contrast, the canonical numerator and cylinder residue determine one
another:

\[
 R_A\equiv\widehat X D^{-1}\pmod{2^A}.
\]

For consecutive certified convergents, put
\(\epsilon_j=\operatorname{sgn}(2^{A_j}-3^{K_j})\). Prefix coherence gives

\[
 \widehat X_j\equiv
 \epsilon_j\epsilon_{j+1}3^{K_j-K_{j+1}}\widehat X_{j+1}
 \pmod{2^{A_j}}. \tag{4}
\]

The signs alternate, so (4) is the advertised negative twist. An unbounded
coherent family of **canonical** numerators is therefore bijectively
equivalent to the inverse system \((R_{A_j})_j\), hence to the 2-adic tape
\(\nu(w)\). The family of positioned residues is not.

### 3. Event streams: exact classification and the missing lift

For a canonical numerator \(b=\widehat X\), define

\[
 y_t=[-b\,2^{-t}]_D\in\{0,\ldots,D-1\}. \tag{5}
\]

At a fixed offset, the collection of comparisons
\(\{y_t<\theta:0\le\theta\le D\}\) recovers \(y_t\) exactly. Thus the
all-threshold stream on a window recovers the modular-state stream
\((y_t)\), but (5) depends only on \(b\bmod D\). It cannot recover the
lift index.

Let \(n_0=b\), \(d_t=n_t\bmod2\), and

\[
 n_{t+1}=\frac{n_t-d_tD}{2}. \tag{6}
\]

Then \(b/D=\sum_{i<t}d_i2^i+2^tn_t/D\) in \(\mathbb Z_2\), and
\(n_t\equiv b2^{-t}\pmod D\). Once \(-D<n_t\le0\), one has
\(n_t=-y_t\), so \(d_t=y_t\bmod2\), and a zero run opened at \(t\) has
length \(v_2(y_t)\). This proves the periodic-state zero-run dictionary
in the sign-correct \(-b\) sheet.

Before the signed recurrence has entered that interval, state parity need
not be the tape bit. There is no rung-uniform pre-period fence on all
prefixes: at every rung take \(b=2^{A-1}\). At \(t=A-1\), (6) has
\(n_t=1\), so the tape bit is \(1\), while (5) gives \(y_t=D-1\), which is
even. This exact family is checked at all four stated rungs.

The prefix-agreement fact itself remains true:
\[
 bD^{-1}\equiv R_A\pmod{2^A},
\]
so the first \(A\) digits of \(b/D\) agree with the tape. What fails is
recovering those digits from \(b\bmod D\) without the lift.

The failure already occurs on the requested bands:

- at \((8,5)\), \(b=3,16\) have the identical state stream
  \((11,12,6,3,8)\) on \([3,8)\), but tape windows \(10010\) and
  \(01010\) in least-significant-first order;
- at \((19,12)\), \(b=15,7168\) have the identical state stream
  \((7125,7139,7146,3573,5363,6258,3129,5141,6147,6650,3325)\)
  on \([8,19)\), but distinct tape windows.

Exhaustively, every one of the \(13\) all-threshold state fibers at
\((8,5)\) contains multiple tape windows; at \((19,12)\), \(2020\) of
\(7153\) do. So “all thresholds = tape window” is false as posed.

For a single threshold \(\theta\), the exact equivalence relation is still
simple. For residues \(r,r'\bmod D\), put
\[
 r\sim_{\theta,W}r'
 \iff
 \bigl(1_{[-r2^{-t}]_D<\theta}\bigr)_{t\in W}
 =
 \bigl(1_{[-r'2^{-t}]_D<\theta}\bigr)_{t\in W}.
\]
The corresponding prefix-fiber size is the sum of (1) over all residues
in the equivalence class. This is an exact formula for every threshold.
At the Zone-II-scale test \(\theta=D/64\), strict and evaluated as
\(64y<D\), the exhaustive tables give:

| rung/window | event classes | minimum prefix fiber | maximum prefix fiber |
|---|---:|---:|---:|
| \((8,5)\), \([3,8)\) | 2 | 20 | 236 |
| \((19,12)\), \([8,19)\) | 67 | 73 | 475842 |

The complete class tables are generated by the evidence driver.

### 4. Finite-reading no-go and statement design

Every function of finitely many rung prefixes—not merely a bare label or a
single-threshold event—has a fiber containing a terminating tape and a tape
with infinitely many nonzero digits.

An exact witness through \(A=19\) is the positive integer seed \(1\), whose
prefix is \(1010\cdots1\), and the word with the same first \(19\) letters
followed by \(1^\infty\). They share every reading through that rung,
including the entire canonical numerator. For the shared prefix,
\(O_{19}=10\) and \(C_{19}=989527\). The eventually-all-one extension has

\[
 \nu=-\frac{2^{19}+C_{19}}{3^{10}}
     =-\frac{1513815}{59049}<0.
\]

A 2-adic integer with finite binary support is a finite sum of nonnegative
powers of \(2\), hence a nonnegative ordinary integer. This negative rational
therefore has infinitely many nonzero binary digits.

The same mixing holds at every rung, not only \(A=19\): for any \(A\) and
any length-\(A\) prefix \(w\), the nonnegative integer \(R_A(w)\in[0,2^A)\)
realizes \(w\) (a terminating tape), while the \(1^\infty\) extension of
\(w\) has state \(-1\) at position \(A\) (the odd-branch fixed point), so
the cylinder identity gives

\[
 \nu=-\frac{2^A+C_A}{3^{O_A}}<0
\]

(\(C_A\ge0\)) — a tape with infinitely many nonzero digits — and the two
words share every reading through \(A\). The evidence checks the identity
and the sign at all four certified rungs for three prefixes each.

The valid design ruling is consequently:

1. positioned label/dlog is not faithful; a lift index is also necessary;
2. canonical \(\widehat X_A\), equivalently \(R_A\), is faithful at one
   finite rung;
3. an unbounded coherent family of canonical numerators is faithful to the
   whole tape;
4. no finite rung family, even at that full granularity, can decide tape
   termination;
5. and the mixing is against TIF\*'s own supply class, not only against
   unstructured tapes: every such fiber also contains a verified
   TIF\*-class word (the witness below).

Thus the mixed-fiber argument does **not** single out dlog or all-threshold
streams as sufficient granularity. The faithful keyhole coordinate must carry
canonical lift data across unbounded rungs, or an equivalent tail datum.
(The companion entry
[[theory/spine_potential/L690_keyhole_ladder_rigidity/derivation/_index|keyhole_ladder_rigidity]]
sharpens the across-rungs cost: over a rung ladder satisfying its condition
(LC), the residue family's whole deficit against the tape is one bounded
integer translation, restored by a single canonical lift index at one rung.)

### The TIF\*-class witness in every cylinder

The mixing above is not special to tapes outside TIF\*'s scope: **every
cylinder contains an explicit computable word satisfying TIF\*'s full
hypothesis pair whose tape provably never terminates.** Fix any length-\(A\)
parity prefix \(\pi\).

**Construction \(W(\pi)\).** After \(\pi\) append blocks
\(B_j=1^{L_j}0^{z_j}\), \(j=1,2,\ldots\), with run schedule \(L_j=j+2\) and
separators \(z_j\in\{1,2\}\) chosen by a diagonal rule: stage \(j\) targets
\(n_j=j-1\in\mathbb Z_{\ge0}\); writing \(p_j\) for the position after
block \(j\)'s mandatory zero — a position whose letter the separator
controls (\(z_j=1\) makes it the next run's first \(1\), \(z_j=2\) a second
\(0\)) — if the parity word of \(n_j\) still agrees with the built word on
\([0,p_j)\), choose \(z_j\) so the letters differ at \(p_j\); otherwise
\(z_j=1\). Every letter is computable: stage \(j\) iterates \(T\) from
\(n_j\) through \(p_j+1\) steps.

**Theorem (cylinder inhabitation).** \(W(\pi)\) satisfies:

1. \(W(\pi)\) lies in the cylinder of \(\pi\), sharing every reading
   through every rung \(A_j\le A\) with the integer seed \(R_A(\pi)\);
2. \(\mathrm{DIV}^*(W(\pi))\) and \(\mathrm{H1}(W(\pi))\) — the exact
   hypothesis pair of
   [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s TIF\*;
3. \(\nu(W(\pi))\notin\mathbb Z_{\ge0}\), hence \(\nu(W(\pi))\) has
   infinitely many nonzero binary digits: the TIF\* implication holds at
   \(W(\pi)\), verified.

*Proof of 1.* The construction never touches the prefix, and every reading
at a rung \(A_j\le A\) is a function of \(\nu\bmod2^{A_j}=R_{A_j}\),
determined by \(\pi\).

*Proof of 2, DIV\*.* Block \(j\) starts past \(\sum_{t<j}(t+3)\ge j^2/2\),
so through position \(N\) at most \(j(N)\le\sqrt{2N}+1\) blocks have begun
and the zero count is at most \(A+2j(N)\). Hence
\(O_N\ge N-A-2\sqrt{2N}-2\), so
\(\log_2P_N\ge(\log_23-1)N-(A+2\sqrt{2N}+2)\log_23\to\infty\); with
\(S_N\ge0\), \(P_N(1+S_N)\to\infty\).

*Proof of 2, H1.* The positional depth \(v_k\) is the ones-run length from
\(k\) (on any realizer \(v_k=v_2(x_k+1)\), by the run law
\(v_2(T(x)+1)=v_2(x+1)-1\) at odd \(x\) — one line from
\(T(x)+1=3(x+1)/2\)), and with the score \(A_k:=3v_k-2k\),
\(D3=2k+\max_{l\ge k}(3v_l-2l)\), so the pd predicate is the
suffix-maximum condition \(\mathrm{pd}(k)\iff A_k\ge A_l\ \forall l>k\).
On \(W(\pi)\), \(v_k\le A+j(k)+3=O(\sqrt k)\), so \(A_k\to-\infty\): every
suffix maximum is attained, pd is well defined, and the suffix maximum is
always attained at a run start (within-run positions score \(5\) below
their run's start per step; a zero at position \(k\) scores \(-2k\), below
the next run start's \(3L-2a\ge3L-2k-4\)). Then:

- a tail position in run \(j\ge2\) at depth \(d=v_k\) sees the
  run-\((j{+}1)\) start at distance \(d+z_j\), so pd forces
  \(3L_{j+1}-2(d+z_j)\le3d\), i.e. \(5d\ge3j+9-2z_j\ge3j+5\);
- a tail zero (depth \(0\)) sees that start at distance \(\le2\), and
  \(3L_{j+1}-4>0\): never pd;
- run starts ARE pd — consecutive run-start scores drop by
  \(2(L_j+z_j)-3>0\) — so pd times recur, with depths \(L_j\to\infty\).

Given \(V\): past block \(\lfloor(5V-5)/3\rfloor\) and the (finitely many)
prefix-and-run-1 positions, every pd time has depth \(>V\): H1 holds.

*Proof of 3.* Suppose \(\nu(W(\pi))=n\in\mathbb Z_{\ge0}\). Then
\(n\equiv R_N\pmod{2^N}\) for every \(N\), so the orbit of \(n\) realizes
every prefix of \(W(\pi)\) (the bijection of section 1): the parity word
of \(n\) IS \(W(\pi)\). But stage \(n+1\) certified a position where the
two differ — the recorded natural disagreement, or the diagonalized letter
at \(p_{n+1}\). So \(\nu(W(\pi))\ne n\) for every \(n\in\mathbb Z_{\ge0}\),
and the finite-support criterion above gives the infinitude. ∎

*Remarks.* (i) \(W(\pi)\) is aperiodic — its ones-runs are unbounded while
zeros recur — as every H1 word other than a degenerate all-ones tail must
be, consistent with the eventually-periodic record on the L527 ladder.
(ii) Running the diagonal on even stages only and leaving the odd-indexed
separators free yields continuum-many such words in every cylinder,
against countably many integer-seed words. (iii) The witness family proves
single TIF\* INSTANCES; it says nothing about TIF\* itself, whose
quantifier runs over all \(\mathrm{DIV}^*\wedge\mathrm{H1}\) words, and it
must never be cited as progress toward TIF\*, L527, or any shell.

**Consequence (the design clause at full strength).** For every \(A\) and
every fiber of every finite-reading family through rung \(A\) — bare
labels, positioned labels, single- or all-threshold event streams, or the
full canonical-numerator family at all rungs \(\le A\) — the fiber
contains an integer-seed word AND a verified TIF\*-class word. A keyhole
side posed at any finite granularity cannot express the integrality pivot
TIF\* turns on, against exactly TIF\*'s own hypothesis class — not merely
against unstructured tapes.

**Prior art, named.** Proved TIF\* instances beyond the eventually-periodic
class already exist on the L527 ladder:
[[research/spine_potential/g1_tower_kill_l527/leads/pd_ladder_and_h1_reach/_index|pd_ladder_and_h1_reach]]'s
W★ and its schedule family (candidate proof, tier 0) obtain them through a
height/complexity fence, and that page's table carries L614's saturation
word as the growing-runs H1 shape this construction's tail resembles. New
here: the prefix-prescribed, every-cylinder placement; the elementary
diagonal exclusion replacing the height/complexity machinery; and the
fiber-mixing consequence for this surface. Read, not consumed: every
load-bearing fact above is proved on this page or checked in its
evidence.

### 5. Twin clause, corrected by reading type and gcd stratum

Let \(r\bmod D\), \(g=\gcd(r,D)\), and \(q=D/g\). For **bare labels**,
\[
 \mathcal L_D(r)=\mathcal L_D(-r)
 \iff -1\in\langle2\rangle\pmod q. \tag{7}
\]
Indeed \(2^tr\equiv-r\pmod D\) is equivalent, after dividing by \(g\),
to \(2^t\equiv-1\pmod q\). On the unit stratum \(q=D\), (7) reduces to
the usual criterion. On nonunit strata it does not.

At \(D=7153\), \(-1\notin\langle2\rangle\bmod7153\), but the zero residue
has \(\{0\}=-\{0\}\). This refutes the posed universal iff. The exact unit
table is:

| rung | \(\operatorname{ord}_D(2)\) | \(-1\in\langle2\rangle\bmod D\) |
|---|---:|---|
| \((8,5)\) | 12 | yes |
| \((19,12)\) | 1705 | no |
| \((65,41)\) | 3433941554912820 | no |
| \((84,53)\) | 1146192361748037144810 | no |

Finally, (7) concerns the **bare orbit set only**. A positioned label or
fixed-offset event stream does not generally coincide when the orbit set
does. At \(D=13\), residues \(1\) and \(-1=12\) have the same bare label,
but positions \(0\) and \(6\), and their offset-zero states are \(12\) and
\(1\). The mirror is always a sheet swap; equality depends on what the
reading forgets.

## Zone-II pre-test

The finite anchor-membership certificate was rerun independently before this
windowed statement was frozen. At transport-spine rungs
\((46,29),(65,41),(84,53),(149,94)\), respectively, witnesses
\(7,7,7,11\) and each of their three residues
\((x2^{-1},x,2x)\) lie outside the full radius-\(\rho\) anchor cover,
with mediant translates included; the control residue \(1\) lies inside.
The radii are \(63,100,134,218\). This confirms that the generic-offset
cells survive through \((149,94)\), but it does not repair any failed
faithfulness clause above.

## Relation to the north star

This is the well-posedness rung only. The corrected hierarchy identifies
exactly which keyhole readings forget the tape and which data restore it.
It proves no windowed minimum, no L527/L528/L529 fragment, and no Collatz
implication; the cylinder witnesses prove single verified instances of
TIF\*'s implication, which carry no force toward TIF\* itself. An iff using
the full unbounded canonical-numerator family is a re-encoding of the tape,
not a reduction; a coarser iff still owes the information lost at the first
failed arrow above.

## Classical-contact and dependencies

The parity-vector bijection and 2-adic conjugacy are classical; no novelty is
claimed for them. Two further components are classical and claimed as such:
the label-count formula (2) is the standard count of 2-cyclotomic cosets
modulo \(D\) (as in coding theory), and the signed recurrence (6) is the
standard 2-adic long-division (Hensel) algorithm for \(b/D\). The
\(1^\infty\)-extension sign argument is the classical negative-fixed-point
computation, recorded with the same embargo on the L527 ladder
([[research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/_index|eventually_periodic_tif]]):
the reverse rational-to-eventually-periodic implication is open and never
imported. Diagonalization as a method is elementary and classical; the
corpus-local content of the witness section is the exact construction on
this surface and its fiber-mixing consequence. The prefix bijection is
re-proved here by the elementary one-step inverse, and every load-bearing
finite identity is checked in the local evidence. The certified convergent
list and its alternating signs are read from L261 (tier 0; as of 2026-09-17
it read tier 2); L315 (tier 2) supplies only the north-star context. L568
and the tape-weld/Zone-II ladder entries inform the vocabulary but do not
support the proof: the zero-run recurrence, coherence, sheet criterion, and
anchor membership used here are all re-derived in this package. L601's tape
notation and the eventually-periodic formula are likewise re-derived at the
one explicit finite-reading witness.

## How to verify

Run:

```sh
python3 evidence/main.py --output-dir /tmp/keyhole-ledger-output
python3 evidence/mutation_audit.py --output /tmp/keyhole-ledger-mutations.json
python3 evidence/tif_witness_mutations.py --output /tmp/keyhole-tif-mutations.json
```

The first command performs thirteen named, exit-determining checks (the
thirteenth runs the witness driver `evidence/tif_witness.py`, whose nine
checks include the diagonal certificates and the exhaustive \((8,5)\)
cylinder sweep; its nonzero exit fails the check). The second plants seven
scratch-copy mutations, including a sign flip at the \(\omega_N2^N\)
sign-site, and requires each to exit nonzero at its named check; the third
does the same for five mutations of the witness driver. The drivers use
exact Python integers and rationals and no third-party dependency.

## What would upgrade it

1. Independent adversarial audit of the card pairing and of anything
   outside the frozen candidate-theorem sections; the body's
   counterexamples and corrected arrows survived the independent hostile
   verification of the rigidity lead (C1/C8 refutation-failed, report filed
   2026-08-05 on the sections as they stood on 2026-07-31, record at
   [[theory/spine_potential/L690_keyhole_ladder_rigidity/derivation/evidence/verify/_index|L690's
   derivation `evidence/verify/`]]).
2. If retained as a statement-design component, kernelize the finite-level
   hierarchy and coherence law, including the lift index; do not kernelize the
   refuted dlog-only statement.
3. Pose any north-star keyhole iff against an **unbounded coherent lift**
   family or an explicitly equivalent tail object. A finite-window or
   residue-only formulation is rejected by the exact witnesses above.
