---
name: research/g2_divergence/div/anchor_coordinate_boundedness_equivalence_l647/leads/w_tm_witness_kill/evidence/AUDIT
title: "Adversarial audit of the W_TM composition"
desc: |
  Adversarial audit of the W_TM composition (tier-0 candidate): the
  precise candidate statement, the scope of the imported transcendence
  theorem, and what the executable checks in main.py cover.
tags: []
sources: []
created: 2026-08-01T05:46:47Z
updated: 2026-09-17T15:18:18Z
---

# Adversarial audit of the W_TM composition

***

## Precise candidate statement

Let `t_m` be the Thue--Morse bit `popcount(m) mod 2`, and let `W_TM` be
the plus-lane block word

    (d_m,g_m) = (2+t_m,1),  m >= 0.

The following special-case chain is a candidate for filing, not a promoted
claim: its 2-adic seed is transcendental, hence no positive integer realizes
it and its prefix-cylinder minima tend to infinity.  Combining this with the
plus-lane storage identity gives `Phi_m -> infinity`.  Thus it is an explicit
aperiodic member of `band_deficit_partition`'s immune family on which the
non-archimedean obligation holds.

## Short dependency chain

1. **Corner and aperiodicity.**  Each block multiplies `2^rho` by either
   `9/8` or `27/16`, so `rho_m >= m log2(9/8) -> infinity` and
   `sum 2^{-rho_m} <= sum (8/9)^m < infinity`.  Since `d<=3,g=1`,
   `3d_{m+1}<=9<12=2g_m+5*2`, so `H2_2` holds at every block.  Thus this is a
   corner word (and lies in the L528 shape at `V=3`, as the source table
   records).  Thue--Morse is not eventually periodic: if a tail period is
   `p=2^a q` with `q` odd, restricting the asserted equality to indices
   divisible by `2^a` makes `q` a tail period.  For odd `q`, applying the
   period equality at `2n` and `2n+1` and using
   `t_{2n}=t_n`, `t_{2n+1}=1-t_n` forces consecutive tail terms to be equal,
   hence the tail constant, contradicting `t_{2n+1}=1-t_{2n}`.

2. **Exact macro identity.**  Put `A=(2,1), B=(3,1)`.  The substitution laws
   make `(t_{2m},t_{2m+1})` equal `AB` when `t_m=0` and `BA` when `t_m=1`.
   Direct composition gives common totals `(D,N)=(5,7)` and carries
   `a_AB=287`, `a_BA=251`.  With `x=2^7/3^5=128/243` and
   `F(z)=sum t_m z^m`, the seed is therefore

       nu(W_TM)
       = -sum_m a_{t_m} 2^{7m}/3^{5(m+1)}
       = -(1/243)[287/(1-x)-36 F(x)]
       = -(1/243)[287*(243/115)-36 F(128/243)].

   The series converges in `Q_2` because `v_2(x)=7`.  The first probe and the
   independent audit check this identity against both the letter carry and
   the block cylinder at four moduli through `2^1024`.

3. **Published transcendence theorem.**  Bugeaud--Yao, *Ann. Mat. Pura
   Appl.* 196 (2017), 929--946, Theorem 3.1 plus the Remark following its
   proof, applies to rational arguments `b=r p^w/s` when `r,s` are coprime,
   nonzero/positive as stated, `p` divides neither, and
   `max(rp^w,s)<p^{2w}`.  Here `(p,w,r,s)=(2,7,1,243)` and
   `max(128,243)=243<2^14`.  Their proof of Theorem 1.1 supplies the exact
   Thue--Morse equation

       z-(1-z^2)F(z)+(1-z^2)(1-z)F(z^2)=0.

   In Theorem 3.1 notation this is `d=2`, `A=z`, `B=1-z^2`, `C=1-z`,
   `D=1`; none of `B(b^{2^m}),C(b^{2^m}),D(b^{2^m})` vanishes.  Their
   Theorem 4.1 proof supplies the required nonzero Hankel subsequence with
   ratio 1 from the non-eventual-periodicity of the coefficient sequence.
   The rational-argument Remark therefore gives `F(128/243)` transcendental
   in `Q_2`.  Since its coefficient in the seed formula is `36/243=4/27`,
   `nu(W_TM)` is transcendental.

4. **No realizer and cylinder escape.**  A positive integer realizing every
   prefix has the same residue as `nu` modulo every `2^N`, hence equals `nu`
   in `Z_2`, impossible.  The least positive prefix residues form a
   nondecreasing integer ladder: each deeper representative is the earlier
   representative plus a nonnegative multiple of the earlier modulus.  If
   bounded, the ladder eventually stabilizes and its stabilized integer is in
   every prefix cylinder, again impossible.  Therefore `n_min(m)->infinity`.

5. **Storage identity, audited rather than assumed silently.**  For a finite
   plus-lane prefix let `n=n_min`, and put
   `q=(3^D n+c)/2^N`.  It is a positive integer congruent to
   `c 2^{-N}` modulo `3^D`.  If `q>3^D`, then
   `n'=n-2^N<=0` is in the same parity cylinder but maps after the prefix to
   `q-3^D>0`.  This contradicts invariance of the nonpositive half-line under
   the plus shortcut map.  Hence `q<=3^D`; with the convention that the
   positive representative of zero is `3^D`, `q` is exactly the least
   positive representative.  Thus

       rep_{3^D}(c2^{-N}) 2^N = 3^D n_min+c,
       Phi = n_min+c/3^D >= n_min.

   Consequently `Phi_m->infinity`.  This is the A1 argument carried in the
   corpus at Tier-0-candidate standing; recording the proof here does not
   promote it.

## Adversarial findings

- The rational-argument check is green; `s=243` is not excluded.  The exact
  inequality is extremely loose (`243<16384`).
- The functional equation uses the `{0,1}` indicator series, not the
  `{+1,-1}` Thue--Morse product; the paper's proof of Theorem 1.1 confirms the
  convention.
- The transcendence conclusion is sign-blind: negating deposits negates the
  seed.  The plus-lane sign enters only in the nonpositive-half-line storage
  argument and in the L647/L528 interpretation.  This special case must not be
  marketed as a sign-sensitive family theorem.
- The Remark's optional irrationality-exponent bound evaluates to about
  `2.304455625165`, but the conversion of that bound to an explicit
  `n_min`-growth exponent is not needed here and was not audited.  No rate is
  claimed.
- This is one countable explicit word and gives no uniformity over adaptive
  codes; it does not close L528 or L647.
- The first independent audit run failed at the `2^1024` comparison because
  its verifier supplied only 180 *blocks* to a 180-*macro* comparison.  The
  corrected verifier expands every macro to AB/BA, after which all four
  moduli and all 256 prefix identities pass.  This was a verifier scope bug,
  not a mathematical mismatch.  The failed-attempt transcript was NOT
  preserved (see Verification artifacts below), so the accidental 512-bit
  agreement of the first attempt survives only as this recorded finding, not
  as a re-runnable artifact.

## Verification artifacts

What this evidence tree actually holds:

- `main.py` + `util/wtm_battery.py` (output `output/wtm_breadth.txt`):
  the re-runnable exact battery — 13 natural welds, four deep welds through
  `2^1024`, 256 A1 identities, 512 functional-equation coefficients — the
  re-established form of the first-pass and deep-audit legs.
- The primary source is held at
  `collatz/library/bugeaud_yao_2017_padic_irrationality_exponents/` (the
  Bugeaud--Yao author manuscript; the published version is a distinct file
  and is not the audited object).  `main.py` checks that holding by path.
- `AUDIT.md` (this document): the audit record.

NOT preserved (recorded honestly): the original exploratory scripts and
transcripts this audit was first run with — `probe_wtm_mahler.py`,
`output.txt`, `deep_audit.py`, `deep_audit_output.txt`,
`deep_audit_output_attempt1.txt`, `theorem_extract.txt`, `SOURCE.txt`.
Their specific recorded figures (13/13 first-pass checks; the four-modulus /
256-prefix audit; the preserved-failure transcript) are unverifiable as
such; the mathematically equivalent legs live in the re-runnable battery
above and were independently re-established at fresh parameters at grading.

## Standing

Candidate proof at Tier-0 lead standing.  The paper import and the elementary
steps above form a complete mathematical chain as written, but REVIEW owns the
filing/grade decision and no corpus tier is promoted here.
