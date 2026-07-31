# Lot A attack list fixed before first-cycle disclosure

This document was written after reading only the pinned author surfaces
`_index.md`, `evidence/_index.md`, `evidence/main.py`, and
`evidence/results.json`.  No file under `evidence/verify/` had been opened.
It fixes the second-cycle restatement, weakest-step choices, and attack
families before comparison with the first verifier.

## Whole-package restatement

The package is an **open lead**, has no claim id, and labels every mathematical
rung below **tier 0**.  Its map is

\[
T(x)=\begin{cases}(3x+1)/2,&x\text{ odd},\\x/2,&x\text{ even}.
\end{cases}
\]

For every binary parity word \(w=(\omega_0,\omega_1,\ldots)\) and every
integer \(N\geq 0\), it defines
\(O_N=\sum_{k<N}\omega_k\), \(A_N=3^{O_N}\), \(Q_N=2^N\),
\(P_N=A_N/Q_N\),

\[
C_0=0,\qquad C_{N+1}=3^{\omega_N}C_N+\omega_N2^N,
\quad S_N=C_N/A_N,
\]

the unique \(R_N\in[0,2^N)\) whose first \(N\) orbit parities are the word's
first \(N\) letters, and the integral endpoint

\[
a_N=(A_NR_N+C_N)/Q_N=T^N(R_N).
\]

The interface identity is \(Q_Na_N/A_N=R_N+S_N\).

1. **THEOREM 1 (candidate proof; tier 0).**  Universally in \(w,N\),
   \(0\leq a_N<A_N\), equivalently \(R_N+S_N<2^N\).  After the prefix has
   at least one `1`, this makes
   \(a_N=[C_NQ_N^{-1}]_{A_N}\), the conductor-canonical low representative;
   the alternative high representative is never dynamically selected.  The
   all-ones word attains \(a_N=A_N-1=3^N-1\) for every \(N\), so the upper
   constant cannot be improved.  The sign-sensitive term is
   \(+\omega_N2^N\); no \(3x-1\) conclusion is asserted.

2. In the cited anchor convention, positive run depths \(d_i\) and positive
   intervening gaps \(g_i\) generate
   \(D_{N+1}=D_N+d_N\),
   \(H_{N+1}=H_N+g_N+d_{N+1}\),
   \(C^a_{N+1}=3^{d_N}C^a_N+2^{H_N}(2^{g_N}-1)\), with empty stage zero,
   \(P^a_N=3^{D_N}\), \(Q^a_N=2^{H_N}\),
   \(\bar r_N=[-C^a_N(P^a_N)^{-1}]_{Q^a_N}\), and
   \(a^a_N=(P^a_N\bar r_N+C^a_N)/Q^a_N\).  Put
   \(G_N=\sum_{k<N}g_k\) and \(n_N=D_N+G_N\).

3. **LEMMA 2 (candidate proof; tier 0).**  For every anchor word and every
   stage \(N\geq1\),
   \(H_N+d_0=n_N+d_N\); the integer
   \(2^{d_0}\bar r_N-1\) is exactly the tape residue
   \(R_{n_N+d_N}\) of
   \(1^{d_0}0^{g_0}\cdots1^{d_N}\); and on its orbit
   \(x_{n_N+d_N}+1=3^{d_N}a^a_N\).  Thus \(a^a_N\) is the anchor mantissa.

4. **THEOREM 3 (candidate proof; tier 0).**  For every anchor word and every
   stage (including the trivial stage zero), \(a^a_N\leq P^a_N\).  Hence the
   cited transfer page's high-lift alternative can occur only at the equality
   boundary \(a^a_N=P^a_N\).

5. **THEOREM 4 (candidate proof; tier 0).**  For every anchor word and every
   stage \(N\geq1\), equality \(a^a_N=P^a_N\) implies
   \(2^{g_{N-1}}\equiv1\pmod{3^{d_{N-1}}}\), hence
   \(2\,3^{d_{N-1}-1}\mid g_{N-1}\), so \(g_{N-1}\) is even.  This is only
   necessary.  In the author's bounded census, 7,134 of 12,108 divisible
   stage-cases are non-boundary; under the census's size ordering the first is
   \(d=(1,1,1),g=(1,2),N=2\), with \(a^a_2=3\ne9=P^a_2\).  There are 4,974
   boundary cases in the wider formal census, first
   \(d=(1,1),g=(2),N=1\), with \(a^a_1=P^a_1=3\) and \(C^a_1=3\); all are
   outside the next fence.

6. **COROLLARY 5 (tier 0).**  Inside the cited `band_to_digit_transfer`
   object's own fence \(3\nmid C^a_N\), asserted there to be exactly the
   condition that \(g_{N-1}\) is odd, Theorem 4 excludes the equality
   boundary.  Consequently that page's high-lift branch is empty on every
   admitted word, its proposed high-lift outright-kill marginal fires on none,
   and its low branch is only the already-filed coset route.  The other two
   marginal items (weakening to `B` alone and the frontier rate) are explicitly
   left untouched.  This consequence is about a tier-0 lead on L528's ladder,
   not about L527, L528, L529, or Collatz itself.

7. **THEOREM D (candidate proof; tier 0).**  For every parity word and every
   \(N\geq0\), the \(N\)-th binary digit of the 2-adic residue \(\nu(w)\) is

   \[
   \operatorname{bit}_N\nu(w)=(a_N+\omega_N)\bmod2,
   \qquad a_N=[C_NQ_N^{-1}]_{A_N}.
   \]

   For a word satisfying the expressly named `DIV*` and `H1` fences, the
   `TIF*` demand is therefore equivalent to
   \(a_N\not\equiv\omega_N\pmod2\) for infinitely many \(N\).  For fixed odd
   \(P\geq3\) with \(\gcd(C,P)=1\), the zero-letter case is exactly the cited
   fixed-modulus long division of \(-C/P\); on one-letters the conductor moves
   and the \(+\omega_N\) correction is essential.

8. **Explicit scope fence.**  The page proves no orbit exclusion and no
   Archimedean/2-adic comparison.  Theorem 1 normalizes a representation and
   removes a case split only.  Theorems 3--4 re-scope a separate tier-0 lead.
   The carry-split question is expressly left on another lead.

9. **Reproducibility surfaces.**  The author driver claims stdlib/exact-integer
   exhaustive checks for every binary word of length at most 12 (8,190 words)
   and every anchor word with at most 3 gaps, depths at most 3, and gaps at most
   6 (54,486 stage-cases).  It claims 17 checks, zero failures, 4,974 boundary
   cases, 12,108 divisible cases of which 7,134 are non-boundary, plus four
   explicitly firing mutations: sign-flipped tape residue, one-step-shifted
   dictionary time, odd-instead-of-even boundary law, and deletion of the
   \(+\omega_N\) digit correction.  Committed `results.json` has no warrant;
   only a frozen-byte rerun can support those numbers.

## Weakest steps re-derived before disclosure

### W1: the anchor-to-tape dictionary and its exact time

The index identity follows without dynamics:

\[
H_N=G_N+\sum_{j=1}^N d_j=G_N+D_N+d_N-d_0,
\]

so \(H_N+d_0=n_N+d_N\).  If an anchor mantissa is \(m_j\) and its block
starts at \(x=2^{d_j}m_j-1\), then \(d_j\) consecutive odd steps give
\(3^{d_j}m_j-1\).  Requiring a zero run of length \(g_j\) followed by the
next block start gives the exact recursion

\[
2^{g_j+d_{j+1}}m_{j+1}=3^{d_j}m_j+(2^{g_j}-1).
\]

Iterating it is precisely
\(2^{H_N}m_N=3^{D_N}m_0+C^a_N\).  Since \(C^a_N\) and \(3^{D_N}\) are odd,
the least solution \(\bar r_N\pmod{2^{H_N}}\) is odd; hence
\(2^{d_0}\bar r_N-1\) is in the correct range modulo
\(2^{H_N+d_0}\).  Reducing the full congruence to every prefix modulus is the
fragile sufficiency point: it must force each intermediate mantissa odd, not
merely the final affine identity.  If it does, the seed has exactly the stated
block parities, and uniqueness of the parity-vector residue identifies it with
\(R_{n_N+d_N}\).  At the last block exit the direct formula above gives
\(x_{n_N+d_N}+1=3^{d_N}m_N=3^{d_N}a^a_N\).  I will attack the intermediate
oddness/sufficiency implication rather than assume it from the affine endpoint.

### W2: boundary equality propagated backward

For a tape endpoint with conductor \(A\), set \(\delta=A-a\geq1\).  On a
one-letter, the selected time-\(N\) lift is either \(e=a+A\) or \(e=a\).
With new conductor \(3A\), the corresponding deficits are respectively

\[
\delta'=(3\delta-1)/2,
\qquad
\delta'=(3A+3\delta-1)/2.
\]

Thus \(\delta'=1\) can only arise from the first branch with \(\delta=1\);
equality propagates backward through an entire one-run.  A zero-letter is
multiplication by \(2^{-1}\) modulo the odd conductor.  At any block exit of
length \(d\), direct iteration gives \(a\equiv-1\pmod{3^d}\).  The boundary
\(a^a_N=P^a_N\), combined with W1, is exactly \(\delta=1\) at the last block
exit, hence also at its start.  Backward transport over the preceding zero-run
then makes the preceding block exit congruent to
\(-2^{g_{N-1}}\), while its block-exit congruence is \(-1\) modulo
\(3^{d_{N-1}}\).  Therefore
\(2^{g_{N-1}}\equiv1\pmod{3^{d_{N-1}}}\).  The vulnerable points are the
boundary-to-deficit identification, branch orientation, and the modulus of the
preceding block; each will be attacked independently.

### W3: the digit formula and the infinite-bit consequence

Write \(R_{N+1}=R_N+b_N2^N\), \(b_N\in\{0,1\}\).  At time \(N\), the two
lifts have endpoints \(a_N\) and \(a_N+A_N\).  Since \(A_N\) is odd, the
required next parity obeys
\(\omega_N\equiv a_N+b_N\pmod2\), hence
\(b_N=(a_N+\omega_N)\bmod2\).  This proves the finite digit identity once the
parity-vector convention is fixed.  It does **not by itself** prove the
`TIF*` iff: that sentence is valid without an unverified dependency only if
`TIF*` is definitionally the condition that these digits equal one infinitely
often under the named `DIV*` and `H1` fences.  I will inspect that exact cited
surface and classify definition versus theorem consumption.

## Fixed attack list

Each attack below names a killing input.  An attack that overlaps the first
cycle will later be dropped or redirected; the comparison file will preserve
that decision.

1. **Universal transition table.**  Exhaust all symbolic cases
   \((A,a,\omega)\) with odd \(A\), \(0\leq a<A\), and both residue lifts.
   A killing input is a triple for which lift uniqueness fails or the selected
   next endpoint is outside \([0,3^\omega A)\).
2. **Seed-first tape enumeration (route candidate).**  Enumerate residues
   \(R\in[0,2^N)\), derive their words by actual orbit iteration, and compare
   endpoint, carry recurrence, canonical residue, digit, and reassembly.  This
   reverses the author's word-first generation.  A killing input is an exact
   \((N,R,w,A,C,a)\) violating any displayed identity.
3. **Backward/preimage tape construction (route candidate).**  Construct the
   unique residue from the final parity letter backward using modular inverse
   branches, not by the author's repeated forward orbit tests.  A killing input
   is a word for which the backward residue disagrees with direct realization
   or violates all-low/digit formulas.
4. **Anchor intermediate-parity attack.**  Compute every intermediate
   mantissa from the affine anchor recursion and independently simulate the
   tape seed.  A killing input is \((d,g,N,j)\) whose final congruence holds but
   whose intermediate mantissa is even, whose claimed zero/one run is not
   realized, or whose tape time/residue differs.
5. **Beyond-author-bound anchor attack.**  Deterministically cover a larger
   exact box and targeted large-order cases (including stages and exponents
   beyond 3/3/6).  A killing input is an anchor tuple with
   \(a^a_N>P^a_N\), or a boundary tuple for which
   \(2\,3^{d_{N-1}-1}\nmid g_{N-1}\).
6. **Boundary proof branch audit.**  Check the two exact deficit-transition
   formulas and propagate equality backward block by block.  A killing input
   is a valid endpoint transition with terminal deficit one but predecessor
   deficit other than one, or a boundary whose preceding block congruences do
   not yield the stated order.
7. **Converse and “smallest” surface.**  Enumerate in the author's stated
   bounded domain using an independently declared size/lexicographic order.  A
   killing input is an earlier divisible non-boundary tuple, failure of the
   printed witness, or disagreement with 12,108/7,134/4,974.
8. **Scope-entailment attack on Corollary 5.**  After the attack list freezes,
   read only the cited pinned dependency pages and check the exact high/low
   branch predicate and the equivalence
   \(3\nmid C^a_N\iff g_{N-1}\) odd.  A killing input is an admitted word on
   the cited page that takes the high branch, or a consequence that uses an
   unverified assertion rather than definitions plus the audited theorem.
9. **`TIF*` entailment attack.**  Read the exact pinned L601 definition and
   distinguish terminology from its equivalence theorem.  A killing input is a
   word satisfying the stated fences for which the infinite-bit condition is
   not the definition used, or any load-bearing use of L601's tier-0 theorem.
10. **Consequence-sentence audit.**  Separately attack canonicality, tightness,
    “high branch never inhabited,” “all boundary cases outside scope,” “low
    branch is the coset route,” and “other marginals untouched.”  A killing
    input is a counterexample to any consequence even if its preceding display
    survives.
11. **Frozen author rerun.**  Run the exact command from the extracted evidence
    directory and compare every printed row and close count.  A killing input
    is any printed mismatch, exception, nonzero failure count, or changed
    committed-output count.
12. **Seventeen-site mutation-teeth audit.**  In separate scratch copies,
    falsify the content guarded by each `report(...)` site, not merely the four
    advertised mutants.  A killing input is a mutation that makes the guarded
    assertion false while the process still exits zero or whose first failure
    does not identify the intended check.
13. **Finite/universal fence audit.**  Confirm that finite census output is
    offered only as bounded evidence and that every universal sentence instead
    has an exact derivation.  A killing input is any universal consequence whose
    only support is one of the finite boxes.
14. **Dependency audit.**  Enumerate declared and prose-consumed premises and
    join them to the live ledger.  A killing input is a load-bearing row below
    tier 1, a stale row, a missing citation, or a tier-0 equivalence theorem
    used as though verified.
15. **Structurally disjoint reproduction.**  After learning the first
    verifier's route, choose from the seed-first, backward/preimage, or a third
    algebraic state-machine route so the final reproduction shares neither the
    author's word-first/repeated-orbit primitive nor the first verifier's
    primitive.  A killing input is any exact count or witness on which the
    three routes disagree.  No firing-certificate loop will stop before the
    block containing its probe point; all blocks with start at most that point
    will be visited.

