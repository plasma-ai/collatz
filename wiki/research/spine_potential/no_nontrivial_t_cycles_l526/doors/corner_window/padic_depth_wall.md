---
name: research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/padic_depth_wall
title: The p-adic depth wall at the corner's pivot cell
desc: |
  The carry target's local structure is exactly the dynamics: mod 2^h
  the carry set decodes to the forward orbit (Terras-Everett), mod
  3^m to the branching backward orbit. The 2-adic one is closed by a
  certified deficit >= 9.8e19 bits, the 3-adic one empty by theorem
  below depth A/6 (open above it), and every invertible modulus up to
  ~1.2e20 is blind. Each listed local direction is thus dynamics,
  fenced or walled below its threshold; the proposed survivor is a
  global oriented comparison at the full modulus. Tier 0, rungs per
  result.
tags: []
sources: []
created: 2026-07-31T14:29:00Z
updated: 2026-10-07T21:35:31Z
---

# The p-adic depth wall at the corner's pivot cell

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/_index|..]]

***

**Tier: 0 (author-recorded).** Rungs are stated per result; no verification
tier is asserted anywhere on this page.

**Independent fresh-context verification of the merged page bytes, verdict of
record (the batch fresh-context verification's report of record, retained at
[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/report|the verification report]],
in its depth-wall section): REFUTED-AS-STATED; the one false formal clause
is Theorem 5(iii).** The
least depth at which (ii) pins a corner cycle minimum is **46, not 47**:
the canonical form is the endpoint pinning
`3^46 < t_0 < X* < 2·3^46` (window length
`X* − t_0 = 5998557454460927500060 < 3^46 = 8862938119652501095929`),
and the old clause compared `3^m` against `X*` absolutely; the odd
depth-45 witness pair is on the verifier's report, retained at
[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/report|the verification report of record]]
beside that pass's preserved leg
[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/padic_depth_wall/verify_padic_depth_wall.py|verify_padic_depth_wall.py]],
which prints the pair and re-derives the corrected least depth. Theorems
1–4, 5(i), 5(ii), 5(iv), 6 and 7 survived the stipulated attacks
(refutation-failed), with the SAFE Theorem-4 constants pinned as
`9.8155e19` / `28.70` (the previously displayed `9.8156e19` / `28.71` are
not safe lower bounds). The same verdict also hit the page-wide closure
prose: Theorem 6 proves saturation only for \(m\le A/6\), so "every
feasible depth" and "only depths near \(K\) can bite" are not proved for
\(A/6<m<K\); `sieve_calibration.py` prints `status=pass` unconditionally;
and an unconditional local-census conclusion would rest on L573 and L619,
both tier 0. Those passages are re-scoped below (recorded 2026-10-07). The
(iii) repair is EXECUTED below; the wall's conclusions never leaned on the
47. Results 1–2 are the first attack pass's,
re-derived independently at its convergence pass; results 3–6 are that pass's
own; result 7 and the exact-constant corrections are the resolution pass's. Every
result is *elementary* — the value is that the local instrument family at
the corner is closed exactly below the thresholds stated, at the corner's own
constants, and that its best member is bounded rather than guessed.

## Setting

The corner cell and its canonical balanced 92-block pivot are as on
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/relative_phase_wall|relative_phase_wall]]:

\[
 K=205632218873398596256,\quad A=325919355854421968365,\quad
 \Delta=2^A-3^K>0,
\]
\[
 a=A_{92}=3542601694069804003,\quad k=K_{92}=2235132813841289089,
\]

with \(A=92a+89\), \(K=92k+68\), and for a cell \((a,k)\) the exact carry set

\[
 C(a,k)=\Bigl\{\textstyle\sum_{j=1}^{k}3^{k-j}2^{q_j}\;:\;
      0\le q_1<\cdots<q_k\le a-1\Bigr\}.
\]

Put \(H=a-k+1=1307468880228514915\) (odd, and \(1\le H<k\)). For
\(R=\{r_1<\cdots<r_\ell\}\subseteq[0,h)\) with \(\ell\le k\) write

\[
 F_{k,h}(R)=\sum_{j=1}^{\ell}3^{k-j}2^{r_j}\bmod 2^{h}.
\tag{1}
\]

## 1. The maximal-depth law — rung: candidate proof awaiting adversarial audit

> **Theorem 1.** At the pivot cell, \(C(a,k)\bmod 2^{H}\) has support exactly
> \((\mathbb Z/2^H\mathbb Z)\setminus\{0\}\); its multiplicity-one residues are
> exactly \(\{3^{k-1}2^{s}:0\le s<H\}\), each represented by the single literal
> carry
> \[
>   c_s=2^{H}(3^{k-1}-2^{k-1})+3^{k-1}2^{s};
> \tag{2}
> \]
> and if \(J(t)\) is the sum modulo \(2^H\) of the multiplicity-one residues of
> \(C+t\), then \(J(t)\equiv-3^{k-1}+Ht\pmod{2^H}\). Since \(H\) is odd, \(J\)
> recovers \(t\bmod 2^H\).

This is the first attack pass's Theorem A; Theorem 2 below is its exact
generalization and the form that should be used.

## 2. The general-depth law — same rung

> **Theorem 2.** Let \(1\le k\le a\) and \(1\le h\le a\). Then
> **(i)** \(F_{k,h}\) is injective on \(\{R\subseteq[0,h):|R|\le k\}\), and a
> bijection onto \(\mathbb Z/2^h\mathbb Z\) when \(h\le k\);
> **(ii)** for every \(r\in\mathbb Z/2^h\mathbb Z\),
> \[
>   \#\{c\in C(a,k):c\equiv r\ (2^h)\}=
>   \begin{cases}
>   \binom{a-h}{\,k-\ell\,}, & r=F_{k,h}(R),\ |R|=\ell,\ 0\le k-\ell\le a-h,\\
>   0,&\text{otherwise};
>   \end{cases}
> \tag{3}
> \]
> **(iii)** hence the support is
> \(\{F_{k,h}(R):\max(0,k-(a-h))\le|R|\le\min(h,k)\}\), of cardinality
> \(\sum_{\ell}\binom{h}{\ell}\) over that range, and the multiplicity-one
> classes are exactly those with \(k-\ell\in\{0,a-h\}\);
> **(iv)** \(h=a-k+1\) returns Theorem 1 verbatim.

*Proof.* The carry map is injective (successive least valuations recover
\(q_1,q_2,\dots\)). Because every position \(<h\) is below every position
\(\ge h\), a \(k\)-subset's low part occupies the *first* \(|R|\) ranks, so its
coefficients are exactly \(3^{k-1},\dots,3^{k-|R|}\) and \(c\bmod
2^h=F_{k,h}(R)\). Injectivity of \(F_{k,h}\): at the least
symmetric-difference position \(s\) all lower terms agree including their
coefficients, exactly one side contributes \(2^{s}\cdot\text{odd}\), and every
higher term is divisible by \(2^{s+1}\), so \(v_2(F(R)-F(R'))=s<h\). There are
\(a-h\) positions \(\ge h\), so \(k-\ell\le a-h\); every admissible \(R\)
completes in \(\binom{a-h}{k-\ell}\) ways, and the high terms vanish mod
\(2^h\). \(\binom{a-h}{k-\ell}=1\) iff \(k-\ell\in\{0,a-h\}\). ∎

**Corollary 2a (first-stage pivot fibers).** For a non-wrapping target
representative \(0\le t<\Delta-\max C\), containment \(\bar\phi(p)\in C+t\)
implies that \(\bar\phi(p)-t\bmod 2^h\) lies in the support of (3); the fiber
size is the displayed binomial. At \(t=0\) no lift is involved, since
\(\max C=2^{a-k}(3^k-2^k)<2^{a+k}<2^{A-76}<\Delta/4\).

At \(h=H\) the excluded density is \(2^{-H}\) — one class. At \(h=a\) it is
\(1-\binom{a}{k}2^{-a}\): by the \(5/8\)-pivot bound
\(\binom ak\le 8^{a}/(5^{k}3^{a-k})\) with \(3>2^{19/12}\), \(5>2^{37/16}\),

\[
 \binom ak 2^{-a}<2^{-(35k-20a)/48},\qquad 35k-20a=7377614603049038055,
\tag{4}
\]

so the allowed density at maximal depth is below \(2^{-1.537\times10^{17}}\).
Corollary 2a at \(h=a\) is therefore stronger than the \(h=H\) form by some
\(10^{17}\) bits, from the same bijection.

## 3. The decode is the forward orbit — rung: proved (elementary); classical

For \(y\in\mathbb Z/2^N\mathbb Z\) define the **twisted peel**: \(w_0=y\); while
\(w_{j-1}\ne0\), set \(r_j=v_2(w_{j-1})\) and
\(w_j=w_{j-1}-3^{-j}2^{r_j}\bmod 2^N\).

> **Theorem 3.** \(r_1<r_2<\cdots\), the peel halts in \(\ell(y)\le N\) steps,
> and \(y\mapsto R(y)\) is a bijection \(\mathbb Z/2^N\mathbb Z\to
> 2^{[0,N)}\) inverting \(G(R)=\sum_j3^{-j}2^{r_j}\). Let \(x>0\) be odd, let
> \(T\) be the shortcut map (\(z/2\), resp. \((3z+1)/2\)), and let
> \(\tau_1<\tau_2<\cdots\) be the times \(t\ge0\) with \(T^t(x)\) odd. Then
> \[
>  R(-x\bmod 2^N)=\{\tau_j:\tau_j<N\},\qquad
>  \ell(-x\bmod 2^N)=\#\{j:\tau_j<N\}.
> \tag{5}
> \]
> Consequently \(x\) lies on a \(T\)-cycle at the cell \((K,A)\) **iff** at
> \(N=A\) the peel has length \(K\) and
> \(\sum_{j=1}^{K}3^{K-j}2^{\tau_j}=x(2^A-3^K)\).

*Proof.* With \(u_j=3^jw_j\) one has \(r_j=v_2(u_{j-1})\) and
\(u_j=3u_{j-1}-2^{r_j}\); writing \(u=2^{v}m\) with \(m\) odd this is
\(2^vm\mapsto2^v(3m-1)\), so the odd part follows
\(m\mapsto(3m-1)/2^{v_2(3m-1)}\) and the valuation accumulates. From
\(u_0=-x\) and \(-(3x+1)=3(-x)-1\), induction gives \(u_j=-2^{\sigma_j}x_{j+1}\)
with \(x_{i+1}=(3x_i+1)/2^{v_i}\) and \(\sigma_j=v_1+\cdots+v_j\); hence
\(r_{j+1}=\sigma_j=\tau_{j+1}\), and the peel halts when \(\sigma_\ell\ge N\).
The cycle clause follows from
\(2^{\sigma_i}x_{i+1}=3^ix+\sum_{j\le i}3^{i-j}2^{\sigma_{j-1}}\) at \(i=K\),
since \(x,x_{K+1}\) are odd. ∎

**Novelty scope (load-bearing).** \(R(-x\bmod2^N)\) is the length-\(N\) parity
vector of \(x\), so the bijection clause of Theorem 3 — hence the
bijectivity of \(F\) in (1) — is the **classical parity-vector theorem**:
Terras, *A stopping time problem on the positive integers*, Acta Arith. 30
(1976), for this same shortcut map; Everett, Adv. Math. 25 (1977) 42–45; the
\(2\)-adic homeomorphism form in Lagarias, Amer. Math. Monthly 92 (1985) and
Bernstein–Lagarias, *The 3x+1 conjugacy map* (1996). What is new here is only
the corner packaging: the multiplicity law (3) and the pivot-cell reading.

**The wall (prose judgment, not theorem).** Reading the pivot's \(2\)-adic
digits *is* running the trajectory. No instrument whose content is "decode
\(\bar\phi(p)\) modulo \(2^h\) and read its subset or weight" can be cheaper
than orbit simulation, so the whole \(2\)-adic-depth family is
dynamics-equivalent and supplies no new arithmetic. The family's members read
the same datum as
[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/_index|L619]]'s prefix carry
budget, which is strictly sharper because it also consumes the size window
\((T,X^*]\).

## 4. The deficit of the whole 2-adic family — rung: proved (elementary)

> **Theorem 4.** At the pivot cell the depth-\(h\) criterion's strength
> (in bits, \(-\log_2\) of the allowed density) obeys
> \(\text{strength}\le h\le a=3.5426\times10^{18}\), because the support is
> nonempty. The source side obeys
> \(|P|=\prod_{i<92}\binom{A_i}{K_i}\ge2^{91k/2}>2^{1.0169\times10^{20}}\),
> from \(\binom nm\ge(n/m)^m\) and the exact inequality
> \[
>  a^2-2(k+1)^2=2558389371806087854029259416928767809>0 .
> \tag{6}
> \]
> Hence no depth closes the union bound: the deficit is at least
> \(9.8155\times10^{19}\) bits (exactly \((91k-2a)/2=196311882671417699093/2\)),
> a shortfall factor of at least \(28.70\) in the exponent.

Read plainly: sieving one block \(2\)-adically captures at most that block's
\(\approx1/92\) share of the census margin, and the census margin against
\(|S|=\binom AK\) is itself only \(\approx1.63\times10^{19}\) bits. The missing
\(91/92\) is exactly the oriented source-side control the demand still owes.

### 4a. The family's endpoints — rung: prose judgment over Theorems 3–4

Theorem 4 bounds the *one-block* sieve. The all-blocks version is not a
different instrument: reading every block's carry \(2\)-adically at once is
reading the whole exponent set, i.e. Theorem 3 at \(N=A\), whose criterion
("the peel of \(-x\) has length exactly \(K\)") applied across the whole
candidate window \((t_0,X^*]\) **is the floor-raise door**. So the
\(2\)-adic-depth family is a one-parameter family whose endpoints are already
on the chart:

- small \(h\): no exclusion at all (the constraint \(\ell\ge k-(a-h)\) is
  vacuous until \(h>a-k\));
- \(h=a\) at one block: Theorem 4's \(\ge9.8\times10^{19}\)-bit deficit;
- \(h=A\) across all blocks: the floor raise to \(X^*\).

By Theorem 3 every member is orbit simulation to depth \(h\), so **no member is
cheaper than its depth**: the surviving prefixes at depth \(h\) are exactly the
ballot-constrained parity words (odd-density held above \(K/A\approx0.6309\) at
every prefix), whose count grows like \(2^{0.9499h}\) while the window holds
\(\approx2^{72.3}\) integers — the search tree's waist near \(h\approx72\) is
\(\approx2^{68.7}\) nodes, the same order as enumerating the window outright.
The entropy counts in this paragraph are heuristic estimates, not certificates;
the two endpoint identifications are exact.

Consequence for the containment demand: this direction gives it nothing that
the floor-raise door does not already own.

## 5. The 3-adic mirror is the backward orbit — rung: candidate proof awaiting adversarial audit

> **Theorem 5.** Let \(1\le m\le K\) and \(c=\sum_j3^{K-j}2^{q_j}\in C(A,K)\).
> **(i)** \(c\equiv\sum_{i=0}^{m-1}3^{i}2^{q_{K-i}}\pmod{3^m}\): modulo
> \(3^m\) the carry reads only the \(m\) **largest** exponents, coefficient
> order reversed.
> **(ii)** If \(c=x\Delta\) then, with co-depths \(d_i=A-q_{K-i}\)
> (\(1\le d_0<\cdots<d_{m-1}\le A\)),
> \(x\equiv\sum_{i=0}^{m-1}3^{i}2^{-d_i}\pmod{3^m}\).
> **(iii)** \(3^{46}=8862938119652501095929\) satisfies
> \(3^{46}<t_0<X^*<2\cdot3^{46}\) — endpoint pinning, so the window length
> \(X^*-t_0=5998557454460927500060<3^{46}\) — hence \(m=46\) is the
> **least** depth at which (ii) pins a corner cycle minimum uniquely
> inside the window, from the top 46 exponents alone: uniqueness needs
> only \(3^m\) to exceed the window LENGTH, never \(X^*\) absolutely (the
> independent verification's correction; the odd depth-45 witness pair on the
> verifier's report shows \(m=45\) does not suffice).
> **(iv)** But the relation is **saturated at every depth \(m\le A/6\)** —
> see Theorem 6 — so (iii) determines \(x\) from the tail without excluding any
> \(x\); it is a reformulation, not a sieve. The decode branches: a residue determines each \(d_i\) only modulo
> \(2\) (\(2\) has order 2 mod 3), and each 3-adic digit costs a whole exponent
> choice out of the period \(2\cdot3^{m-1}\); at \(m=46\) that period is
> \(5908625413101667397286\). The map is neither injective nor surjective.

*Proof.* (i) \(3^{K-j}\equiv0\) iff \(j\le K-m\); reindex by \(i=K-j\).
(ii) \(3^K\equiv0\pmod{3^m}\) so \(\Delta\equiv2^A\); divide (i) by \(2^A\).
(iii) integer comparison. (iv) \(2\) is a primitive root modulo \(3^m\), and
\(2^{-d}\bmod3\) sees only \(d\bmod2\). ∎

The recursion behind (ii) is \(3z_{i+1}=z_i-2^{-d_i}\), i.e.
\(2^{d_i}z_i=3\cdot2^{d_i}z_{i+1}+1\) — the inverse Collatz step
\(y\mapsto(2^dy-1)/3\), whose branching is exactly (iv).

### 5a. Calibration at the reachable analogs — rung: computational evidence

The cells where \(\Delta=2^A-3^K\) is tiny relative to \(2^A\) — the convergent
cells of \(\log_23\) — have the corner's shape (a narrow window \(x\le T\)) and
are reachable. Over all 15 such cells with \(A\le24\):

- the depth-\(K\) relation of Theorem 5 leaves **exactly** the true cycles on
  every cell, 15 for 15 (the trivial cycle at \((2,1)\) and \((4,2)\) is
  recovered as a positive control);
- the depth-\(A\) criterion of Theorem 3 leaves **false** survivors — one at
  \((5,3)\), one at \((7,4)\), two at \((8,5)\), where the true count is 0;
- requiring both at once excludes **no more** than the better of the two, on
  any cell.

Sufficiency of the depth-\(K\) relation is **not** inherited by the corner: the
congruence leaves up to \(2^{A-K}=2^{1.2\times10^{20}}\) multiples of \(3^K\)
free there. Nor is Theorem 5 an algorithmic gain: with \(\zeta_0=x\) and
\(\zeta_{i+1}=(2^{e_i}\zeta_i-1)/3\), \(e_i=d_i-d_{i-1}\), the recursion is the
**inverse** Collatz step (357 matched, 0 mismatched over odd \(x<400\),
\(K\le6\)), so the reachable set is the set of \(x\) admitting a length-\(K\)
backward branch inside the valuation budget. **Forward is a line of cost \(A\);
backward is a tree of cost \(\approx\binom AK\).** The depth-\(K\) relation is
exact on small cells because the search there is exhaustive — because it *is*
finding the cycle.

**Lead, retired by Theorem 6 below.** The apparent gain was that the census
demand acquires a *structured* modulus: \(3^K\) has canonical digits with \(2\) a primitive root,
so \(R_K=\{\sum_{i<K}3^i2^{-d_i}\bmod 3^K\}\) carries an explicit
digit-by-digit generation rule, where \(\Delta\) has unknown factorization and
no digit structure. Whether \(R_K\) is equidistributed — or decidable below
enumeration — is the open question, and it is the same missing ingredient the
census route has always had.

## 6. Saturation: the 3-adic relation is empty below depth A/6 — rung: proved (elementary)

> **Theorem 6.** If \(A\ge6m\) then
> \[
>  R_m=\Bigl\{\textstyle\sum_{i<m}3^i2^{-d_i}\bmod 3^m\;:\;
>       1\le d_0<\cdots<d_{m-1}\le A\Bigr\}
>  =\{r\in\mathbb Z/3^m\mathbb Z:3\nmid r\}.
> \]
> Hence the depth-\(m\) relation of Theorem 5 excludes nothing beyond the
> elementary fact \(3\nmid x\).

*Proof.* \(\subseteq\): \(r\equiv2^{-d_0}\pmod3\in\{1,2\}\).
\(\supseteq\): given \(z_i\not\equiv0\pmod3\), the admissible \(d\)
(those with \(2^{-d}\equiv z_i\bmod3\)) form a class modulo \(2\); as \(d\)
runs over it, \(2^{-d}\bmod9\) takes exactly the three units congruent to
\(z_i\) mod 3, so \(z_{i+1}=(z_i-2^{-d})/3\) takes three distinct values mod
\(3\) and at least two are nonzero. So some admissible \(d\) lies in every
window of 6 consecutive integers, giving \(d_{m-1}\le6m\); at the last level
the modulus is \(3\) and only the mod-3 condition remains. Unrolling
\(z_i\equiv2^{-d_i}+3z_{i+1}\) gives \(\sum_i3^i2^{-d_i}\equiv r\). ∎

At the corner \(A/6=54319892642403661394\), so every depth up to
\(5.4\times10^{19}\) — including the pinning depth \(m=46\) of Theorem
5(iii) — is empty as a sieve. Theorem 6 says nothing for
\(A/6<m\le K\) (here \(K>A/6\)), and this page proves no bound there; at
\(m=K\), §5a prices evaluation as a backward tree of cost
\(\approx\binom AK\), a heuristic price rather than a proved lower bound.
The 3-adic direction is therefore closed by theorem for \(m\le A/6\) and
not closed above it.

## 7. Covering: every invertible modulus below the slack is blind — rung: candidate proof awaiting adversarial audit

> **Theorem 7.** Let \(1\le k<a\), \(s=\min(k,a-k)\), and let \(M\ge2\)
> with \(\gcd(M,6)=1\) and \(M\le s+1\). Then
> \[
>  \{\,c\bmod M:c\in C(a,k)\,\}=\mathbb Z/M\mathbb Z .
> \]
> In particular no such modulus excludes a single residue class. At the
> corner's pivot cell the bound is \(s+1=(a-k)+1=H=1307468880228514915\);
> at the full corner cell \((A,K)\) it is
> \(s+1=(A-K)+1=120287136981023372110\approx2^{66.7}\).

*Proof.* **(The cube.)** For \(i=1,\dots,s\) take the position blocks
\(B_i=\{2i-2,\,2i-1\}\) and freeze positions \(2s,2s+1,\dots,k+s-1\)
(available: \(k+s-1\le a-1\) exactly when \(s\le a-k\)). Choosing one
position from each \(B_i\) together with the frozen tail is a valid
\(k\)-subset for every choice vector, and the choice in \(B_i\) occupies
rank \(i\); so the carry value is
\(\mathrm{const}+\sum_{i\le s}v_i\varepsilon_i\) with
\(v_i=3^{k-i}2^{2i-2}\), \(\varepsilon_i\in\{1,2\}\) — i.e. a constant
plus the subset sums of \(\{v_1,\dots,v_s\}\). Each \(v_i\) is a unit
modulo \(M\) since \(\gcd(M,6)=1\). **(Growth.)** For nonempty
\(S\subseteq\mathbb Z/M\) and a unit \(v\):
\(|S\cup(S+v)|\ge\min(M,|S|+1)\) — otherwise \(S+v=S\), so \(S\) is
invariant under translation by \(v\), whose orbit through any point is all
of \(\mathbb Z/M\) (\(v\) a unit), forcing \(S=\mathbb Z/M\).
Induction over the \(s\) pairs gives at least \(\min(M,s+1)=M\) subset
sums. ∎

The growth step is the unit-pair case of Cauchy–Davenport-type sumset
growth, proved self-contained above; no covering statement is borrowed. The
theorem is sufficient-only: the observed covering threshold (§8) is far more
generous, but everything beyond \(s+1\) rests on counting evidence, not on
this proof.

**What it retires.** Any sieve at any modulus \(M\) coprime to 6 with
\(M\lesssim1.2\times10^{20}\) — in particular every computationally
feasible \(M\), and every small prime \(p\mid\Delta\) — carries zero
information about the carry target: the image is everything. This proves,
below the slack bound, the general form of L573's fixed-conductor fence and
retires the invertible-local-congruence family by theorem rather than by
census. It is exactly the regime split of §8: the only moduli with any
structure are the non-invertible directions \(2^h\) (Theorem 2: exact
non-covering law — and Theorem 3: it is the forward orbit) and \(3^m\)
(Theorem 6: covering up to \(3\nmid r\) below depth \(A/6\)), and the
one modulus above the covering threshold is \(\Delta\) itself, where
locating the census margin is the whole problem.

## 8. The local census — rung: prose judgment over cited results

- \(\bmod\ 2^h\): the forward orbit (Theorem 3); its deficit bounded by Theorem 4.
- \(\bmod\ 3^m\): the backward orbit tree (Theorem 5); **empty as a sieve at
  every depth \(m\le A/6\)** (Theorem 6); depths \(A/6<m\le K\) are not
  closed here (at \(m=K\), §5a's heuristic price is a
  \(\binom AK\)-cost tree).
- \(\bmod\ p\) for odd \(p\mid\Delta\): fenced by L573's fixed-prime conductor
  test — prime-local reads assemble only into full-modulus conclusions.
- Archimedean-only: fenced by L5.
- Translation-invariant anything: walled by `relative_phase_wall` §1/§4/§6.
- \(\bmod M\), \(\gcd(M,6)=1\), \(M\le\min(K,A-K)+1\approx1.2\times10^{20}\):
  fully covered (Theorem 7) — a covered modulus excludes nothing.

**Where the covering threshold sits.** Below the slack bound the covering is
Theorem 7's, by proof. Beyond it the evidence is computational: for the
reachable analog cells the image \(C(A,K)\bmod M\) is *all* of
\(\mathbb Z/M\) for every tested modulus coprime to 6 once \(\binom AK\)
exceeds \(M\) by a modest factor (5 cells, 12 moduli; the failures at small
\(\binom AK\) are forced by \(|\text{image}|\le\binom AK\)) — the observed
threshold is far more generous than the proved one.
A modulus whose image is everything excludes nothing. Against this,
\(\binom AK<2^{A-74}<\Delta\) is exact (the scarcity certificate,
\(35K-20A-3552=678740543480511498108>0\)). So \(\Delta\) sits **above** the
covering threshold and every smaller modulus below it, the gap being exactly the
census margin \(\approx1.63\times10^{19}\) bits. This is the general form of
L573's fixed-conductor fence — now a theorem below the slack bound (Theorem
7) — and the only exceptions are the two non-invertible directions —
\(2^h\), where Theorem 2 gives the exact non-covering image and Theorem 3
names it the forward orbit, and \(3^m\), where Theorem 6 gives covering below
depth \(A/6\).

Every local direction at the corner is therefore dynamics, fenced or walled.
The surviving object is a **global** oriented comparison at the full modulus
between the pivot target's coefficient and the 91-block source push-forward,
with no absolute values and no p-adic decode. The word "every" is scoped to
the six directions listed; this is a census, not a classification theorem.
It is conditional: the \(3^m\) leg is closed only for \(m\le A/6\), and
the \(\bmod\ p\) leg rests on L573 (proved, tier 0).

## 9. Design record

- **Recorded content-blind (not a usable instrument).** The full-modulus cone
  read: for \(E=A-74-a-k=320141621346510875199\) and every
  \(1\le\xi\le2^{E-2}\), the coefficients \(f_\xi(0)=\sum_{c\in C}e_\Delta(\xi
  c)\) lie in \(0<\arg<2\pi\xi2^{-E}\le\pi/2\), and the named translate
  \(t_*=(\Delta-1)/2\) moves every odd-frequency summand into the third
  quadrant. True, and true **for any subset of \([1,\Delta2^{-E})\)
  whatsoever**: the only hypothesis consumed is \(\max C<\Delta/4\), and the
  translation behavior is the character covariance
  \(f_\xi(t)=e_\Delta(\xi t)f_\xi(0)\). It clears the §8 translation
  pre-filter on the letter while being blind to the target's content, which is
  the recorded \((7,5)\) vacuity in a new coordinate.
- **Sign and twin.** The \(+1\) enters as the carry monomials themselves. At
  the corner cell no positive twin cycle exists at all: the twin needs
  \(\sum=x(3^K-2^A)>0\) against \(\Delta>0\). The twin test therefore belongs
  at the inhabited twin cells \((2,3)\), \((7,11)\) (as
  `degree_two_carry_forms` §7 records), never at the corner's own cell.
- **Fences.** No divisor of \(\Delta\) is selected; \(2^h\) and \(3^m\) are
  coprime to the odd \(\Delta\) and enter only as necessary conditions on the
  literal integer \(\bar\phi(p)\). No new \(\mathbb Z\)-linear carry functional
  (the laws are nonlinear multiplicity statements), so the carry_collapse
  one-sided pre-filter is respected. No interval cover is constructed, so the
  interval-cover certificate floor is inapplicable. Being a wall plus exact laws, this page
  excludes no word and owes no twin exclusion: L5, L118, L167 are untouched.

## 10. Evidence

`evidence/padic_depth_wall/main.py`, standard library only, prints one line
per check; expected terminal line `status=pass`. It carries 19 checks:
the corner block quotients and side conditions recomputed from \(A,K,92\); the
certificate \(\Delta>2^{A-74}\) from a Mercator-series enclosure with an exact
rational tail bound, cross-checked against libmpdec at 250 digits and against
L619's banked corner floor \(t_0=11235001691093021257301\) (all 23 digits);
the wall page's scarcity reduction \(35K-20A-3552=678740543480511498108\);
the extremal carry identity brute-forced at 78 cells; Theorem 1 at 49 cells
and 734 translation rows; Theorem 2 at 650 (cell, depth) pairs; Theorem 4's
two binomial bounds validated for \(n\le29\) plus (6); the cone read and its
structure-blindness control at cell \((9,6)\), modulus \(680961\); the twin
moment split with its \(H\ge2\) side condition and the three real twin cycles;
Theorem 3 over 1600 \((x,N)\) rows with the peel bijective mod \(2^n\),
\(n\le12\); Theorem 5 over 37002 congruence rows plus the real-cycle
instances and the branching counts (18 of 27 residues hit at \(m=3\), maximal
fiber 90).

`evidence/padic_depth_wall/resolve_check.py` is the independent fourth
implementation (series-free and ln-free certificates: square-and-compare
bit extraction for \(\log_23\) plus a directed-rounding integer-sqrt chain,
reproducing \(\Delta>2^{A-74}\), all 23 digits of \(t_0\), and \(T<X^*\);
the top-position recursion for enumeration; expected values recomputed from
the statements). Its 12 checks cover Theorems 1–6 with fresh data choices
(including exact saturation at the \(A=6m\) boundary for Theorem 6, and the
cone read's content-blindness at a different cell and modulus), Theorem 4's
exact constants both directions (pinning the safe forms 9.8155e19 / 28.70),
and Theorem 7 (the growth lemma exhaustively at \(M\le11\); the covering
statement by a rank-aware DP at every cell \(a\le24\) plus targeted cells
to \(M=37\) including composite \(M=25,35\); the cube construction realized
at \(s=M-1\); the \((8,5)\), \(M=13\) non-covering control). Terminal line
`status=pass`; re-run the instrument to check the stated cases.

`evidence/padic_depth_wall/sieve_calibration.py` carries §5a: the 15 reachable
analog cells with \(A\le24\), each cell's true cycles by orbit simulation,
the depth-\(h\) survivor counts at every depth, the depth-\(m\) reachable-set
sizes against their moduli, and the head/tail synergy test. It prints
`status=pass` unconditionally (it has no aggregate gate), so that line is
not evidence; re-run it and read the printed counts.
