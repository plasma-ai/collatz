"""Actual-source inverse branching, without residue lifts or fresh originals."""

import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path
from time import monotonic

from checks import need

OWNER = Path(__file__).resolve().parents[1]
HERE = OWNER / "output"
BASE = OWNER.parents[1]
spec = importlib.util.spec_from_file_location(
    "arithmetic", BASE / "witness_charges/evidence/util/arithmetic.py"
)
ar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ar)


def run(x, word):
    for bit in word:
        need(x > 0 and x % 2 == int(bit), "press_inverse: x > 0 and x % 2 == int(bit)")
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return x


def gain(a, e):
    return F(3**a, 2 ** (a + e))


def original():
    fixture = next(
        (
            f
            for f in json.loads(
                (BASE / "ancestor_bridges/evidence/assets/fixtures.json").read_text()
            )
            if f.get("p") == 1024
        )
    )
    n = int(fixture["n_hex"], 16)
    q, delta, ell, e = (1089, -29, 348, 16)
    H = ar.whole(0)[0][36 + 65 * 11 :]
    H += ar.burst(-208, 134)[0] + ar.burst(-44, 200)[0]
    H = H[:ell]
    _, A, C = ar.data(H)
    z = F(-17 * 3**A + C, 2**ell)
    total, count, length = (int(z * 2**346) + 3 ** (A + delta), A + delta, 346)
    bits = []
    for _ in range(length):
        bit = total % 2
        if bit:
            total -= 3 ** (count - 1)
            count -= 1
        total //= 2
        bits.append(str(bit))
    need(total == count == 0, "press_inverse: total == count == 0")
    V = "".join(bits)
    b = (2187 * n + 30859) // 2 ** (36 + 11 * q)
    need(
        b * 2 ** (36 + 11 * q) == 2187 * n + 30859 and b % 3,
        "press_inverse: b * 2 ** (36 + 11 * q) == 2187 * n + 30859 and b % 3",
    )
    j = 7 * q + e - delta
    x = 2 ** (j - 2) * b - 1
    original_word = ar.W["B"] + ar.W["U"] * q + H
    ancestor_word = "1" * j + V
    need(
        run(n, original_word) == run(x, ancestor_word),
        "press_inverse: run(n, original_word) == run(x, ancestor_word)",
    )
    ratio = F(3**7, 2 ** (22 + delta + 4 * q))
    need(
        F(3 ** original_word.count("1"), 2 ** len(original_word))
        / F(3 ** ancestor_word.count("1"), 2 ** len(ancestor_word))
        == ratio,
        "press_inverse: F(3 ** original_word.count('1'), 2 ** len(original_word)) / F(3 ** ancestor_word.count('1'), 2 ** len(ancestor_word)) == ratio",
    )
    return (n, x, ratio, ancestor_word, original_word)


def unit_step(x):
    need(x > 0 and x % 3, "press_inverse: x > 0 and x % 3")
    h = 0 if x % 3 == 2 else 1
    y = (2 ** (h + 1) * x - 1) // 3
    need(
        (2 ** (h + 1) * x - 1) % 3 == 0 and y > 0 and y % 2,
        "press_inverse: (2 ** (h + 1) * x - 1) % 3 == 0 and y > 0 and y % 2",
    )
    skipped = y % 3 == 0
    if skipped:
        h += 2
        y = (2 ** (h + 1) * x - 1) // 3
    need(y > 0 and y % 3, "press_inverse: y > 0 and y % 3")
    return (y, h, skipped)


def unit_walk(start, cap=4096):
    x = start
    a = e = 0
    best = F(1)
    best_row = None
    word = ""
    seen = set()
    first_detour = None
    best_after_detour = None
    detours = 0
    trace = []
    while x not in seen and a < cap:
        seen.add(x)
        x, h, skipped = unit_step(x)
        a += 1
        e += h
        detours += skipped
        word = "1" + "0" * h + word
        g = gain(a, e)
        row = {
            "odds": a,
            "evens": e,
            "gain": str(g),
            "bits": x.bit_length(),
            "ancestor_hex": hex(x),
            "forward_word": word,
            "detours": detours,
        }
        if g > best:
            best, best_row = (g, row)
        if skipped and first_detour is None:
            first_detour = row
        if detours and (best_after_detour is None or g > F(best_after_detour["gain"])):
            best_after_detour = row
        if a <= 32 or a in (64, 128, 256, 512, 1024, 2048, 4096):
            trace.append(
                {
                    "odds": a,
                    "evens": e,
                    "h": h,
                    "bits": x.bit_length(),
                    "gain_gt_one": g > 1,
                    "detours": detours,
                }
            )
    need(run(x, word) == start, "press_inverse: run(x, word) == start")
    if best_row:
        need(
            run(int(best_row["ancestor_hex"], 16), best_row["forward_word"]) == start,
            "press_inverse: run(int(best_row['ancestor_hex'], 16), best_row['forward_word']) == start",
        )
    return {
        "end": "repeat" if x in seen else "cap",
        "odds": a,
        "evens": e,
        "final_bits": x.bit_length(),
        "best": best_row,
        "first_detour": first_detour,
        "best_after_detour": best_after_detour,
        "trace": trace,
    }


if __name__ == "__main__":
    start_time = monotonic()
    n, x, ratio, aw, ow = original()
    result = unit_walk(x)
    result["original_bits"] = n.bit_length()
    result["contact_ancestor_bits"] = x.bit_length()
    result["original_ratio"] = str(ratio)
    result["seconds"] = monotonic() - start_time
    (HERE / "press_inverse.json").write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                k: v
                for k, v in result.items()
                if k
                not in (
                    "best",
                    "first_detour",
                    "best_after_detour",
                    "trace",
                    "original_ratio",
                )
            }
        )
    )
    for name in ("best", "first_detour", "best_after_detour"):
        print(
            name,
            json.dumps(
                {
                    k: v
                    for k, v in result[name].items()
                    if k not in ("ancestor_hex", "forward_word")
                }
            ),
        )
