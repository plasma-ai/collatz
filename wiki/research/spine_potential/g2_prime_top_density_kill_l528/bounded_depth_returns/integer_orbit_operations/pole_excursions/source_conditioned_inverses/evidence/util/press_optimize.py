"""Complete inverse multiplier optimization at a stated odd-division cap."""

import json
from fractions import Fraction as F
from pathlib import Path
from time import monotonic

from checks import need
from press_inverse import original, run

OWNER = Path(__file__).resolve().parents[1]
HERE = OWNER / "output"


def optimize(start, cap):
    emax = (3**cap).bit_length() - 1 - cap
    powers3 = [3**a for a in range(cap + 1)]
    best_a = best_e = 0
    best_x, best_word = (start, "")
    visited = pruned = 0

    def dfs(x, a, e, word):
        nonlocal best_a, best_e, best_x, best_word, visited, pruned
        visited += 1
        if powers3[a] * 2 ** (best_a + best_e) > powers3[best_a] * 2 ** (a + e):
            best_a, best_e, best_x, best_word = (a, e, x, word)
        if (
            a == cap
            or x % 3 == 0
            or powers3[cap] * 2 ** (best_a + best_e) <= powers3[best_a] * 2 ** (cap + e)
        ):
            pruned += 1
            return
        h0 = 0 if x % 3 == 2 else 1
        for h in range(h0, emax - e + 1, 2):
            if powers3[cap] * 2 ** (best_a + best_e) <= powers3[best_a] * 2 ** (
                cap + e + h
            ):
                break
            y, rem = divmod(2 ** (h + 1) * x - 1, 3)
            need(
                rem == 0 and y > 0 and y % 2,
                "press_optimize: rem == 0 and y > 0 and y % 2",
            )
            dfs(y, a + 1, e + h, "1" + "0" * h + word)

    dfs(start, 0, 0, "")
    need(
        run(best_x, best_word) == start,
        "press_optimize: run(best_x, best_word) == start",
    )
    return {
        "odd_cap": cap,
        "even_cap": emax,
        "nodes": visited,
        "pruned": pruned,
        "odds": best_a,
        "evens": best_e,
        "gain": str(F(powers3[best_a], 2 ** (best_a + best_e))),
        "ancestor_bits": best_x.bit_length(),
        "ancestor_hex": hex(best_x),
        "forward_word": best_word,
    }


def brute(start, cap):
    emax = (3**cap).bit_length() - 1 - cap
    best = F(1)

    def visit(x, a, e):
        nonlocal best
        best = max(best, F(3**a, 2 ** (a + e)))
        if e < emax:
            visit(2 * x, a, e + 1)
        if a < cap and x % 3 == 2:
            visit((2 * x - 1) // 3, a + 1, e)

    visit(start, 0, 0)
    return best


if __name__ == "__main__":
    for n in range(1, 201):
        for cap in (1, 3, 6, 8):
            need(
                F(optimize(n, cap)["gain"]) == brute(n, cap),
                "press_optimize: F(optimize(n, cap)['gain']) == brute(n, cap)",
            )
    n, x, ratio, aw, ow = original()
    records = []
    for cap in (12, 16, 24, 32, 48, 64):
        began = monotonic()
        row = optimize(x, cap)
        row["seconds"] = monotonic() - began
        need(
            run(int(row["ancestor_hex"], 16), row["forward_word"] + aw) == run(n, ow),
            "press_optimize: run(int(row['ancestor_hex'], 16), row['forward_word'] + aw) == run(n, ow)",
        )
        need(
            F(row["gain"]) == F(177147, 32768),
            "press_optimize: F(row['gain']) == F(177147, 32768)",
        )
        records.append(row)
        print(
            json.dumps(
                {
                    k: v
                    for k, v in row.items()
                    if k not in ("ancestor_hex", "forward_word")
                }
            ),
            flush=True,
        )
    (HERE / "press_optimize.json").write_text(
        json.dumps({"small_checks": 800, "records": records}, indent=2) + "\n"
    )
