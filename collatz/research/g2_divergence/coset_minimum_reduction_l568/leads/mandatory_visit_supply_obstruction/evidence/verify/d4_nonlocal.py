"""D4: live-ledger standing and the parity-cylinder logical inference."""

from __future__ import annotations

import subprocess

from common import t_step


def ledger_rows() -> dict[str, dict[str, object]]:
    # Self-containment repair at adoption (mechanical, per the verify-leg
    # law): the origin leg read the ledger via the campaign branch ref
    # `git show main.collatz.port:math/lemmas.md`; the adopted leg reads the
    # same file from the repository working tree.
    root = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        check=True, text=True, stdout=subprocess.PIPE,
    ).stdout.strip()
    with open(root + "/collatz/lemmas.md", encoding="utf-8") as fh:
        text = fh.read()
    wanted = {"L260", "L261", "L568", "L582"}
    rows: dict[str, dict[str, object]] = {}
    for line in text.splitlines():
        if not line.startswith("| L"):
            continue
        claim_id = line.split("|", 2)[1].strip()
        if claim_id not in wanted:
            continue
        # Parse from the right: escaped vertical bars occur inside statements,
        # while the five terminal Markdown columns have literal `` | ``
        # delimiters and fixed positions.
        tail = line.rsplit(" | ", 5)
        if len(tail) != 6:
            raise ValueError(f"malformed ledger row for {claim_id}")
        rows[claim_id] = {
            "status": tail[-4], "tier": int(tail[-3]),
            "stale": "standing: stale" in line.lower(), "line": line,
        }
    assert set(rows) == wanted
    return rows


def parity_word(x: int, length: int) -> tuple[int, ...]:
    word = []
    for _ in range(length):
        word.append(x & 1)
        x = t_step(x)
    return tuple(word)


def run(d3: dict[str, object]) -> dict[str, object]:
    rows = ledger_rows()
    assert (rows["L582"]["status"], rows["L582"]["tier"],
            rows["L582"]["stale"]) == ("proved", 2, False)
    assert (rows["L260"]["status"], rows["L260"]["tier"],
            rows["L260"]["stale"]) == ("proved", 2, False)
    assert (rows["L568"]["status"], rows["L568"]["tier"]) == ("proved", 0)

    # Independently exercise the parity-word/residue-mod-2^l bijection on a
    # finite hostile range.  L260, not this finite check, supplies the theorem.
    bijection_counts = {}
    for length in range(1, 13):
        words = {parity_word(x, length) for x in range(1 << length)}
        assert len(words) == (1 << length)
        bijection_counts[length] = len(words)

    # Logical case split behind the inference.  A nonzero cylinder is covered
    # by L582; the all-zero cylinder has the explicit convergent realization
    # 2^N.  Omitting that second case is the planted mutation and leaves one
    # cylinder uncovered.
    logical_cases = {"nonzero_word": "L582", "all_zero_word": "power of two"}
    mutation_uncovered = {"all_zero_word"} - {"nonzero_word"}
    assert mutation_uncovered == {"all_zero_word"}
    for length in range(1, 13):
        seed = 1 << length
        assert parity_word(seed, length) == (0,) * length
        n = seed
        for _ in range(length):
            n = t_step(n)
        assert n == 1

    assert d3["witnesses"]["2129"]["steps"] == 90
    assert d3["witnesses"]["3072"]["steps"] == 24
    result = {
        "ledger": {k: {j: v for j, v in row.items() if j != "line"}
                   for k, row in rows.items()},
        "bijection_counts": bijection_counts,
        "logical_cases": logical_cases,
        "zero_case_mutation_uncovered": tuple(mutation_uncovered),
        "residue_scope": "powers of two via L260(T1); arbitrary moduli not inferred",
        "nondegenerate_convergent_witnesses": (1090048, 1572864),
    }
    print("D4 PASS", result)
    return result


if __name__ == "__main__":
    from d2_depth import run as run_d2
    from d3_visits import run as run_d3
    run(run_d3(run_d2()))
