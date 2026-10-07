---
name: theory/g2_divergence/L543_depth_mantissa_factorization
desc: |
  L543 (depth--mantissa factorization): at odd plus-lane points,
  2-adic agreement factors exactly into the shallower depth and,
  at equal depth, mantissa agreement; high-scale revisits are
  thereby confined to equal-depth schedules, Syracuse-word
  realizers occupy the quoted classes, and per-block realizer
  supply obeys the exact ceiling max(1, 2^(j-E-l)), so in-block
  supply dies at scale l >= j. Map: shortcut T on the plus lane
  and its Syracuse odd-point return.
tags: []
sources: []
id: L543
statement: |
  Let T be the plus-lane shortcut map on the positive integers,
  T(x)=(3x+1)/2 for odd x and T(x)=x/2 for even x.  At an odd
  integer x put d(x)=v_2(x+1) and write
  x+1=2^{d(x)}m(x), with m(x) odd.  Let
  S(x)=(3x+1)/2^{v_2(3x+1)} be the associated odd-point Syracuse
  return map.  For j>=1 put B_j=[2^j,2^{j+1}).  Then:
  (a) DEPTH--MANTISSA FACTORIZATION.  For distinct positive odd
  x,x', writing d=d(x), d'=d(x'), m=m(x), and m'=m(x'),
  v_2(x-x')=min(d,d') if d!=d', while
  v_2(x-x')=d+v_2(m-m')>=d+1 if d=d'.
  Equivalently, by clause (A) of L135, this common value is the
  length of the longest common prefix of the forward T-parity
  words of x and x': (a) reads that agreement length in the +1
  depth registers.
  (b) EXPULSION.  If l>min(d,d') and x=x' (mod 2^l), then d=d'
  and m=m' (mod 2^{l-d}).  Thus an agreement above the shallower
  depth is necessarily an equal-depth mantissa-agreement schedule;
  this is the exact sense in which unbounded-scale germ revisits
  are expelled into such schedules.
  (c) SUPPLY DEATH IN ONE BLOCK.  If x,x' are distinct integers in
  B_j, then |x-x'|<2^j, so x and x' cannot agree modulo 2^l for
  any l>=j.
  (d) REALIZER CLASS, with the scale convention made explicit.
  Let (v_1,...,v_r) be a word of positive Syracuse letters and
  E=sum_i v_i.  For every l>=1 and every odd residue c modulo 2^l,
  the positive odd starts x that realize this exact word and
  satisfy S^r(x)=c (mod 2^l) are precisely the positive members of
  one residue class modulo 2^{E+l}.  In particular the exact-word
  realizers form one class modulo 2^{E+1}, and hence occupy one
  class modulo 2^E.  This is the self-contained recovery of the
  recorded phrase "scale-l realizers occupy one class mod 2^{E+l}";
  it does not assert the false strengthening that the exact-word
  realizers fill an entire class modulo 2^E.
  (e) REALIZER SUPPLY PER BLOCK.  Fix a word (v_1,...,v_r) of
  positive Syracuse letters with budget E=sum_i v_i, a scale
  l>=1, and an odd residue c modulo 2^l.  Then the number of odd
  starts x in B_j that realize this exact word and satisfy
  S^r(x)=c (mod 2^l) is at most max(1, 2^{j-E-l}); in particular
  B_j holds at most ONE such start as soon as E+l>=j.  This is the
  quantitative realizer-supply reading of the recorded phrase
  "supply is dead at l >= j": since E>=1 for every nonempty word,
  l>=j already forces E+l>j, so the pinned demand has at most one
  realizer per block.
  The recorded germ-schedule bookkeeping beyond these clauses is
  quoted only at author-recorded standing and is not enlarged here.
  [map: shortcut T on the plus lane and its Syracuse odd-point
  return S; depth and mantissa are the x+1 conventions of L336]
status: proved
tier: 0
depends_on:
  - L135
  - L336
created: 2026-07-26T00:00:00Z
updated: 2026-10-07T22:11:43Z
---

# theory/g2_divergence/L543_depth_mantissa_factorization

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L543_depth_mantissa_factorization/evidence/_index|evidence/]]: Exact-integer checks for L543: depth--mantissa factorization,
high-scale expulsion, in-block supply death, Syracuse-word
realizer classes with the modulus-2^E off-by-one control, and
the per-block realizer supply ceiling max(1, 2^(j-E-l)).

***

**Significance.** This extracts the 2-adic witness that the superseded
statements of
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]] (its DEEP
branch) and
[[theory/g2_divergence/L567_deep_funnel_identification/_index|L567]] (its
witness (i)) used.  Both were refuted as stated and re-scoped in place: the
re-scoped L566 template consumes no clause here, and the re-scoped L567 carries
clause (a) as its unconditional depth-mantissa identity.  The exact
factorization says why a high-resolution repeat cannot keep changing its
depth register: once the requested congruence scale exceeds the shallower
depth, only equal-depth mantissa agreement remains.  Clause (c) separately
records the finite supply fence inside one dyadic block.

**Direct derivation of (a)--(c).** Since \(x-x'=(x+1)-(x'+1)\),
\[
 x-x'=2^d m-2^{d'}m'.
\]
If \(d<d'\), the bracket after removing \(2^d\) is odd; the case
\(d>d'\) is symmetric.  If \(d=d'\), the displayed equality factors
\(2^d(m-m')\), and distinct odd \(m,m'\) have even nonzero difference.
Clause (b) is now the statement \(v_2(x-x')\ge l\) read through (a).
For (c), a nonzero multiple of \(2^l\) has absolute value at least
\(2^l\ge2^j\), contrary to the block-width inequality.

**Reconciliation with L135.** Clause (A) of
[[theory/g0_cycles/L135_difference_lattice_autocorrelation/_index|L135]] (tier 0,
author-recorded) already factors \(v_2(x-x')\) as the common parity-prefix
length of the two forward words.  That clause and (a) compute the same quantity
in different registers and neither contains the other; composing them reads the
parity agreement length off the \(+1\) depths, which is the form the DEEP branch
consumes.  Nothing here re-proves or re-tiers L135.

**Direct derivation of (d).** Read the fixed word backwards.  For one letter
\(v\), a prescribed odd 2-adic arrival \(y\) gives
\[
 x=(2^v y-1)/3.
\]
Division by the odd unit \(3\) is bijective modulo every power of \(2\), and
the resulting \(x\) is odd.  Iterating the inverse letters therefore sends
one arrival class modulo \(2^l\) bijectively to one start class modulo
\(2^{E+l}\).  Reducing forward recovers odd intermediate arrivals, so every
member has the exact prescribed valuations.  Taking \(l=1\) gives the exact
unconditioned modulus \(2^{E+1}\).

**Direct derivation of (e).** By (d) the starts in question are the positive
members of one residue class modulo \(2^{E+l}\).  The block \(B_j\) is an
interval of \(2^j\) consecutive integers, and an interval of length \(L\) meets
a residue class modulo \(M\) in at most \(\lceil L/M\rceil\) points, since
consecutive members of the class are \(M\) apart.  With \(L=2^j\) and
\(M=2^{E+l}\) this ceiling is \(2^{j-E-l}\) when \(E+l\le j\) and \(1\)
otherwise, which is the displayed \(\max(1,2^{j-E-l})\).  The bound is attained:
the evidence leg records how many rows meet it exactly, so the clause is not
vacuous.

**Off-by-one fence.** Exact-word realization is not generally an entire class
modulo \(2^E\).  For the one-letter word \((1)\), \(x=1\) and \(x=3\) agree
modulo \(2\), but their first Syracuse letters are respectively \(2\) and
\(1\).  The quoted phrase says “occupy,” which is the true containment;
the exact equality uses \(2^{E+1}\).  The evidence leg keeps this example as
a negative control rather than silently adopting the stronger wording.

**Cross-area alias (the in-tree form).** The congruence-realization
content of clauses (d)/(e) is an object other areas hold under their own
names.  The dictionary sends the Syracuse word \((v_1,\dots,v_r)\) to the
length-\(E\) T-parity word \(1\,0^{v_1-1}\cdots 1\,0^{v_r-1}\), with
\(S^r=T^E\) on its realizers, so this page's \((E,l)\) is \((k,d)\) in
[[theory/wall/wallb/d2_d3/L199_depth_budget_law/_index|L199's window bijection
(wall, tier 0): x mod 2^(k+d) |-> (length-k parity word, endpoint class mod
2^d) bijectively, with at most ONE member per scale past the budget, which
the class alone decides]]; the two proofs run the same affine-bijection
mechanism, this page backward through inverse letters, L199's forward on
T-branches.  The unrefined bijection is
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118 part (A) (g0, tier 0,
author-recorded): the joint local system of a circuit pattern is exactly its
parity-word cylinder, one class mod 2^(n(w)) and nothing more]], and the same
realization clause on C-words is
[[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10(a') (tier 1):
each admissible finite C-prefix is realized by exactly one residue class mod
2^t]].  The navigation point: re-basing (d)/(e) on the in-tree bijection
would replace this card's quoted, author-recorded link in the realizer-supply
chain that a DEEP inventory for L566's re-scoped template would draw on with an
in-tree filed one, and would import L199's one-member-per-scale count past the budget, exactly the
fence a DEEP consumer needs when it prices realizers past the budget.  Aliasing
asserts navigation, never standing; nothing here lifts this claim above
tier 0.

**Sign-site.** The \(+1\) enters at the pinch itself: depth is
\(d(x)=v_2(x+1)\), so the pole of the plus lane is the first register in the
factorization.  Clause (d) reads the other \(+1\), in every affine Syracuse
letter \(3x+1\).  No sign-blind valuation of \(x\) is substituted for either
datum.

**Standing and provenance.** Recorded by its author; tier 0.  The proposition
is quoted from the statements of L566 and L567 as first filed, which recorded
the depth-mantissa factorization at author-recorded standing; both were later
refuted as stated and re-scoped, and of the two only L567's re-scoped statement
(tier 0) still records the identity of clause (a).  No independent standing
attaches to this proposition in this corpus.  The card records the statement at that standing.  Clauses (a)--(e)
are also re-derived above and their finite shadows are recomputed by
`evidence/main.py`; this does not promote the claim or verify the wider
recorded schedule bookkeeping.  The depth and
mantissa convention is consumed from
[[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_index|L336]], which
stands at tier 0.  The parity-word reading in clause (a) is consumed from
L135, which stands at tier 0 (author-recorded); citing it does not lift this
claim above tier 0.  The statement text was reworded to remove predecessor
identifiers and stale standing glosses; its mathematical content is unchanged;
there is no verification record to update because the claim has had no
independent verification.  On 2026-10-07 the Significance, cross-area alias
and Next prose was corrected to stop describing this card as feeding L566's
DEEP branch and L567's witness (i), which belong to those claims' superseded
statements.

**How to verify.** Check the displayed elementary derivations, then run
`evidence/main.py`.  Quick mode exhausts all distinct odd pairs below
\(2^{11}\) and all odd in-block pairs through \(B_{10}\); the default extends
these to \(2^{13}\) and \(B_{12}\).  Both modes enumerate every positive
Syracuse word with \(E\le10\) and every odd arrival class through \(l=4\),
and check the clause (e) supply ceiling on every word through \(E\le8\),
every arrival scale \(l\le3\), and every block through \(B_{13}\), printing
how many rows attain the bound.
The script uses exact integers, includes the modulus-\(2^E\) negative control,
and exits nonzero on a failed check.  The phrases about the wider recorded
germ bookkeeping remain quotations; a finite leg cannot add warrant to them.

**What this claim does not assert.** It gives a congruence classification and
a per-demand count ceiling, not a scarcity estimate across different words or
depths.  It supplies no
windowed coset-minimum bound and does not advance
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s missing clause.
No recorded schedule count is adopted.

## Roadmap

- [x] The factorization, expulsion, in-block fence, precise realizer modulus,
  per-block supply ceiling, direct derivations, sign-site, and executable
  finite evidence are present.
- [ ] Independent fresh-context adversarial verification remains open; tier 0
  is the only standing warranted by this tree.

**Next:**

1. Re-base clauses (d)/(e) on the in-tree bijection, through the word
   dictionary in the cross-area alias above:
   [[theory/wall/wallb/d2_d3/L199_depth_budget_law/_index|L199's window bijection]]
   (tier 0) at \((k,d)=(E,l)\), or
   [[theory/g0_cycles/L118_joint_local_blindness/_index|L118 part (A)]] (tier 0,
   author-recorded).  This is the one move that replaces a quoted,
   author-recorded link in the CARRY/DEEP supply chain (the DEEP inventory
   that L566's re-scoped template assumes; neither re-scoped L566 nor L567
   consumes this card) with an in-tree filed one.
2. Audit clause (d) against the quoted convention for “scale,” preserving the
   \(2^{E+1}\) exact-word fence.
3. Re-run both evidence modes before any consumer spends the congruence-class
   formulation.
