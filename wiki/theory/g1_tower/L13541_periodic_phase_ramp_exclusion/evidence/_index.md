---
name: theory/g1_tower/L13541_periodic_phase_ramp_exclusion/evidence
desc: |
  Exact checks for the ramps with a phase of period at most three: the
  phase identity on all 14 phases, the series, the valuation,
  integrality and margin of the determinant on the grid i + hj for
  sizes up to 5, the explicit bounds for sizes up to 300 and the
  threshold for 6 to 600 runs, three finite prefixes, the control at
  period four, one pull-back in the family with free choices, the
  determinant on a window that starts at run 3 or 6, and the shape of
  the class with phase switches.
tags: []
sources: []
created: 2026-12-02T13:20:00Z
updated: 2026-12-02T13:21:29Z
---

# theory/g1_tower/L13541_periodic_phase_ramp_exclusion/evidence

[[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_index|..]]

[[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13541_periodic_phase_ramp_exclusion/evidence/main.py

Exit status 0 means every check passed. Everything is exact: rational
arithmetic for the determinants, residues modulo a power of 2 for the
2-adic values, integer comparisons of the form
$2^A3^B\ge\|P_n\|_1^3$ for the margins, and ball arithmetic at 200
bits for the constants. The determinant is found by evaluation at
$n+1$ integers and interpolation. With `--quick` the sizes stop at 3.

**What the run checks.**

1. **The phase identity** $e(i+hj,r)=e(i,r)+4hrj$ for all 14 phases of
   period 1, 2 and 3; and that it fails for the phase $0010$ read with
   $h=3$.
2. **The series.** For each phase, modulo $2^{1400}$, the integer
   $-32f/243-1$ follows the word through its first 15 runs.
3. **The determinant**, for every phase and $n\le5$:
   $v_2(Z_n(3/2,f))=(h+1)n(n-1)/2+R_n$; $P_n$ has integer
   coefficients and $v_2(P_n(f))=V_n$; and
   $V_n-\log_2\|P_n\|_1\ge\delta_hn^3-13n^2$. On the phase $001$ the
   values of $V_n$ are $10,115,402,950,1845$. The coefficients of
   $P_n$ are coprime to 3 at $n\le2$ and share a factor 3 at $n\ge3$.
   The formulas give
   $(R_n,Q_n,V_n)=(18060,5010,40860)$, $(39944,17072,124820)$ and
   $(49100,25278,196668)$ on the phases $0$, $10$ and $010$ at
   $n=20,24,24$; an outside reading found the same three triples with
   its own programs.
4. **The explicit bounds** of the proof, for every phase and
   $n\le300$: (8), (11), (12) and the bound for the right side of
   (16); and, for $6\le k\le600$, that $p_{k-1}+k$ exceeds that right
   side at the size $n$ of clause (b).
5. **The constants**: $3^{13}<2^{21}$ and $2^{31}<3^{21}$;
   $\delta_1,\delta_2,\delta_3$; $\delta_h<0$ for $h=4,5,6$; the three
   limits of clause (b); and $4096\,\delta_3/21>2\log_23+1$.
6. **Three finite prefixes.** For the phases $0$, $01$ and $001$ the
   least positive integers with the first 12 runs have 336, 338 and
   339 bits. For each, with the size $n=4,3,2$ of clause (b), the
   integer $P_n(-243(x+1)/32)$ has valuation exactly $V_n$ and
   $2^{V_n}\le H^n\|P_n\|_1$.
7. **Period four**, a control. On the phase $0001$ and $n\le5$ the
   valuation formula and the integrality hold, and $V_n$ minus the bit
   length of $\|P_n\|_1$ is $8,6,-9,-41,-109$.
8. **The family.** A start of 199 bits whose word has $011$ on the
   first triple and $001$ after it, through 9 runs: its pull-back
   along the reference at $s=3$ is a rational number with odd
   denominator that follows the reference through 9 runs and passes
   through the same state; and the height of its bank satisfies (18).
9. **A window in the middle of a word.** For the local run lengths
   $4(s+l)+5+b_l$ with alternating bits, at $s=3$ and $s=6$, both
   phases and $n\le4$: the valuation with the intercept, the
   integrality with the power $Q_n$ of section 7, and the margin (21);
   at $s=6$ and the phase starting with 0 the values of $V_n$ are
   $35,235,655,1342$. The bounds of section 7 for $s\le196$ and
   $n\le200$; the sizes $K=\lceil29s/10\rceil$, $n=\lfloor7s/9\rfloor$
   for $128\le s<20000$; and the constants of (22).
10. **The class with switches**, for four choices of $e_3,\ldots,e_6$:
    two neighbouring bits are equal exactly at the $s_m$; the ratios
    of the $s_m$ lie between $256/65$ and $65/16$; and the first
    $s_6+50$ bits have at most $7L+67$ factors of length
    $L=4,9,20,45$.

**What the run cannot show.** The claim is for every $n$ and every
$k$. The run tests the formulas of the proof at small sizes and its
bounds on a range; it does not replace the proof. Clause (d) is for
$k\ge24576$ runs and clause (e) for windows that start at
$s\ge4096$, far beyond any start the run builds; checks 8 to 10 test
the pull-back, the inequality (18), the determinant with an intercept
at small $s$, and the shape of the class.
