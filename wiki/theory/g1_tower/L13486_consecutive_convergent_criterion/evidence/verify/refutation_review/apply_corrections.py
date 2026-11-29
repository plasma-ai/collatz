"""Apply the grade's corrections to scratch copies of the frozen extraction.

Each old text must occur exactly once in its file. The corrected copies are
written to the output folder; nothing in the extraction is changed.
"""

import sys
from pathlib import Path

subject = Path(sys.argv[1])
out = Path(sys.argv[2])

EDITS = {
    "statement.md": [
        (  # F2 (required)
            "So no such integer follows a plateau whose convergents include\n"
            "two consecutive degrees from the tabulated value on.",
            "So no such integer follows a plateau whose convergents include\n"
            "two consecutive degrees `m < m'` with m at least the tabulated value\n"
            "and `m' <= (M-1)/2`.",
        ),
        (  # G1 (optional)
            "convergents both pass (A) for that y.",
            "convergents both pass (A) for that y, each at some N as in (iii).",
        ),
    ],
    "evidence/_index.md": [
        (  # F1 (required)
            "The convergents are computed from their\n"
            "definition, by the rank of the matrix `T_m` and its vector of minors.",
            "The convergents are found from the matrix\n"
            "`T_m` and its vector of minors: a degree m is tried only when `T_m`\n"
            "has rank m, which clause (i) proves of every convergent degree, and\n"
            "it is kept when the minor vector gives a coprime pair of degree m.",
        ),
        (  # F1 (required)
            "2. Clause (i) of [the claim](../_index.md): the rank of `T_m` at each\n"
            "   convergent degree; the exact contact `m + m'` and the monomial cross\n"
            "   determinant of consecutive convergents; the contact of the last\n"
            "   convergent.",
            "2. Clause (i) of [the claim](../_index.md): the exact contact `m + m'`\n"
            "   and the monomial cross determinant of consecutive convergents; the\n"
            "   contact of the last convergent.",
        ),
        (  # F1 (required)
            "and the clauses themselves rest on the proof. The run proves no general\n"
            "statement.",
            "and the clauses themselves rest on the proof. The rank statement of\n"
            "clause (i) is not tested, since the search for convergents assumes it.\n"
            "The run proves no general statement.",
        ),
        (  # F3 (optional)
            "4. Clause (iii): the cleared integer is 0 or has the stated valuation,\n"
            "   it has the stated size, and (A) never holds while it is not 0.",
            "4. Clause (iii), at `N = 2m+1` and at the least of the contact and n:\n"
            "   the cleared integer is 0 or has the stated valuation, it has the\n"
            "   stated size, and (A) never holds while it is not 0.",
        ),
    ],
    "evidence/main.py": [
        (  # F1 (required)
            "2. Clause (i): T_m has rank m at each convergent degree; consecutive\n"
            "   convergents of degrees m < m' have exact contact m + m' and cross\n"
            "   determinant kappa z^(m+m') with kappa != 0; the last convergent of\n"
            "   degree m with 2m+1 <= n has contact at least min(m + ceil(n/2), n).",
            "2. Clause (i): consecutive convergents of degrees m < m' have exact\n"
            "   contact m + m' and cross determinant kappa z^(m+m') with kappa != 0;\n"
            "   the last convergent of degree m with 2m+1 <= n has contact at least\n"
            "   min(m + ceil(n/2), n). The rank of T_m is not tested: the search\n"
            "   above admits a degree only when T_m has rank m.",
        ),
        (  # F1 (required)
            '    "(i) rank m at every convergent degree",\n',
            "",
        ),
        (  # F1 (required)
            "                for cv in convs[1:]:\n"
            '                    rank = fmpz_mat(matrix(c, cv["m"])).rank()\n'
            '                    tally.record("(i) rank m at every convergent degree", rank == cv["m"])\n',
            "",
        ),
    ],
}

ok = True
for name, edits in EDITS.items():
    text = (subject / name).read_text()
    for old, new in edits:
        found = text.count(old)
        print(f"{name}: old text found {found} time(s): {old.splitlines()[0].strip()[:60]!r}")
        ok &= found == 1
        text = text.replace(old, new)
    target = out / name.replace("/", "__")
    target.write_text(text)
print("ALL EDITS APPLY" if ok else "SOME EDIT DOES NOT APPLY")
