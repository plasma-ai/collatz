# Lot 4 — DE dossier

## Independence

The frozen depth-free programs obtain 120 continued-fraction digits from
rational **atanh** bounds and use their own W/G scanners, continuant recurrence,
standard words, threshold loops, and finite tables. Five earlier author-chain
implementations and the commissioner's transcription are intake only.

The verdict-bearing mathematical legs here share none of those code paths:

1. `exact.py` encloses \(\log_2 3\) by the positive Mercator series for
   \(\log 2\) and \(\log(3/2)\), with explicit geometric tails, and accepts
   only CF digits common to both rational endpoints;
2. `renewal_obstruction.py` compares (W) in both directions by exact integer
   bit lengths, independently scans all \(3\le r\le j-2\) at
   \(8\le j\le117\), and constructs each periodic 2-tail afresh;
3. `h4_exact.py` makes heights from the certified mechanical floor formula
   and constructs \(K\) by direct path-matching enumeration modulo the needed
   power of two, never by the target recurrence or standard-word recursion;
4. `fixed_exact.py` uses the closed geometric-series form and computes short
   tail continuants as tridiagonal determinants by permutation expansion,
   never by the target two-column loop;
5. `residue_rate.py` uses the exact transfer matrix of a new seven-digit
   periodic countermodel; and
6. `delta_exact.py` replaces the page's decimal S2 line by exact rational
   inequalities.

`source_fidelity.py`, `certificate_gate.py`, `certified_cap.py`, and
`renewal_cap.py` intentionally inspect or invoke the frozen sources. They are
behavioral/source-coverage attacks, separate from the disjoint mathematical
reproductions.

Every verdict-bearing operation uses integers or `Fraction`; there are no
floating-point comparisons. Every search is bounded in source: 384 Mercator
terms, 120 CF digits, 110 levels with their finite depth sets, 1,200 periodic
tail digits, six fixed H4 pairs, 1,200 seams, horizons \(2\le m\le200\), tails
of length at most five, and a 300-second subprocess cap in the runner.

## Rerun

From the repository root:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot4/run_all.py \
  --frozen-root .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
```

The runner exits zero only if all nine independent/finding legs pass and all
sixteen controls return nonzero. The controls change real verdict paths:

- Theorem R's \(r=8\) reach is raised from 194 to 195;
- level 8's DE(b) certificate is erased;
- \(j^*(10)\) is moved from 950 to 949;
- the residue counterperiod is replaced by a genuinely self-repairing one;
- a 120-digit length gate rejects a deliberately 74-digit Theorem-R sweep;
- H4's second sign is reversed, its exceptional branch is falsely made
  uniform, and its invalid ties are admitted;
- the adjacent \(\Delta\) target is raised to 21000 and obsolete \(+2\) is
  treated as exact;
- \(k_3\) is undercut and all 62 tail gcd rows are falsely required to pass;
- the H4 checker description and obstruction quantifier are separately
  repaired;
- the missing central DE(b) failure gate is installed; and
- a 120-digit length gate rejects a deliberately cap-truncated 12-digit CF
  certificate.
