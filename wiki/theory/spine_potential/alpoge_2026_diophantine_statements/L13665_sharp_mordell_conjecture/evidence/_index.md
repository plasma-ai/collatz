---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13665_sharp_mordell_conjecture/evidence
desc: |
  Structural checks for L13665 (SharpMordellConjecture.lean): positive sign of
  logHeight(a) - logHeight(b) on P^1 with Z = {0, 1, 2}, ampleness threshold
  2g + m > 2 <=> 2*gamma + n > 3, and diffHeight on small 3-point ABC triples.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13665_sharp_mordell_conjecture/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13665_sharp_mordell_conjecture/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13665_sharp_mordell_conjecture/evidence/main.py|main.py]]: Runnable checks for L13665.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13665_sharp_mordell_conjecture/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **Ampleness threshold $2g + m > 2 \iff 2\gamma + n > 3$ ($n = m + 1$).**
   Verifies exact equivalence across all $g, m \in [0, 5]$, including the
   boundary cases $(g, m) = (0, 3)$ (4-pointed $\mathbb{P}^1$, ABC),
   $(1, 1)$ (2-pointed elliptic curve), and $(2, 0)$ (unmarked genus-2 curve).
2. **Projective `diffHeight` on 3-point marked $\mathbb{P}^1$ ($\Delta = \{0, 1, x\}$).**
   Computes the exact projective Weil logarithmic height of the pairwise
   differences $(1, x, x - 1)$ for small ABC triples $a + b = c$ ($x = c/a$,
   e.g. $1 + 8 = 9$, $5 + 27 = 32$) and verifies equality with
   $\log \max(|a|, |b|, |c|)$ (for coprime $a, b, c$).
3. **`HasHeight` positive sign check on $\mathbb{P}^1$ with $Z = \{0, 1, 2\}$.**
   For $s = (1, t)$ and $r = t(t-1)(t-2)$ (so $\deg \omega(Z) = 1$), checks
   that $h_{\mathrm{proj}}(s(t)) - h_{\mathrm{proj}}(1) = h(t) \ge 0$ grows
   positively with $|t|$.

**What the run cannot show.** `L13665` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify height-model signs and ABC specialization only; they do not prove
Vojta's Sharp Mordell Conjecture.
