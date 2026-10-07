---
name: research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/pushforward_dilation_ladder
desc: |
  Closed (refuted): the oriented push-forward comparison, and the proof
  that the whole dilation/covariance genre is content-blind. The
  factor-mismatch certificate kills the common-G ladder shift; the
  ladder/monodromy/Fourier/covariance/bit-recursion algebra holds for
  arbitrary weights on the 2-3 monomials, so it cannot imply
  emptiness (the 5n+1 rigs are inhabited). An escape must consume
  character additivity at the literal Delta; the survivor spends the
  margin binom(A,K) < 2^(A-74) < Delta.
tags: []
sources: []
research_state: closed
review_status: unreviewed
created: 2026-07-31T19:05:00Z
updated: 2026-10-07T21:15:51Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/pushforward_dilation_ladder

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/pushforward_dilation_ladder/evidence/_index|evidence/]]: Machine evidence for the pushforward_dilation_ladder lead: main.py
drives four stdlib-only exact-arithmetic engines — the corrected
ladder and corner factor-mismatch certificate with the analog
battery and mandatory controls, the weight-agnostic wall with the
m = 5 cousin-rig counter-models, the scarcity currency pre-kill,
and the independent third implementation with the free-ring
identity proofs. Expected terminal line: status=pass.

***

**Status: dead** (walled — branch (ii)). A **lead**, not a claim. **Tier: 0**
throughout: author-recorded, awaiting non-author audit. The reopen condition is
stated at the end and is exactly the currency the wall names.

## Setting

Corner cell \(K=205632218873398596256\), \(A=325919355854421968365\),
\(\Delta=2^A-3^K>0\). Canonical 92-block partition (`relative_phase_wall` §2):
\(A=92a+89\), \(K=92k+68\) with \(a=3542601694069804003\),
\(k=2235132813841289089\); 68 blocks \((a{+}1,k{+}1)\), 21 blocks
\((a{+}1,k)\), 3 blocks \((a,k)\), the last of which is the pivot. Embedding
units \(u_i=2^{A_1+\cdots+A_{i-1}}3^{K_{i+1}+\cdots+K_m}\), closure
\(L(c)=\sum_i u_ic_i\), block Fourier factor
\(f_i(\eta)=\sum_{c\in C_i}e_\Delta(\eta c)\).

## R1 — the corrected ladder and the oriented factorization

**Rung: proof from the definitions (elementary, exact).** The adjacent ratio is

\[
 u_{i+1}/u_i = 2^{A_i}3^{-K_{i+1}},
\]

the **next** block's \(K\)-index, and cyclically
\(\prod_i 2^{A_i}3^{-K_{i+1}} = 2^A3^{-K}\equiv1\pmod\Delta\) — the cell
relation is exactly the monodromy of the frequency ladder. At pivot \(j\), with
\(F(\xi)=\prod_i f_i(u_i\xi)\),

\[
 H_j(\xi)\overline{f_j(\xi)} = F(-u_j^{-1}\xi),
 \qquad
 N_j(t)=\frac1\Delta\sum_\xi F(-u_j^{-1}\xi)e_\Delta(-\xi t),
\]

and \(N_j(t)=\#\{c\in\prod C_i : L(c)=-u_jt\}\). No absolute value and no
estimate enters.

**Trap recorded.** The natural sketch \(2^{A_i}3^{-K_i}\) has the *same* cyclic
product, so a monodromy-only check cannot detect it; the two formulas differ at
exactly the two \(K\)-profile boundary rows (zero-based 67 and the wrap row 91).
The evidence mutates to the wrong index and both rows fire.

## R2 — the exact corner factor-mismatch certificate

**Rung: proof plus an exhaustive exact finite computation.** Since
\(\gcd(A,K)=1\), \(d(p,q)=Kp+Aq\) identifies \(\mathbb Z^2/\langle(A,-K)\rangle\)
with \(\mathbb Z\). Relative to the pivot the 91 source coefficients fall into
three type runs, each an exact arithmetic progression:

| type | count | step |
| --- | ---: | ---: |
| \((a{+}1,k{+}1)\) | 68 | \(K(a{+}1)-A(k{+}1)=-24a+3k-21\) |
| \((a{+}1,k)\) | 21 | \(K(a{+}1)-Ak=68a+3k+68\) |
| \((a,k)\) | 2 | \(Ka-Ak=68a-89k\) |

Any dilation with nonzero overlap is a ratio of two same-type coefficients, so
the 176 within-type differences are the complete candidate set. Then

\[
 \max_{r\neq1}\sum_T|B_T\cap rB_T| = 67,
\]

attained only at \(\pm\delta_B\), so **every** nonidentity dilation leaves at
least \(91-67=24\) source factors unmatched on each side. The best shift
advances only the 68-factor run and strands one boundary factor plus all 23
non-\(B\) factors: **the hoped common-\(G\) shift of all 91 factors does not
exist.**

The count is not merely formal. For each of the 887,166 possible extra-overlap
rows the exponent error is reduced by the cell relation (which preserves the
residue, since \(2^{-A}3^{K}\equiv1\)); every nonzero reduced pair \((p,q)\) has
\(pq\le0\) with \(|p|<A-74\) and \(317|q|<200(A-74)\), so by
\(3^{200}<2^{317}\) and the door's certified \(\Delta>2^{A-74}\) both
\(2^{|p|}\) and \(3^{|q|}\) are positive integers below \(\Delta\); the
congruence \(2^{|p|}\equiv3^{|q|}\) then forces equality in \(\mathbb Z\), hence
\((p,q)=(0,0)\). No additional full-modulus congruence exists — **and \(\Delta\)
is never factored.**

## R3 — pivot covariance is exact, and content-free

**Rung: proof from the definitions.** For pivots \(j,\ell\) and
\(\mu=u_\ell/u_j\),

\[
 H_j(\xi)\overline{f_j(\xi)}=H_\ell(\mu\xi)\overline{f_\ell(\mu\xi)},
 \qquad N_j(t)=N_\ell(\mu^{-1}t),
\]

an exact oriented phase identity at the full modulus. It is also the reason the
route dies: the identity never reads a carry value.

## R4 — the wall, at its widest

**Rung: candidate proof awaiting non-author audit.** Index the formal 2-3
monomials by \((i,j)\leftrightarrow3^i2^j\) and let \(w:\mathbb N^2\to R\) be an
**arbitrary** weight into a commutative ring. Put

\[
 F_{a,k}[w]=\sum_{0\le q_1<\cdots<q_k<a}\ \prod_{i=1}^{k}w(k-i,q_i),
 \qquad (D_2w)(i,j)=w(i,j{+}1),\quad (D_3w)(i,j)=w(i{+}1,j).
\]

The literal block factor is the character specialization
\(w_\eta(i,j)=e_\Delta(\eta3^i2^j)\), under which \(D_2w_\eta=w_{2\eta}\),
\(D_3w_\eta=w_{3\eta}\) and \(F_{a,k}[w_\eta]=f_{C(a,k)}(\eta)\).

**Lemma (both bit-splits are weight-agnostic).**

\[
\begin{aligned}
 F_{a,k}[w]&=F_{a-1,k}[w]+w(0,a{-}1)\,F_{a-1,k-1}[D_3w],\\
 F_{a,k}[w]&=F_{a-1,k}[D_2w]+w(k{-}1,0)\,F_{a-1,k-1}[D_2w].
\end{aligned}
\]

*Proof.* Split the index set on \(q_k=a-1\), resp. on \(q_1=0\); in the first
case the surviving factors have every 3-exponent raised by one, in the second
every 2-exponent. Neither split reads a value of \(w\). ∎

Equating them at level \(a+1\) gives the **2-3 shuffle relation**, which at the
character specialization reads

\[
 f_{a,k}(\eta)+e_\Delta(2^a\eta)f_{a,k-1}(3\eta)
 = f_{a,k}(2\eta)+e_\Delta(3^{k-1}\eta)f_{a,k-1}(2\eta)
\]

— a literal-carry relation coupling \(\eta,2\eta,3\eta\) with 2-3-monomial
phases, and still weight-agnostic.

**Theorem (the wall).** Let the class be generated by the coefficient ladder and
monodromy, Fourier product expansion, unit reindexing including pivot/rotation
covariance, identical-factor cancellation, **and** the full carry bit-recursion
algebra — hence L59's unipotent transfer identity and the shuffle relation.
Every relation in the class holds verbatim with \(w_\eta\) replaced by an
arbitrary weight. Therefore no relation in the class implies emptiness of the
corner demand: the derivation would transport to a weight where the demand is
nonzero.

**The counter-model is a real rig, not a function replacement.** Replace the
base 3 by 5. Every generator uses only the cell relation
\(2^A\equiv m^K\pmod{2^A-m^K}\) and the combinatorics of the parity vectors —
never the value 3.

At \((A,K)=(7,3)\), \(\Delta=2^7-5^3=3\), the ladder, monodromy, concatenation,
product factorization, pivot covariance and **both** bit recursions all hold,
and the cell carries **two distinct genuinely nontrivial** shortcut cycles,
with minima 13 and 17 (the engine's list \([13,17,27,33]\) is the odd cycle
members \(\le\lfloor5^3/\Delta\rfloor=41\); 27 and 33 are interior members);
neither is the trivial orbit
(\(13\to33\to83\to208\to104\to52\to26\to13\), 7 steps, 3 odd). A class
derivation of the L526 statement would therefore deny cycles that demonstrably
exist. This is the sharp witness: not merely "the demand is inhabited" but
"the very conclusion L526 asserts is false here, and the class cannot tell".

The secondary witness is \((A,K)=(5,2)\), \(\Delta=7\), where
\(\rho=5\cdot2^0+2^1=7=1\cdot\Delta\) is the trivial \(5n+1\) cycle
\(1\to3\to8\to4\to2\to1\). An adversary allowed the whole carry recursion
algebra still cannot separate either one.

## Sign-site and the currency

The affine \(+1\) enters through the literal carry monomials, but the walled
class discards that content: its identities depend only on
\(2^A\equiv3^K\pmod{|\Delta|}\), never on \(\Delta>0\) or the L371 window, so
they persist verbatim at the inhabited \(3n-1\) twins \((K,A)=(2,3)\) and
\((7,11)\), where the same exact demand has 3 and 11 zero-phase hits. **The \(+1\) is not consumed at
the sign-site — that is the wall.** No corner exclusion is claimed here.

The only property of \(w_\eta\) an arbitrary weight lacks is **character
additivity**, \(w(m)w(m')=e_\Delta(\eta(m+m'))\) — equivalently, that the parity
vector's product collapses to a single character of the integer \(\rho(q)\).
Hence the reopen condition, stated as a demand on the next instrument:

> **A separating instrument must consume a statement about the values or
> collisions of \(\rho\) modulo \(\Delta\) that is FALSE for the \(m=5\) rig at
> \((5,2)\): it must distinguish \(2^A-3^K\) from \(2^A-m^K\), i.e. consume the
> literal base 3 and not merely "an odd base".**

Over \(A\le24\) the base-3 reachable cells are inhabited only at the true-cycle
cells \((2,1),(4,2)\), and there only at \(x=1\); base 5 is inhabited at
\((5,2),(7,3),(10,4),(14,6),(21,9)\) — at \((7,3)\) by two nontrivial cycles
with minima \(\{13,17\}\), and at \((21,9)\) by those same \((7,3)\) cycles
traversed three times — and base 7 at \((3,1),(6,2),(9,3),(12,4),(15,5)\), all
at \(x=1\), under the same cell relation. Emptiness at the corner is a fact
about the base; nothing in the class sees the base.

**The obvious payer is already pre-killed.** The corpus holds exactly one
base-sensitive arithmetic fact of the required shape — the certified scarcity
chain \(\binom AK<2^{A-74}<\Delta\) — and scarcity *is* base-sensitive, since
\(\binom AK=2^{AH(K/A)}\) with \(K/A\to\log2/\log m\). But the candidate
separating statement it supports,

\[
 \text{(SC)}\qquad \binom AK<\Delta\ \Longrightarrow\ N(0)=0,
\]

is **false on the door's own calibration ground**, and false at a base-3 cell:
at \((A,K)=(4,2)\), \(\binom42=6<7=\Delta\) yet \(N(0)=2\) and the genuine cycle
\(x=1\) is present. The refinement "\(\binom AK<\Delta\Rightarrow\) no genuine
cycle" fails at the same cell. Scarcity alone is therefore **not** the currency;
any instrument that pays must couple it to the corner's sign — the \(\Delta>0\)
orientation and the L371 window — which is exactly the site this whole class is
blind to.

## Scope: the hypothesis the transport argument needs

Both R4 and the narrower bare-class form transport a hypothetical derivation to
a witness, which is valid only if the derivation uses nothing the witness fails.
Every witness above is a small cell, so the wall as stated covers **size-blind**
derivations. How far that can be pushed, exactly:

- A derivation that additionally consumes the **qualitative** scarcity input
  \(\binom AK<\Delta\) is still walled: inhabited witnesses satisfying it exist,
  including in base 3 itself — \((4,2)\) has \(\binom42=6<7=\Delta\) and
  \(N(0)=2\) — and every generator holds at them (checked at the 7-rig \((9,3)\),
  \(\binom93=84<169\)).
- A derivation that consumes the corner's **quantitative** margin
  \(\binom AK<2^{A-74}<\Delta\) is **not** covered, and cannot be: the right-hand
  side is below 1 for every \(A<74\), so no small witness can satisfy it. **This
  is the surviving escape route, and it is the one to assess next.**

Stating this is not a weakening — it is the scope the argument actually has.
The same clause binds any wall proved by replacement transport.

## R5 — the wall in precise transport form (the class, made exact)

**Rung: candidate proof awaiting non-author audit** (a restatement of R4 with
the semi-formal "generated by" eliminated; the proof is R4's plus the frame
definitions).

Fix an odd base \(m\ge3\), exponents \((A,K)\) with \(N=|2^A-m^K|>1\), and a
block profile \((A_i,K_i)_{i\le M}\). A **demand frame** over these data
consists of: the frequency group \(\mathbb Z/N\); the weight family
\(w_\eta(i,j)=e_N(\eta\,m^i2^j)\) for \(\eta\in\mathbb Z/N\); the index-shift
operators \(D_2w(i,j)=w(i,j{+}1)\), \(D_3w(i,j)=w(i{+}1,j)\) (acting on the
family as \(\eta\mapsto2\eta\), \(\eta\mapsto m\eta\)); the units \(u_i\); the
block functions \(F_{A_i,K_i}[w_\eta]\); and the demands \(N_j(t)\). Let \(T\)
be the axiom-schema list: (T1) the ladder \(u_{i+1}=u_i\,2^{A_i}m^{-K_{i+1}}\)
with cyclic wrap = the cell relation \(2^A\equiv m^K\); (T2) the product
factorization (R1's oriented identity); (T3) unit reindexing / pivot covariance
(R3); (T4) identical-factor cancellation; (T5) both bit recursions, hence the
shuffle relation and L59's transfer identity. **The walled class is
\(\mathrm{Cn}(T)\) — the semantic consequences of \(T\) over all demand frames
(all bases \(m\)).** No derivation calculus needs choosing: "derivable in the
class" means true in every model of \(T\).

**Theorem (W′).** The base-5 frames at \((A,K)=(5,2)\) and \((7,3)\) satisfy
every axiom of \(T\) (verified exactly: `evidence/weight_wall.py` §3,
`evidence/resolve_checks.py` C), and their demands are inhabited — at (7,3) by
two genuinely nontrivial cycles. Hence the statement schema "the demand at
\(t=0\) is empty" (a fortiori the L526 conclusion schema) is **not** in
\(\mathrm{Cn}(T)\), and no argument sound for all demand frames separates the
corner. ∎

The scope clause is inherited unchanged: the witness frames are small, so
\(\mathrm{Cn}(T)\)-transport covers size-blind derivations and
qualitative-scarcity derivations (witnesses with \(\binom AK<\Delta\) exist,
base 3 included); a derivation consuming the corner's quantitative margin
\(\binom AK<2^{A-74}<\Delta\) is outside the wall — no small frame satisfies
that premise.

## R6 — the currency is exact (necessary AND sufficient)

**Rung: candidate proof awaiting non-author audit.** Let \(\mathrm{ADD}_3\) be
the axiom: "\(w_\eta(i,j)=\chi_\eta(3^i2^j\bmod N)\) where \(\{\chi_\eta\}\) is
the full additive character group of \(\mathbb Z/N\), with \(N=2^A-3^K\)" —
character additivity in the literal base 3 at the literal modulus. Then:

1. **Necessity (= R5/W′):** a statement provable from \(T\) alone holds at the
   5-rig frames and cannot assert corner emptiness.
2. **Sufficiency:** every demand statement true of the literal corner frame
   holds in every model of \(T\cup\{\mathrm{ADD}_3\}\). *Proof.* The demand
   values \(N_j(t)\) are computed from the unordered family \(\{\chi_\eta\}\)
   (a complete character sum over the full dual) evaluated on the base-3
   monomials and the units; \(\mathrm{ADD}_3\) pins that family to the full
   dual of \(\mathbb Z/N\) and the monomial map to the literal one, so every
   model computes the literal demand exactly; the only freedom is the labeling
   bijection \(\eta\mapsto\chi_\eta\), which no demand statement sees. ∎

So the reopen condition is exactly calibrated, in both directions: an escape
**must** consume an input outside \(\mathrm{Cn}(T)\) — and character additivity
in the literal base 3 **suffices** for everything true, so "consume the literal
base 3" is not a heuristic reading of the gap but its exact content. The 5-rig
satisfies the *same additivity schema in base 5*
(\(w_\eta(i,j)=e_{N_5}(\eta\,5^i2^j)\) is additive for base-5 monomials); what
fails there is the literal value 3 in the monomial map and the literal
\(\Delta=2^A-3^K\). The next instrument's non-transportable input must live
exactly there.

## R7 — the intended instrument lies inside the walled class (scoping closed)

**Rung: candidate proof plus exhaustive computational evidence** (closes the
residual risk "check that the named class matches the intended scope of the
⟨G⟩-orbit/cocycle class" — previously prose judgment).

The intended instrument's objects are: the common ratio \(G\), the
\(\langle G\rangle\)-orbit partition of the nonzero frequencies, the orbit sums
of the oriented integrand, and the reduced-cocycle mismatch weights. Each is a
term over the frame signature of R5 — none mentions a carry value — so every
identity among them is a \(T\)-schema and transports. Verified by direct
instantiation (`evidence/resolve_checks.py` C), at uniform cells where the
hoped common-\(G\) ladder shift exists in its **ideal** form
(\(Gu_i=u_{i+1\ \mathrm{cyc}}\) for all \(i\), the wrap consuming
\(2^A\equiv m^K\)):

- base-3 (8,4) and base-5 (10,4): the full integrand is exactly
  \(\langle G\rangle\)-invariant, \(F(G\xi)=F(\xi)\) at every frequency; the
  invariance persists verbatim under an arbitrary same-size replacement; the
  orbit partition is exact; **and the base-5 demand is inhabited at \(t=0\)
  (\(N(0)=5\)) under the entire assembled instrument.** Even granting the hoped
  ladder shift in the perfect form the corner denies (R2's 24-factor mismatch),
  the instrument detects nothing.
- Controls: a wrong unit \(G'=2G\) breaks the invariance at both cells (the
  check can fail); the non-uniform base-3 toy (431, profile (3,2)(3,1)(3,1))
  breaks the common-\(G\) shift exactly as R2 predicts at the corner.

The one residue that remains is inherent and now exactly stated: a *future*
derivation may add premises beyond \(T\); R6 states exactly what any such
premise must be.

## R8 — fence annotation on the surviving escape (an assessment, not a claim)

The escape route the wall leaves open — consume
\(\binom AK<2^{A-74}<\Delta\) and couple it to the sign site (\(\Delta>0\), the
L371 window) — carries one pre-barred spend, recorded so the next pose does not
repeat it: summing the demand over phases gives exactly
\(\sum_t N_j(t)=\prod_i\binom{A_i}{K_i}\le\binom AK\) (verified exactly at both
rigs, `evidence/resolve_checks.py` C5), so the margin yields "mean over \(t\)
below 1" for free — and any derivation of \(t=0\) emptiness routed through a
nonnegative average or kernel over phases is the normalized-kernel genre the
door's eighth amendment bars (\(A(t)\ge N(t)\): never easier than the cell
itself). The margin must therefore be spent **oriented at \(t=0\)** — coupled
to the corner's sign, not averaged. The in-tree calibration-scale precedent
that such a census-free oriented coupling is possible is the
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/theta_phase_certificate/_index|theta
lead]]'s (7,5) certificate (min cyclic gap 20,073,029 > W = 203,490; least
positive pin admissible); the open problem is that mechanism at corner scale
with the margin as its currency.

## Fences and standing

No absolute value or magnitude summary (`relative_phase_wall` §6), no normalized
kernel or aggregate (the door's eighth amendment), no proper divisor of
\(\Delta\), no \(2\)-adic or \(3\)-adic decode and no invertible modulus
(`padic_depth_wall`), no interval cover, no Baker–Davenport step, no witness
search, no cylinder enumeration. Everything is at the full modulus; the only
large computation is a 91-factor symbolic autocorrelation, and no candidate word
is enumerated. Being a structural wall (branch (ii)), this lead is exempt from
the door's fixed bar (it excludes nothing) and changes only the assessment of
what survives.

Relation to in-tree prior art: L59 (proved, tier 0) already records that its
unipotent transfer identity "holds for arbitrary weights … and excludes nothing
by itself". R4 extends that recorded judgment from the within-block identity to
the composed 92-block oriented comparison and supplies the cousin-rig
counter-model, which this door did not previously carry (its recorded
transportability form is the twin form; the cousin family \(T_{m,b}\) lives at
L47).

## Runnable check

`evidence/main.py` runs all four engines; expected terminal line `status=pass`.
Standard library only, exact integer / free-polynomial-ring / group-ring
arithmetic, no floating point in any verdict path. Controls, each shown firing
on a perturbed input in the same run that shows it silent on the real one:
translated target ((4,2): \(N(0)=2\), \(N(1)=0\)); structure-blind same-size
replacement ((5,3): \(0\to3\)); planted hit ((5,3): \(N(0)=0\), \(N(1)=3\));
inhabited twins (3 and 11); wrong \(K\)-index (fires at rows 67 and 91); three
shuffle/bit-split mutations (verified NONZERO as formal free-ring polynomials,
so the identity checks can fail); wrong-unit \(G'=2G\) (breaks the R7
invariance at both rigs); and the cousin-rig discrimination (inhabited
\((5,2)\) and nontrivial-cycle \((7,3)\) versus an empty computed cell, all
with every generator holding). `evidence/resolve_checks.py` additionally
carries a third independent implementation of R2's certificate (closed forms
and code independent of the other two engines; under the minimal-\(|p|\)
convention its maxima reproduce the first engine's exactly) and the formal
free-ring zero verification of the bit-split/shuffle identities for every
\(1\le k\le a\le6\).

**Two rows of the first engine are recorded as non-falsifiable and carry no
evidentiary weight**: the reduced-cocycle multiset identity and its
dropped-boundary mutation are inclusion–exclusion
(\(new+(old\setminus new)=old+(new\setminus old)\) for any multisets), and the
"pivot covariance survives an arbitrary replacement" row is the scaling
composition law. All three are *true*, and the third is the wall's own claim —
but none of them is a test, and no multiset-level check of the reduced cocycle
is ever evidence. The falsifiable content is the concatenation identity, the
autocorrelation certificate, the four mandatory controls, the bit-split
mutations, and the R7 wrong-unit control.
