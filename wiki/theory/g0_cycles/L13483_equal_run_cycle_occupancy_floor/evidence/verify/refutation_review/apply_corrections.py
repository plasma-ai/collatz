#!/usr/bin/env python3
"""Apply the grade's corrections to copies of the frozen extraction.

Each old text must occur exactly once in its file. The corrected copies are
written to the output folder; the corrected main.py is then run by the caller
to show that its output is unchanged.

Usage: apply_corrections.py <subject folder> <output folder>
"""

import sys
from pathlib import Path

R1 = ("evidence/_index.md",
      """   section gives for odd q. The count is checked directly: the
   positions it names all lie below `2^(j lam)`, and there are at most
   `2^j` of them whenever `2^j < m`.
""",
      """   section gives for odd q. The count is checked directly: the
   positions it names all lie below `2^(j lam)`, and there are at most
   `2^j` of them whenever `2^j < m`. On this census neither the count
   check nor the Lemma 2 check meets a case in which it could fail. At
   every level j with `2^j < m`, every cycle has
   `a_min + 1 > 2^(j lam)`, so the count names no position. Wherever two
   or more `a_i` lie below `2^(j lam)`, no two circuit starts are
   followed by the same j letters, so the Lemma 2 bound holds whatever
   the values are.
""")

R2 = ("evidence/_index.md",
      """3. A control: two bits beyond the exponent of Lemma 1 are not fixed by
   the next j letters. Some pairs of circuit starts with the same next j
   letters differ there, so the address check is not vacuous.
""",
      """3. A control, with content for run lengths 2 and 3 only, where `l = 1`:
   two bits beyond the exponent of Lemma 1 are not fixed by the next j
   letters. Some pairs of circuit starts with the same next j letters
   differ there, so for those run lengths the address check is sharp.
   For `k >= 4` the control separates nothing: the recurrence at index
   `i + j` gives `3^k a_(i+j) = q` modulo `2^l`, so the next j letters
   fix `l >= 2` bits of `a_i` beyond the exponent of Lemma 1.
""")

R3 = ("_proof.md",
      """whenever `2^j < m`. The evidence checks this form on integer cycles of
those maps, where cycles of this shape exist.
""",
      """whenever `2^j < m`. The evidence checks this form on integer cycles of
those maps, where cycles of this shape exist, but only vacuously: in
its census every cycle has `a_min + 1 > 2^(j lam)` at every level j
with `2^j < m`, so `s < 0` and the count names no position.
""")

R4 = ("evidence/main.py",
      """3. Control: the address stops there. Some pair of circuit starts
   followed by the same j letters differs modulo 2^(M + 2), so the
   address check would fail against a larger modulus.
""",
      """3. Control, with content for k = 2, 3 only, where l = 1: some pair of
   circuit starts followed by the same j letters differs modulo
   2^(M + 2), so there the address check is sharp. For k >= 4 the next
   j letters fix a_i modulo 2^(M + l), l >= 2, and the control
   separates nothing.
""")

O1A = ("evidence/_index.md",
       """cycle is positive has exactly one such cycle, for one q. The run checks
""",
       """cycle is positive has exactly one such cycle with elements prime to q,
for one q. The run checks
""")

O1B = ("evidence/main.py",
       """Every primitive gap word with a positive cycle has exactly one such cycle,
for one odd q. All arithmetic is exact integer arithmetic.
""",
       """Every primitive gap word with a positive cycle has exactly one such cycle
with elements prime to q, for one odd q. All arithmetic is exact integer
arithmetic.
""")

O2 = ("evidence/_index.md",
      """tested on an instance. Every step of
[the proof](../_proof.md) holds, with q in the places its last section
names, for the maps `x -> (3x+q)/2` on odd x with q odd and positive,
and those maps have integer cycles with the same circuit structure: k
""",
      """tested on an instance. Every step of
[the proof](../_proof.md) up to the bound `N <= 2^j` of its section 3
holds, with q in the places its last section names, for the maps
`x -> (3x+q)/2` on odd x with q odd and positive; the later steps,
which show that the cap `2^k` is not active and derive the two
inequalities, use `q = 1`. Those maps have integer cycles with the
same circuit structure: k
""")

O3 = ("statement.md",
      """`1.585 k (log2 k + 1.7)` bits. The [proof](_proof.md) derives this.
""",
      """`1.585 k (log2 k + 2.3)` bits for large k. The [proof](_proof.md)
derives this.
""")

O4 = ("evidence/main.py",
      """            # two bits beyond 2^M are not: they separate some pair
""",
      """            # for l = 1 (k = 2, 3) two bits beyond 2^M are not fixed
""")

CORRECTIONS = {"R1": R1, "R2": R2, "R3": R3, "R4": R4, "O1A": O1A,
               "O1B": O1B, "O2": O2, "O3": O3, "O4": O4}


def main():
    """Apply every correction once and report."""
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    texts = {}
    for name, (rel, old, new) in CORRECTIONS.items():
        if rel not in texts:
            texts[rel] = (src / rel).read_text()
        count = texts[rel].count(old)
        print(f"{name}: {rel}: old text occurs {count} time(s)")
        assert count == 1
        texts[rel] = texts[rel].replace(old, new)
    for rel, text in texts.items():
        out = dst / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text)
    print("all corrections apply")
    return 0


if __name__ == "__main__":
    sys.exit(main())
