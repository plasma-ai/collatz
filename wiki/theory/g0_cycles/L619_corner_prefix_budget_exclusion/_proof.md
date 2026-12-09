---
name: theory/g0_cycles/L619_corner_prefix_budget_exclusion/_proof
desc: |
  Proof dossier for L619: part I the unconditional corner-prefix
  budget theorem (the Y-invariant identity, the adjacent-swap exact
  tail minimum, the safe rational cap, the mod-4 minimality residue);
  part II the L588-conditional coefficient branch, fenced; part III
  the k <= 25 exhaustive threshold envelope at computational-evidence
  standing.
tags: []
sources: []
created: 2026-07-30T05:41:06Z
updated: 2026-12-09T08:21:53Z
---

# theory/g0_cycles/L619_corner_prefix_budget_exclusion/_proof

[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/_index|..]]

***

Notation as in the statement block: the shortcut map \(T\), the corner
cell \((K, A)\), \(\Delta = 2^A - 3^K\), \(T = 3^K/\Delta\),
\(t_0 = \lfloor T\rfloor\), \(X^*\), \(D = X^* - t_0\), and for a
length-\(k\) shortcut parity prefix the odd-step counts \(f_i\)
(\(f = f_k\)) and the carry budget

\[
B_k=\sum_{\substack{0\le i<k\\ T^i(x)\ \mathrm{even}}}
      \frac{2^i}{3^{f_i}} \;=\; \frac b{3^f},
\tag{1}
\]

with the integer pair maintained exactly by

\[
(f,b)\longmapsto
\begin{cases}
(f+1,\,3b),&\text{on an odd step},\\
(f,\,b+2^k),&\text{on an even step at time }k.
\end{cases}
\tag{2}
\]

## Part I — the unconditional theorem

### 1. The +1 sign-site gives an exact monotone budget

Put \(x_i = T^i(x)\). The normalized quantity

\[
Y_i=\frac{2^i(x_i+1)}{3^{f_i}}
\]

is unchanged at an odd step, because \(x_{i+1}+1 = 3(x_i+1)/2\). At an
even step at time \(i\),

\[
Y_{i+1}-Y_i=\frac{2^i}{3^{f_i}} .
\]

Consequently

\[
\frac{2^k(x_k+1)}{3^f}=x+1+B_k .
\tag{4}
\]

This is precisely where the \(+1\) enters. In the affine carry
\(2^k x_k = 3^f x + \rho_k\), (4) gives

\[
\rho_k=3^f(1+B_k)-2^k .
\tag{5}
\]

The sign is positive-lane data; replacing \(3n+1\) by \(3n-1\) does not
preserve (1)–(5). (\(B_k\) is thereby the classical cycle-equation
numerator \(\rho_k\) reparametrized — the novelty of this dossier is the
transfer in §2, never the functional.)

If the orbit closes at the cell — \(x_A = x\) with \(f_A = K\) — then
[[theory/g0_cycles/L371_t_equals_f/_index|L371]](i)'s \(T = 3^K/\Delta\) yields

\[
B_A=\Bigl(\frac{2^A}{3^K}-1\Bigr)(x+1)=\frac{x+1}{T} .
\tag{6}
\]

### 2. The least possible tail budget (the adjacent-swap minimum)

After the prefix there remain \(K-f\) odd steps and \(A-k-(K-f)\) even
steps. In two adjacent tail positions, changing `even, odd` to
`odd, even` multiplies the contribution of that even step by \(2/3\);
all later contributions are unchanged because both orders exit the pair
with the same time and odd count. Repeated adjacent swaps therefore show
that the least tail budget has every remaining odd step first and every
remaining even step last. Its exact value is the geometric sum

\[
R_{\min}(k,f)=\frac{2^A-2^{\,k+K-f}}{3^K} .
\tag{7}
\]

Equations (6)–(7) force every corner-cell closure to obey

\[
B_k \;\le\; B_A-R_{\min}(k,f)
      \;=\;\frac{x}{T}-1+2^{k-f}\Bigl(\frac23\Bigr)^K
      \;=\;\frac{x-F}{T}+(2^{k-f}-1)\Bigl(\frac23\Bigr)^K ,
\tag{8}
\]

where the last form uses L371's \(F = T(1-(2/3)^K)\). This is the
transfer from the real corner threshold to the 2-adic shared-prefix
state.

### 3. A safe rational cap with no floating point

Here \(T > t_0\) STRICTLY, not merely \(T \ge t_0\): the certified floor
([[theory/g0_cycles/L370_duty_atlas_descent/_index|L370]](3)) gives the weak
inequality, and \(T\) is not an integer because \(\Delta \nmid 3^K\) —
every divisor of \(3^K\) is a power of 3, while

- \(\Delta \equiv 2 \pmod 3\): \(A\) is odd, so
  \(2^A \equiv (-1)^A \equiv 2 \pmod 3\) and \(3^K \equiv 0\); hence
  \(\gcd(\Delta, 3) = 1\), and
- \(\Delta \equiv 7 \pmod 8\): \(K\) is even, so \(3^K \equiv 1 \pmod
  8\), and \(A \ge 3\) gives \(2^A \equiv 0 \pmod 8\); with
  \(\Delta > 0\) this forces \(\Delta \ge 7 > 1\).

Since also \(x \le X^*\)
([[theory/g0_cycles/L230_w92_closing_price/_index|L230]]),

\[
\frac{x}{T}-1<\frac{X^*}{t_0}-1=\frac D{t_0} .
\tag{9}
\]

For \(k\le122\), \(2^{k-f}\le2^{122}\). Also \((2/3)^3 = 8/27 < 1/2\),
\(K > 591\), and \(t_0 < 2^{74}\). Hence

\[
2^{k-f}\Bigl(\frac23\Bigr)^K
 <2^{122-\lfloor K/3\rfloor}
 \le2^{-75}<2^{-74}<\frac1{t_0} .
\tag{10}
\]

Combining (8)–(10),

\[
B_k<\frac{D+1}{t_0} .
\tag{11}
\]

Because \(B_k = b/3^f\) with integer \(b\), the strict budget predicate
\(b\,t_0 > (D+1)3^f\) contradicts (11): every class it prunes contains
no odd \(x \in (T, X^*]\) whose orbit closes at the cell. The argument
consumed only orbit closure — never minimality — so no pruned class
member is an ELEMENT of any \(T\)-cycle at the cell. Equality
\(b\,t_0 = (D+1)3^f\) is deliberately not pruned. This proves clause (i)
of the statement.

### 4. The mod-4 minimality residue

A nontrivial \(T\)-cycle minimum \(x > 1\) is odd (an even member's half
is a smaller member). If \(x \equiv 1 \pmod 4\) and \(x > 1\), then
\(3x+1 \equiv 0 \pmod 4\), so \(T(x) = (3x+1)/2\) is even and
\(T^2(x) = (3x+1)/4 < x\) (equivalent to \(x > 1\)) — contradicting
minimality. So every nontrivial cycle minimum satisfies
\(x \equiv 3 \pmod 4\), and a class enumeration over
\(x \equiv 3 \pmod 4\) prefixes loses no corner-cell cycle minimum.
This proves clause (ii). \(\square\)

## Part II — the L588-conditional coefficient branch (FENCED: not part of the minted claim)

Everything in this part is conditional on
[[theory/g0_cycles/L588_corner_window_word_faithfulness/_index|L588]] — an OPEN
row, own-chain candidate — and is recorded here at conditional standing
only. Its independent verification returned a statement-surface
refutation of L588's unqualified descent-index sentence (exact witness
\(x = 1\): \(j = 1\) is a word-descent index while the orbit of 1 never
strictly descends); the sentence is REPAIRED on the L588 row with the
explicit \(x > X_w\) frame its own proof derives, and every
corner-window element satisfies \(x > X_w\) (the window sits above
\(1.35\,X_w\)), so the FRAMED sentence — the row's statement of
record — is exactly what this part cites. The remaining condition is
L588's own standing (open row, candidate; the re-verification of its
repaired dossier refuted it as stated on three scope surfaces, with the
word-faithfulness mathematics surviving, so its repair and a further
independent audit are its open debt), never a missing qualifier.

For an odd landing after \(j\) Syracuse steps, the coefficient decision
is \(2^{c_j} \gtrless 3^j\); equality is impossible by unique
factorization. L588(framed), on the corner window and for \(j \le 122\),
makes the word decision agree with integer descent. An arbitrary
shortcut prefix with \(2^k > 3^f\) reaches the same \(f\)-th odd landing
after possibly more halvings; all times after the last prefix odd step
are even steps, so the \(f\)-th Syracuse landing has shortcut time
\(\ge k\) and its landing coefficient satisfies
\(2^{c_f} \ge 2^k > 3^f\). L588(framed) therefore supplies an actual
descent — incompatible with being a cycle minimum. Likewise a return
equality \(T^i(x) = x\) within the prefix (\(i \le k\)) would be an odd
landing \(j \le 122\), which L588(framed) makes strictly above or below
\(x\), never equal. This is the exact scope of the "no first-descent
discrepancy" clause: conditional on L588 and the corner window, never
asserted for arbitrary small starts.

## Part III — the k <= 25 exhaustive threshold envelope (computational evidence)

For a shortcut word with \(f\) odd steps, write
\(2^k T^k(x) = 3^f x + \rho\). When \(2^k > 3^f\), its exact descent
threshold is \(\rho/(2^k - 3^f)\). The residue classes
\(x \equiv 3 \pmod 4\) modulo \(2^{25}\) exhaust all length-25 shortcut
parity prefixes beginning with two odd steps (the parity prefix depends
only on the residue mod \(2^{25}\); the low-bit recurrence is reversible
one bit at a time). (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) The route's evidence enumerated all
\(2^{23} = 8{,}388{,}608\) such residues and all 25 prefix indices with
exact integers: the largest threshold is

\[
\frac{3256367903}{2428309}
\qquad(\text{at } k=24,\ f=15),
\]

and the exact comparison
\(3256367903/2428309 < 11235001691093021257303\) (the first odd
corner-window integer) proves that at \(k \le 25\) every word descent is
an integer descent throughout the window, while word ascent implies
integer ascent directly from \(\rho > 0\). The same enumeration found
zero return equalities and zero equalities at the safe budget boundary.
This finite component is computational evidence on the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/_index|census
route]]'s evidence pages, never a kernel theorem, and the dossier does
not extrapolate the finite threshold maximum past horizon 25.

## Dependency and statement-strength audit

- **[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]] (tier 1
  on the refutation review filed under its `evidence/verify/`; its kernel
  declaration is retained):**
  a cycle traversal satisfies the exact cycle equation; a cycle minimum
  cannot have a preceding strict descent.
- **[[theory/g0_cycles/L230_w92_closing_price/_index|L230]] /
  [[theory/g0_cycles/L370_duty_atlas_descent/_index|L370]] (both tier 0,
  author-recorded):** carry
  \(X^*\) and the certified corner floor \(t_0\) (with the window's odd
  count); this dossier never recomputes \(\lfloor 3^K/\Delta\rfloor\) —
  the evidence verifies the derived integer facts only.
- **[[theory/g0_cycles/L371_t_equals_f/_index|L371]] (tier 0,
  author-recorded):**
  \(T = 3^K/\Delta\), \(F = T(1-(2/3)^K)\), the positive strip width.
- **[[theory/g0_cycles/L588_corner_window_word_faithfulness/_index|L588]]
  (open, own-chain candidate):** consumed ONLY in part II, which is
  fenced out of the minted claim.
- The lemma applies only to the intersection of a class with
  \((T, X^*]\), only at this \((K, A)\), and only for \(k \le 122\).
- The \(+1\) sign-site is (4)–(5); no twin-map covariance claim is
  made.
