"""CONVERGE 138.3 -- bounded-demand search, FULL L(j-1) demand (j >= 2).

Fixes the square-only scope of the first pass, which mis-scored the periodic
zero code (whose demand comes from j = r copies of 110, not from squares).
"""
from __future__ import annotations
import argparse
from fractions import Fraction
from pathlib import Path

LAM_LO = Fraction(7, 12)
LAM_HI = Fraction(3, 5)
LINES: list[str] = []


def say(line: str) -> None:
    LINES.append(line)
    print(line, flush=True)


def tm(n: int) -> int:
    return bin(n).count("1") & 1


def suffix_excess(w: list[int], O: list[int], lam: Fraction, cap: Fraction | None):
    """Max demand excess over repetitions ENDING at the current end of w.

    demand = L(j-1) bits for j copies of a period-L block; the law bounds it by
    log2 x_{k+L}, so the supply point is m - (j-1)L.
    """
    m = len(w)
    best = Fraction(-10**9)
    for L in range(1, m // 2 + 1):
        if w[m - 2 * L:m - L] != w[m - L:m]:
            continue
        j = 2
        while (j + 1) * L <= m and w[m - (j + 1) * L:m - j * L] == w[m - L:m]:
            j += 1
        s = m - (j - 1) * L
        ex = Fraction(L * (j - 1)) - (lam * O[s] - (s - O[s]))
        if ex > best:
            best = ex
        if cap is not None and best > cap:
            return best
    return best


def profile(code: list[int], lam: Fraction, marks) -> list[tuple[int, Fraction]]:
    w: list[int] = []
    O = [0]
    best = Fraction(-10**9)
    out = []
    for nb, e in enumerate(code, start=1):
        for c in [1] * (2 + e) + [0]:
            w.append(c)
            O.append(O[-1] + c)
            ex = suffix_excess(w, O, lam, None)
            if ex > best:
                best = ex
        if nb in marks:
            out.append((nb, best))
    return out


def search(nblocks: int, cap: int, node_budget: int):
    code: list[int] = []
    w: list[int] = []
    O = [0]
    tried: list[int] = []
    best_len, best_code, nodes = 0, [], 0
    capF = Fraction(cap)

    def push(e: int) -> bool:
        start = len(w)
        for c in [1] * (2 + e) + [0]:
            w.append(c)
            O.append(O[-1] + c)
            if suffix_excess(w, O, LAM_LO, capF) > capF:
                del w[start:]
                del O[start + 1:]
                return False
        return True

    while len(code) < nblocks:
        nodes += 1
        if nodes > node_budget:
            break
        while len(tried) <= len(code):
            tried.append(0)
        placed = False
        for e in (0, 1):
            if tried[len(code)] >> e & 1:
                continue
            if push(e):
                code.append(e)
                placed = True
                if len(code) > best_len:
                    best_len, best_code = len(code), list(code)
                break
            tried[len(code)] |= 1 << e
        if not placed:
            tried[len(code)] = 0
            if not code:
                break
            e = code.pop()
            k = 3 + e
            del w[len(w) - k:]
            del O[len(O) - k:]
            tried[len(code)] |= 1 << e
    return best_code, best_len, nodes


def main(out: Path) -> None:
    marks = (8, 16, 32, 64, 96, 128, 192, 256)
    say("BOUNDED-DEMAND SEARCH, SHARP SUPPLY (rho = lambda*O - E) — d in {2,3}")
    say("")
    say("A. controls (lambda < 3/5: over-supplied, so growth is a genuine kill)")
    for name, code in (
        ("periodic eps=0  ", [0] * 256),
        ("Thue-Morse      ", [tm(j) for j in range(256)]),
        ("TM complement   ", [1 - tm(j) for j in range(256)]),
    ):
        prof = profile(code, LAM_HI, marks)
        say(f"   {name}: " + ", ".join(f"{nb}:{float(ex):+.1f}" for nb, ex in prof))
    say("")
    say("B. search for a code with excess under a cap (lambda > 7/12: "
        "under-supplied, so a find is conservative)")
    for cap in (8, 16, 32):
        code, ln, nodes = search(160, cap, 300_000)
        status = "REACHED 160 blocks" if ln >= 160 else f"WALLED at {ln} blocks"
        say(f"   cap={cap:3d} bits: {status}  (nodes: {nodes})")
        if ln >= 160:
            say(f"      code[:64] = {''.join(map(str, code[:64]))}")
            say("      profile:  " + ", ".join(
                f"{nb}:{float(ex):+.1f}" for nb, ex in profile(code, LAM_HI, marks)))
    say("")
    say("SCOPE: exhaustive over repetitions ending at each parity position; "
        "finite prefixes only.")
    out.write_text("\n".join(LINES) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("out", type=Path)
    main(ap.parse_args().out)
